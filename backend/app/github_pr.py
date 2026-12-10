"""GitHub Pull Request analysis for Breaklytix.

Pure logic only (no network/DB) so it is unit-testable:
- HMAC-SHA256 webhook signature verification (fail closed).
- Parse a unified diff patch into (line number, added line) pairs.
- Scan only ADDED lines with the existing detection engine, preserving the
  real line numbers of the PR file.
- Detect SDK version changes for known provider packages in manifest patches.
- Build a Markdown PR comment with redacted evidence and a stable marker used
  for comment deduplication.

No secret VALUES are ever included: every snippet passes through
``redact_snippet`` like the rest of the scan output.
"""
from __future__ import annotations

import hashlib
import hmac
import re

from .detection import Detection, scan_file
from .health.dependencies import PROVIDER_PACKAGES
from .redact import redact_snippet

COMMENT_MARKER = "<!-- breaklytix-pr-check -->"

# File extensions/paths the scanner cannot analyse are reported as skipped.
_MANIFEST_BASENAMES = {
    "package.json", "requirements.txt", "pyproject.toml", "go.mod",
    "Gemfile", "Gemfile.lock", "composer.json", "Pipfile",
}


class SignatureError(ValueError):
    """Webhook signature is missing or invalid."""


def verify_signature(payload: bytes, header: str | None, secret: str) -> bool:
    """Constant-time check of GitHub's ``X-Hub-Signature-256`` header.

    Fails closed: no secret, no header, or a malformed header returns False.
    """
    if not secret or not header or not payload:
        return False
    header = header.strip()
    if not header.startswith("sha256="):
        return False
    expected = "sha256=" + hmac.new(
        secret.encode("utf-8"), payload, hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected, header)


# ---------------------------------------------------------------------------
# Unified diff parsing
# ---------------------------------------------------------------------------
_HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")


def added_lines_from_patch(patch: str | None) -> list[tuple[int, str]]:
    """Return [(new_line_number, text)] for added lines in a unified patch.

    Removed lines do not advance the new-file counter; context and added lines
    do. Malformed patches degrade to whatever was parsed so far.
    """
    if not patch:
        return []
    out: list[tuple[int, str]] = []
    line_no = 0
    for raw in patch.splitlines():
        if raw.startswith("@@"):
            m = _HUNK.match(raw)
            line_no = (int(m.group(1)) - 1) if m else line_no
            continue
        if raw.startswith("+++") or raw.startswith("---"):
            continue
        if raw.startswith("+"):
            line_no += 1
            out.append((line_no, raw[1:]))
        elif raw.startswith("-"):
            continue
        else:
            line_no += 1
    return out


def _padded_text(added: list[tuple[int, str]]) -> str:
    """Build text with blank placeholders so scan_file reports true line numbers."""
    if not added:
        return ""
    max_line = max(n for n, _ in added)
    lines = [""] * max_line
    for n, text in added:
        lines[n - 1] = text
    return "\n".join(lines)


def scan_patch(file_path: str, patch: str | None) -> list[Detection]:
    """Run the real detection engine over the added lines of one file patch."""
    added = added_lines_from_patch(patch)
    if not added:
        return []
    return scan_file(file_path, _padded_text(added))


# ---------------------------------------------------------------------------
# SDK version changes in manifest patches
# ---------------------------------------------------------------------------
def _known_packages() -> dict[str, tuple[str, str]]:
    """package name -> (provider, ecosystem) from the dependency catalog."""
    out: dict[str, tuple[str, str]] = {}
    for provider, eco_map in PROVIDER_PACKAGES.items():
        for ecosystem, package in eco_map.items():
            out[package.lower()] = (provider, ecosystem)
    return out


def detect_sdk_version_changes(files: list[dict]) -> list[dict]:
    """Find version-spec changes for known provider SDKs in manifest patches.

    Only lines that were removed AND re-added for the same package are
    reported as a change; a bare dependency addition is not a version change.
    """
    known = _known_packages()
    changes: list[dict] = []
    for f in files or []:
        filename = str(f.get("filename") or "")
        base = filename.rsplit("/", 1)[-1]
        if base not in _MANIFEST_BASENAMES:
            continue
        removed: dict[str, str] = {}
        added: dict[str, str] = {}
        for line in (f.get("patch") or "").splitlines():
            if line.startswith("+++") or line.startswith("---"):
                continue
            sign, body = (line[:1], line[1:]) if line[:1] in "+-" else ("", line)
            if sign not in ("+", "-"):
                continue
            lowered = body.lower()
            for pkg, (provider, ecosystem) in known.items():
                if pkg in lowered:
                    m = re.search(r"(\d+\.\d+(?:\.\d+)?)", body)
                    if m:
                        (added if sign == "+" else removed)[pkg] = m.group(1)
                        changes.append({
                            "file": filename, "provider": provider, "package": pkg,
                            "ecosystem": ecosystem, "old": None, "new": m.group(1),
                            "_sign": sign,
                        })
        # Pair removed/added versions for the same package.
        for pkg, new_v in added.items():
            for c in changes:
                if c["package"] == pkg and c["_sign"] == "+":
                    c["old"] = removed.get(pkg)
                    c["new"] = new_v
        changes = [c for c in changes if c["_sign"] == "+" and c.get("old")]
    # Deduplicate identical package+file pairs.
    seen: set[tuple[str, str, str]] = set()
    unique: list[dict] = []
    for c in changes:
        key = (c["file"], c["package"], c["new"])
        if key in seen:
            continue
        seen.add(key)
        unique.append({k: v for k, v in c.items() if not k.startswith("_")})
    return unique


# ---------------------------------------------------------------------------
# Comment rendering
# ---------------------------------------------------------------------------
_SEV_ICON = {"critical": "🔴", "warning": "🟠", "info": "🔵"}


def build_comment(
    *,
    repo_full_name: str,
    detections: list[Detection],
    risks: list[dict],
    sdk_changes: list[dict],
    skipped_files: int = 0,
) -> str:
    """Markdown PR comment. Deterministic, redacted, marked for dedupe."""
    lines: list[str] = [COMMENT_MARKER, "## Breaklytix PR check", ""]
    total = len(risks) + len(sdk_changes) + len(detections)
    if total == 0:
        lines += [
            "No supported API usage was detected in the changed lines of this pull request.",
            "",
            "_Static check of added lines only. It does not prove the change is safe._",
        ]
        return "\n".join(lines)

    lines.append(f"**{total} item{'s' if total != 1 else ''} worth reviewing** in `{repo_full_name}`.")
    lines.append("")

    if risks:
        lines += ["### Provider notices that may affect this code", "", "| Severity | Provider | Change | Source |", "|---|---|---|---|"]
        for r in risks[:10]:
            sev = "critical" if str(r.get("change_type", "")).upper() == "BREAKING_CHANGE" else "warning"
            source = r.get("source_url") or "official changelog"
            lines.append(
                f"| {_SEV_ICON.get(sev, '')} {sev} | {r.get('provider_name') or r.get('api_name')} "
                f"| {str(r.get('title') or '')[:120]} | {source} |"
            )
        lines.append("")

    if sdk_changes:
        lines += ["### SDK version changes", "", "| Provider | Package | Old | New | File |", "|---|---|---|---|---|"]
        for c in sdk_changes[:10]:
            lines.append(f"| {c['provider']} | `{c['package']}` | {c.get('old') or '—'} | {c['new']} | `{c['file']}` |")
        lines.append("")

    if detections:
        lines += ["### Detected API usage in added lines", "", "| Provider | File | Line |", "|---|---|---|"]
        for d in detections[:15]:
            snippet = redact_snippet(d.matched_snippet) or ""
            lines.append(f"| {d.api_name} | `{d.file_path}` | {d.line_number} |")
        lines += ["", "<details><summary>Redacted evidence</summary>", ""]
        for d in detections[:15]:
            lines.append(f"- `{d.file_path}:{d.line_number}` → `{redact_snippet(d.matched_snippet) or ''}`")
        lines += ["", "</details>", ""]

    if skipped_files:
        lines += [f"_{skipped_files} changed file(s) had no analysable patch and were skipped._", ""]

    lines += [
        "---",
        "_Automated static check of the added lines only. Possible issues to review, not confirmed bugs._",
    ]
    return "\n".join(lines)


def status_state(risks: list[dict], sdk_changes: list[dict], detections: list[Detection], fail_on: str) -> tuple[str, str]:
    """Map findings to a GitHub commit status (state, description).

    ``fail_on`` is one of ``none`` | ``any`` | ``sdk`` | ``notice`` | ``breaking``.
    """
    has_breaking = any(str(r.get("change_type", "")).upper() == "BREAKING_CHANGE" for r in risks)
    has_notice = bool(risks)
    has_sdk = bool(sdk_changes)
    has_usage = bool(detections)

    failure = False
    if fail_on == "any":
        failure = has_usage or has_notice or has_sdk
    elif fail_on == "sdk":
        failure = has_sdk
    elif fail_on == "notice":
        failure = has_notice
    elif fail_on == "breaking":
        failure = has_breaking
    # "none" -> always success

    count = len(risks) + len(sdk_changes) + len(detections)
    if failure:
        return "failure", f"{count} API risk item(s) require review (policy: fail on {fail_on})."
    if count:
        return "success", f"{count} API item(s) found; below the configured failure threshold."
    return "success", "No supported API usage detected in changed lines."
