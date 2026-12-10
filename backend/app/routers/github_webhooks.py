"""GitHub webhook receiver: PR auto-comment and commit status checks.

Security model
--------------
- The endpoint is unauthenticated by session (GitHub calls it), but every
  request MUST carry a valid ``X-Hub-Signature-256`` HMAC of the RAW body,
  verified in constant time against ``GITHUB_WEBHOOK_SECRET``. Missing secret
  or signature -> rejected (fail closed).
- Deliveries are idempotent on ``X-GitHub-Delivery`` (unique row). GitHub
  retries deliveries; a retry must never double-comment.
- Comments are additionally deduplicated by a hidden marker: an existing
  Breaklytix comment is UPDATED, not appended.
- No user token is used. The GitHub App installation token (from the webhook's
  installation id) is the only credential, held in memory for one request.
- Only added lines are analysed; snippets are redacted before they are posted.
"""
from __future__ import annotations

import logging

import httpx
from fastapi import APIRouter, Depends, Header, HTTPException, Query, Request
from pydantic import BaseModel, Field

from ..config import settings
from ..db import db, fetch_one
from ..deps import get_current_user_id
from ..github_app import get_installation_access_token
from ..github_pr import (
    COMMENT_MARKER,
    build_comment,
    detect_sdk_version_changes,
    scan_patch,
    status_state,
    verify_signature,
)
from ..instant_scan import aggregate_providers, match_risks, _fetch_events

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/webhooks", tags=["github-webhooks"])
policy_router = APIRouter(prefix="/repos", tags=["github-webhooks"])

_GITHUB_API = "https://api.github.com"
_PER_PAGE = 100


class PrPolicyIn(BaseModel):
    fail_on: str = Field(default="breaking", pattern="^(none|any|sdk|notice|breaking)$")
    comment_enabled: bool = True
    status_enabled: bool = True


class PrPolicyOut(PrPolicyIn):
    repo_id: str


# ---------------------------------------------------------------------------
# GitHub API helpers (installation token, never persisted/logged)
# ---------------------------------------------------------------------------
def _gh_headers(token: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def _list_pr_files(token: str, full_name: str, number: int) -> list[dict]:
    files: list[dict] = []
    page = 1
    with httpx.Client(timeout=20) as client:
        while page <= 3:  # hard cap: 300 files per PR analysis
            res = client.get(
                f"{_GITHUB_API}/repos/{full_name}/pulls/{number}/files",
                headers=_gh_headers(token),
                params={"per_page": _PER_PAGE, "page": page},
            )
            if res.status_code != 200:
                logger.warning("github pr: file list failed (%s)", res.status_code)
                break
            batch = res.json() or []
            files.extend(batch)
            if len(batch) < _PER_PAGE:
                break
            page += 1
    return files


def _upsert_comment(token: str, full_name: str, number: int, body: str) -> str:
    """Create a new marker comment or update the existing one. Returns action."""
    with httpx.Client(timeout=20) as client:
        existing_id = None
        res = client.get(
            f"{_GITHUB_API}/repos/{full_name}/issues/{number}/comments",
            headers=_gh_headers(token),
            params={"per_page": _PER_PAGE},
        )
        if res.status_code == 200:
            for c in res.json() or []:
                if COMMENT_MARKER in (c.get("body") or ""):
                    existing_id = c.get("id")
                    break
        if existing_id:
            upd = client.patch(
                f"{_GITHUB_API}/repos/{full_name}/issues/comments/{existing_id}",
                headers=_gh_headers(token),
                json={"body": body},
            )
            return "updated" if upd.status_code == 200 else f"update_failed:{upd.status_code}"
        cre = client.post(
            f"{_GITHUB_API}/repos/{full_name}/issues/{number}/comments",
            headers=_gh_headers(token),
            json={"body": body},
        )
        return "created" if cre.status_code in (200, 201) else f"create_failed:{cre.status_code}"


def _set_status(token: str, full_name: str, sha: str, state: str, description: str) -> str:
    with httpx.Client(timeout=20) as client:
        res = client.post(
            f"{_GITHUB_API}/repos/{full_name}/statuses/{sha}",
            headers=_gh_headers(token),
            json={
                "state": state,
                "context": "breaklytix/pr-check",
                "description": description[:140],
                "target_url": f"{(settings.frontend_base_url or 'https://breaklytix.site').rstrip('/')}/providers",
            },
        )
        return state if res.status_code in (200, 201) else f"failed:{res.status_code}"


# ---------------------------------------------------------------------------
# Idempotency
# ---------------------------------------------------------------------------
def _claim_delivery(delivery_id: str, event: str, action: str, full_name: str) -> bool:
    """True if this delivery is new; False if already processed.

    Fail-soft: if the table is not migrated yet, return True and rely on the
    comment marker for deduplication.
    """
    if not delivery_id:
        return True
    try:
        db().table("github_webhook_deliveries").insert({
            "delivery_id": delivery_id,
            "event": event,
            "action": action or "",
            "repo_full_name": full_name or "",
        }).execute()
        return True
    except Exception:
        try:
            rows = (
                db().table("github_webhook_deliveries")
                .select("delivery_id")
                .eq("delivery_id", delivery_id)
                .limit(1)
                .execute()
                .data
            )
            if rows:
                return False
        except Exception:
            pass
        return True  # table missing -> marker dedupe still protects comments


# ---------------------------------------------------------------------------
# Policy
# ---------------------------------------------------------------------------
def _policy_for(full_name: str) -> dict:
    default = {"fail_on": "breaking", "comment_enabled": True, "status_enabled": True}
    try:
        repo = (
            db().table("repos").select("id").eq("full_name", full_name).limit(1).execute().data
        )
        if not repo:
            return default
        row = (
            db().table("repo_pr_policies")
            .select("fail_on,comment_enabled,status_enabled")
            .eq("repo_id", repo[0]["id"])
            .limit(1)
            .execute()
            .data
        )
        return {**default, **(row[0] if row else {})}
    except Exception:
        return default


# ---------------------------------------------------------------------------
# Webhook
# ---------------------------------------------------------------------------
@router.post("/github")
async def github_webhook(
    request: Request,
    x_github_event: str | None = Header(default=None),
    x_github_delivery: str | None = Header(default=None),
    x_hub_signature_256: str | None = Header(default=None),
) -> dict:
    raw = await request.body()
    secret = settings.github_webhook_secret
    if not secret:
        # Fail closed: never accept unsigned payloads.
        raise HTTPException(status_code=503, detail="Webhook is not configured")
    if not verify_signature(raw, x_hub_signature_256, secret):
        raise HTTPException(status_code=401, detail="Invalid signature")

    try:
        payload = await request.json()
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=400, detail="Invalid JSON payload") from exc

    event = x_github_event or ""
    action = payload.get("action") or ""

    if event == "ping":
        return {"ok": True, "event": "ping"}

    if event != "pull_request" or action not in ("opened", "synchronize", "reopened"):
        return {"ok": True, "event": event, "action": action, "handled": False}

    repo = payload.get("repository") or {}
    full_name = repo.get("full_name") or ""
    pr = payload.get("pull_request") or {}
    number = pr.get("number")
    sha = (pr.get("head") or {}).get("sha") or ""
    installation_id = str((payload.get("installation") or {}).get("id") or "")
    is_private = bool(repo.get("private"))
    if not full_name or not number or not sha:
        return {"ok": True, "handled": False, "reason": "incomplete payload"}

    if not _claim_delivery(x_github_delivery or "", event, action, full_name):
        return {"ok": True, "handled": False, "reason": "duplicate delivery"}

    policy = _policy_for(full_name)

    token = get_installation_access_token(installation_id) if installation_id else None
    if not token:
        # No App installation token: analyse is impossible without a credential.
        # Respond 200 so GitHub does not retry forever; nothing was posted.
        logger.warning("github pr: no installation token for %s", full_name)
        return {"ok": True, "handled": False, "reason": "no installation token"}

    files = _list_pr_files(token, full_name, number)
    detections = []
    skipped = 0
    for f in files:
        patch = f.get("patch")
        if not patch:
            skipped += 1
            continue
        detections.extend(scan_patch(str(f.get("filename") or ""), patch))

    det_dicts = [
        {"api_name": d.api_name, "file_path": d.file_path, "line_number": d.line_number,
         "matched_snippet": d.matched_snippet, "symbols": d.symbols}
        for d in detections
    ]
    providers = aggregate_providers(det_dicts) if det_dicts else []
    events = _fetch_events([p["name"] for p in providers]) if providers else []
    risks = match_risks(providers, det_dicts, events) if providers else []
    sdk_changes = detect_sdk_version_changes(files)

    body = build_comment(
        repo_full_name=full_name,
        detections=detections,
        risks=risks,
        sdk_changes=sdk_changes,
        skipped_files=skipped,
    )

    result: dict = {"ok": True, "handled": True, "repo": full_name, "pr": number,
                    "private_repo": is_private, "detections": len(detections),
                    "provider_notices": len(risks), "sdk_changes": len(sdk_changes)}

    if policy.get("comment_enabled", True):
        result["comment"] = _upsert_comment(token, full_name, number, body)
    else:
        result["comment"] = "disabled"

    if policy.get("status_enabled", True):
        state, desc = status_state(
            risks, sdk_changes, detections, str(policy.get("fail_on") or "breaking")
        )
        result["status"] = _set_status(token, full_name, sha, state, desc)
    else:
        result["status"] = "disabled"

    return result


# ---------------------------------------------------------------------------
# Per-repository PR policy (authenticated, owner-only)
# ---------------------------------------------------------------------------
def _owned_repo(user_id: str, repo_id: str) -> dict:
    repo = fetch_one("repos", {"id": repo_id})
    if not repo or repo.get("user_id") != user_id:
        raise HTTPException(status_code=404, detail="Repo not found")
    return repo


@policy_router.get("/{repo_id}/pr-policy", response_model=PrPolicyOut)
def get_pr_policy(repo_id: str, user_id: str = Depends(get_current_user_id)) -> PrPolicyOut:
    _owned_repo(user_id, repo_id)
    try:
        rows = (
            db().table("repo_pr_policies")
            .select("fail_on,comment_enabled,status_enabled")
            .eq("repo_id", repo_id)
            .limit(1)
            .execute()
            .data
        )
    except Exception:
        rows = []
    row = rows[0] if rows else {"fail_on": "breaking", "comment_enabled": True, "status_enabled": True}
    return PrPolicyOut(repo_id=repo_id, **row)


@policy_router.put("/{repo_id}/pr-policy", response_model=PrPolicyOut)
def set_pr_policy(
    repo_id: str,
    body: PrPolicyIn,
    user_id: str = Depends(get_current_user_id),
) -> PrPolicyOut:
    _owned_repo(user_id, repo_id)
    try:
        db().table("repo_pr_policies").upsert(
            {
                "repo_id": repo_id,
                "fail_on": body.fail_on,
                "comment_enabled": body.comment_enabled,
                "status_enabled": body.status_enabled,
            },
            on_conflict="repo_id",
        ).execute()
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="PR policies are not available yet (database migration pending).",
        ) from exc
    return PrPolicyOut(repo_id=repo_id, **body.model_dump())
