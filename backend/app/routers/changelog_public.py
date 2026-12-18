"""Public API changelog hub data.

Rules
-----
- Only providers with a real official source in the registry are listed
  (``source_kind != NONE``). Nothing is invented.
- Entries come from the ``changelog_events`` table, which is populated only
  from official provider sources by the monitoring pipeline. If there are no
  stored entries, the response is an honest empty list plus the official
  changelog URL.
- Deprecation dates are never guessed: only fields actually stored in the
  database are returned.
- Public, read-only, cacheable; no user data, no internal fields (hashes,
  processing state) are exposed.
"""
from __future__ import annotations

import html
import re

from fastapi import APIRouter, HTTPException, Response

from ..changelog.sources import NONE, PROVIDER_SOURCES, ProviderSource
from ..db import db

router = APIRouter(prefix="/changelog", tags=["public-changelog"])

_CACHE = {"Cache-Control": "public, max-age=300, s-maxage=600, stale-while-revalidate=1800"}

_BY_ID: dict[str, ProviderSource] = {s.provider_id: s for s in PROVIDER_SOURCES}


def _public_source(s: ProviderSource) -> dict:
    return {
        "provider": s.provider_id,
        "name": s.display_name,
        "category": s.category,
        "changelog_url": s.changelog_url,
        "source_kind": s.source_kind,
        "monitored": s.source_kind != NONE,
    }


def _classify(change_type: str | None) -> str:
    t = (change_type or "").upper()
    if "BREAKING" in t or "REMOV" in t or "RENAM" in t:
        return "breaking"
    if "DEPRECAT" in t:
        return "deprecation"
    return "change"


# Official source pages often return navigation chrome, HTML wrappers or
# provider "logo" lines in the scraped title. Strip only that boilerplate —
# never rewrite the actual provider wording.
_HTML_TAG = re.compile(r"<[^>]+>")
_WS = re.compile(r"\s+")
_NAV_MARKERS = (
    "Learn what's changing in ",
    "Copy for LLM",
    "View as Markdown",
    "Install tools",
    "Ask about this page",
    "Breaking changes Product Category",
)
_DATE_PREFIX = re.compile(r"^(?:[A-Z][a-z]{2}\s+\d{1,2},\s*\d{4}\s+)+")


def clean_entry_text(raw: str | None) -> str:
    """Remove HTML/navigation boilerplate from a stored changelog description."""
    text = html.unescape(raw or "")
    text = _HTML_TAG.sub(" ", text)
    text = _WS.sub(" ", text).strip()
    for marker in _NAV_MARKERS:
        idx = text.find(marker)
        if idx >= 0:
            tail = text[idx + len(marker):].strip()
            if tail:
                text = tail
        text = text.replace(marker + " ", " ").replace(marker, " ")
    # A provider "logo" token followed by a date is source-page decoration.
    text = re.sub(r"^.*?\blogo\b\s+", "", text, count=1, flags=re.I)
    text = _DATE_PREFIX.sub("", text).strip()
    return text[:300]


@router.get("/providers")
def list_providers(response: Response) -> dict:
    response.headers.update(_CACHE)
    providers = [_public_source(s) for s in PROVIDER_SOURCES if s.source_kind != NONE]
    return {
        "providers": providers,
        "total": len(providers),
        "note": "Only providers with an official, machine-readable or strictly parsed source are listed. Entries are shown only when the monitoring pipeline has stored them.",
    }


@router.get("/providers/{provider}")
def provider_changelog(provider: str, response: Response) -> dict:
    response.headers.update(_CACHE)
    source = _BY_ID.get(provider)
    if not source:
        raise HTTPException(status_code=404, detail="Unknown provider")
    if source.source_kind == NONE:
        raise HTTPException(status_code=404, detail="This provider has no reliable official source yet")

    entries: list[dict] = []
    history_available = True
    try:
        rows = (
            db().table("changelog_events")
            .select("id,api_name,change_type,description,source_url,detected_at,old_value,new_value")
            .eq("api_name", provider)
            .order("detected_at", desc=True)
            .limit(50)
            .execute()
            .data
            or []
        )
        for row in rows:
            entries.append({
                "id": str(row.get("id") or ""),
                "change_type": row.get("change_type"),
                "classification": _classify(row.get("change_type")),
                "title": clean_entry_text(row.get("description")) or "Official provider change",
                "source_url": row.get("source_url"),
                "detected_at": row.get("detected_at"),
                # Only real stored values; may be null when the provider did
                # not publish them.
                "old_value": row.get("old_value"),
                "new_value": row.get("new_value"),
            })
    except Exception:
        history_available = False

    return {
        "provider": _public_source(source),
        "entries": entries,
        "history_available": history_available,
        "note": (
            None
            if entries
            else "No verified entries stored yet. The official changelog is linked above; "
                 "entries appear here only after the monitoring pipeline verifies them."
        ),
        "breaking_count": sum(1 for e in entries if e["classification"] == "breaking"),
        "deprecation_count": sum(1 for e in entries if e["classification"] == "deprecation"),
    }
