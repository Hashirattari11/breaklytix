"""Dependency & SDK version mapper API.

Reuses the deterministic checker in ``app.health.dependencies`` (no AI, no
guessing). Supported manifest formats: package.json (npm), requirements.txt /
pyproject.toml (pip), go.mod (gomod), Gemfile.lock (gem), composer.json.

Honesty rules
-------------
- A verdict is only produced from facts in the manifest plus the small curated
  catalog. When the latest known major is not cataloged, the answer is
  ``unknown_latest`` with an explanation, never a made-up version.
- Packages that are not provider SDKs are listed as "not evaluated", not as
  safe or vulnerable.
- File contents are parsed in memory and never stored or echoed back.
"""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from ..deps import get_current_user_id
from ..health.dependencies import (
    LATEST_MAJOR,
    MANIFEST_PATHS,
    PROVIDER_PACKAGES,
    check_dependencies,
    parse_manifests,
)

router = APIRouter(prefix="/dependencies", tags=["dependencies"])

_MAX_FILES = 10
_MAX_CHARS = 300_000
_ALLOWED = set(MANIFEST_PATHS)


class ManifestIn(BaseModel):
    path: str = Field(min_length=1, max_length=200)
    content: str = Field(max_length=_MAX_CHARS)


class AnalyzeIn(BaseModel):
    files: list[ManifestIn] = Field(min_length=1, max_length=_MAX_FILES)


class SdkMatch(BaseModel):
    provider: str
    package: str
    ecosystem: str
    file: str
    installed: str
    latest_known_major: int | None
    status: str          # current | outdated | unknown_latest
    severity: str        # info | warning | high
    confidence: str      # high (exact package) | medium (module prefix)
    evidence: str
    reason: str


class UnsupportedPackage(BaseModel):
    package: str
    ecosystem: str
    reason: str


class AnalyzeOut(BaseModel):
    files_parsed: list[str]
    files_rejected: list[dict]
    ecosystems: dict[str, int]
    sdks: list[SdkMatch]
    unsupported: list[UnsupportedPackage]
    summary: dict
    note: str


def _basename(path: str) -> str:
    return path.replace("\\", "/").rsplit("/", 1)[-1]


@router.get("/catalog")
def catalog(_: str = Depends(get_current_user_id)) -> dict:
    """What this mapper can evaluate, and what it genuinely cannot."""
    packages = [
        {"provider": provider, "ecosystem": eco, "package": pkg}
        for provider, eco_map in PROVIDER_PACKAGES.items()
        for eco, pkg in eco_map.items()
    ]
    return {
        "supported_manifest_formats": sorted(_ALLOWED),
        "cataloged_sdks": packages,
        "latest_known_major": LATEST_MAJOR,
        "note": "Only cataloged provider SDKs are evaluated. A missing entry means 'unknown', not 'safe'.",
    }


@router.post("/analyze", response_model=AnalyzeOut)
def analyze(body: AnalyzeIn, _: str = Depends(get_current_user_id)) -> AnalyzeOut:
    accepted: dict[str, str] = {}
    rejected: list[dict] = []
    for f in body.files:
        base = _basename(f.path)
        if base not in _ALLOWED:
            rejected.append({"path": f.path, "reason": f"Unsupported manifest '{base}'."})
            continue
        if base in accepted:
            rejected.append({"path": f.path, "reason": "Duplicate manifest name; only the first is used."})
            continue
        accepted[base] = f.content

    if not accepted:
        raise HTTPException(status_code=400, detail="No supported manifest in the request.")

    parsed = parse_manifests(accepted)
    issues = check_dependencies(accepted)

    sdks: list[SdkMatch] = []
    for issue in issues:
        # Confidence/evidence are derived from how the package was matched.
        exact = any(
            issue.package == pkg
            for pkg in (PROVIDER_PACKAGES.get(issue.provider) or {}).values()
        )
        confidence = "high" if exact else "medium"
        evidence = (
            f"Exact SDK package '{issue.package}' found in {issue.ecosystem} manifest"
            if exact
            else f"Go module path matched by prefix '{issue.package}'"
        )
        sdks.append(SdkMatch(
            provider=issue.provider,
            package=issue.package,
            ecosystem=issue.ecosystem,
            file=issue.file,
            installed=issue.installed,
            latest_known_major=issue.latest,
            status=issue.status,
            severity=issue.severity,
            confidence=confidence,
            evidence=evidence,
            reason=issue.reason,
        ))

    known_packages = {
        pkg.lower() for eco_map in PROVIDER_PACKAGES.values() for pkg in eco_map.values()
    }
    unsupported: list[UnsupportedPackage] = []
    seen: set[tuple[str, str]] = set()
    for eco, deps in parsed.items():
        for pkg in deps:
            if pkg.lower() in known_packages:
                continue
            key = (pkg, eco)
            if key in seen:
                continue
            seen.add(key)
            unsupported.append(UnsupportedPackage(
                package=pkg, ecosystem=eco,
                reason="Not a cataloged provider SDK; not evaluated (neither safe nor vulnerable).",
            ))
    unsupported.sort(key=lambda u: (u.ecosystem, u.package))
    unsupported = unsupported[:50]

    return AnalyzeOut(
        files_parsed=sorted(accepted),
        files_rejected=rejected,
        ecosystems={eco: len(deps) for eco, deps in parsed.items()},
        sdks=sdks,
        unsupported=unsupported,
        summary={
            "sdk_matches": len(sdks),
            "outdated": sum(1 for s in sdks if s.status == "outdated"),
            "unknown_latest": sum(1 for s in sdks if s.status == "unknown_latest"),
            "current": sum(1 for s in sdks if s.status == "current"),
            "unsupported_packages": len(unsupported),
        },
        note=(
            "Deterministic manifest analysis only. It cannot detect every API/SDK mismatch: "
            "runtime API versions, transitive dependencies and uncataloged SDKs are out of scope."
        ),
    )
