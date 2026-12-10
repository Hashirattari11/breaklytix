# Breaklytix Feature Implementation Record

**Date:** 2026-12-10 · Nothing deployed. Every entry was implemented in the working tree and tested locally.
**Existing architecture inspected first:** 17 backend routers, 45-provider frontend registry, 44-provider backend changelog sources, instant-scan engine, Slack OAuth integration, deterministic fix engine, Supabase/PostgREST data layer, GitHub App auth (`app/github_app.py`).

---

## Shared foundations reused (not rebuilt)

| Foundation | Where | Reused by |
|---|---|---|
| Provider intelligence | `app/signatures.py`, `app/providers/registry` (frontend), `app/changelog/sources.py` | F1, F2, F5 |
| Detection engine | `app/detection.py` (`scan_file`) | F1, F2 |
| Changelog matching | `app/changelog/matching.py`, `app/instant_scan.py` (`aggregate_providers`, `match_risks`, `_fetch_events`) | F2, F5 |
| Manifest parsing | `app/health/dependencies.py` (`parse_manifests`, `check_dependencies`, `PROVIDER_PACKAGES`) | F7 |
| Secret redaction | `app/redact.py` | F2 |
| GitHub App auth | `app/github_app.py` | F2 |
| Encryption | `app/crypto.py` (Fernet) | F4 |

---

## Feature 1 — Public Repo Scanner · **VERIFIED (existing)**

- **Files:** `backend/app/instant_scan.py`, `instant_scan_files.py`, `instant_scan_archive.py`, `instant_scan_health.py`, `routers/instant_scan.py`, `frontend/components/InstantScanBox.tsx`, `app/scan/[id]/*`.
- **DB:** `instant_scans`, `leads`, `instant_scan_events` (existing migrations).
- **APIs:** `POST /api/instant-scan`, `GET /api/scan-status/{id}`, `POST /api/scan-status/{id}/retry`, `GET /api/instant-scan/{id}`, `POST /api/instant-scan/{id}/email`, `POST /api/instant-scan/events`.
- **UI:** homepage instant scan box; `/scan/{id}` result page (noindex).
- **Abuse protection:** strict GitHub URL/SSRF validation, 3000-file / 300 KB / 50 MB / ~55 s caps, concurrency semaphore (2), 24 h cache, no secret values persisted.
- **Tests:** existing `tests/test_instant_scan*.py`; full suite passes.

## Feature 2 — GitHub PR Auto-Comment & Status Check · **IMPLEMENTED**

- **Files created:** `backend/app/github_pr.py` (pure logic), `backend/app/routers/github_webhooks.py` (webhook + policy endpoints).
- **Files modified:** `backend/app/main.py` (router registration), `backend/app/ratelimit.py` (`/webhooks/github` 120/min), `db/migration_feature_roadmap.sql`.
- **DB:** `github_webhook_deliveries` (delivery idempotency), `repo_pr_policies` (`fail_on`, `comment_enabled`, `status_enabled`).
- **APIs:** `POST /webhooks/github`, `GET /repos/{repo_id}/pr-policy`, `PUT /repos/{repo_id}/pr-policy`.
- **Security:** HMAC-SHA256 over the raw body in constant time; fail closed (503 without secret, 401 on bad signature); installation token in memory only; snippets redacted; duplicate deliveries rejected; existing comment updated via hidden marker.
- **Behaviour:** on `pull_request` opened/synchronize/reopened → fetch changed files (max 300) → scan added lines with real line numbers → detect provider notices and SDK version changes → upsert comment → set `breaklytix/pr-check` commit status according to policy (`none|any|sdk|notice|breaking`).
- **Tests:** `tests/test_github_pr.py` (signature, patch parsing, detection, SDK pairs, redaction, policy matrix, webhook 503/401/ping/ignore/duplicate).
- **Blocker:** `GITHUB_WEBHOOK_SECRET` and GitHub App webhook subscription/permissions (pull requests write, statuses write) are external configuration.

## Feature 3 — AI Migration & Fix Snippets · **IMPLEMENTED (existing engine, reused)**

- **Files:** `backend/app/engine/fixer/generator.py`, `validator.py`, `pr.py`, `routers/fixes.py`, `routers/impact.py`, `frontend/app/dashboard/repos/[id]/fixes/page.tsx`.
- **APIs:** `POST /repos/{repo_id}/fixes`, `GET /repos/{repo_id}/fixes`, `POST /repos/{repo_id}/fixes/{fix_id}/approve`, `POST /repos/{repo_id}/fixes/{fix_id}/dismiss`, `POST /impact/generate-fix`.
- **What it returns:** old/new values, unified diff preview, rule title/description, rule confidence, official source URL (verified-rule provenance).
- **Safety:** generation is deterministic from verified rules only ("no AI guessing"); if no safe transform exists the response explicitly says no automated fix. Nothing is committed automatically: a PR is created only after an explicit approve call (and `AUTO_CREATE_PR` config), on a fresh branch.
- **Limits:** bounded by existing scan/PR code paths and GitHub rate limits; no paid AI credits consumed.
- **Tests:** existing fix/impact tests in the full suite.

## Feature 4 — Slack, Discord & Teams Alerts · **IMPLEMENTED**

- **Files created:** `backend/app/notify_channels.py`, `backend/app/routers/channels.py`.
- **Files modified:** `backend/app/alerts.py` (`_try_channel_alerts`, `_channel_severity`), `backend/app/main.py`, `db/migration_feature_roadmap.sql`, `frontend/app/dashboard/settings/integrations/page.tsx`.
- **DB:** `notification_channels` (unique per user+channel, encrypted URL, min severity), `notification_deliveries` (history + partial unique index for dedupe).
- **APIs:** `GET /channels`, `POST /channels`, `DELETE /channels/{channel}`, `POST /channels/{channel}/test`, `GET /channels/deliveries`.
- **UI:** Discord + Teams sections on Settings → Integrations (connect, masked display, test, disconnect, feedback).
- **Behaviour:** severity filter (critical/warning/info), retries only on network/429/5xx, no retry on 4xx, idempotent per event, delivery history, encrypted credentials, disconnect support. Teams uses an Adaptive Card through a Teams Workflow webhook (classic Office 365 connectors are being retired); legacy `*.webhook.office.com` URLs are also accepted.
- **Tests:** 16 channel tests + 3 alert-pipeline tests in `tests/test_notify_channels.py`.
- **Blocker:** live send requires a real Discord/Teams webhook after deployment.

## Feature 5 — Public API Changelog Hub · **IMPLEMENTED**

- **Files created:** `backend/app/routers/changelog_public.py`, `frontend/lib/changelogs.ts`, `frontend/app/changelogs/page.tsx`, `frontend/app/changelogs/[provider]/page.tsx`.
- **Files modified:** `backend/app/main.py`, `frontend/lib/sitemap.ts` (5 new URLs, real creation date).
- **APIs:** `GET /changelog/providers`, `GET /changelog/providers/{provider}` (public, cached 300 s, no internal fields).
- **UI:** `/changelogs` hub + `/changelogs/{openai,stripe,twilio,shopify}`.
- **Data honesty:** entries only from stored official `changelog_events`; old/new values and dates shown only when stored; breaking/deprecation classification; honest empty state with the official changelog link; unknown provider → 404.
- **SEO:** unique titles/descriptions, self-canonicals, WebPage/BreadcrumbList/CollectionPage JSON-LD, sitemap entries.
- **Tests:** `tests/test_changelog_public.py` (registry list, 404, DB failure honest empty, classification, no internal-field leak, cache headers).

## Feature 6 — Embeddable Status Badges · **VERIFIED**

- **Files:** `backend/app/routers/instant_scan.py` (`/badge/{owner}/{repo}.svg`), `frontend/app/scan/[id]/ScanResultClient.tsx` (copy badge), `frontend/app/docs/page.tsx` (documentation added).
- **Behaviour:** SVG shield, label "API watch", value from the latest public instant scan (providers, possible risks, or "not scanned"/"no integrations found"), `Cache-Control: public, max-age=600, s-maxage=600` (300 s when not scanned), strict repo URL validation, public scan data only.
- **Markdown documented:** `[![API watch](https://breaklytix.site/badge/owner/repo.svg)](https://breaklytix.site)`.

## Feature 7 — Dependency & SDK Version Mapper · **IMPLEMENTED**

- **Files created:** `backend/app/routers/dependencies.py`, `frontend/app/dashboard/health/dependencies/page.tsx`.
- **Files modified:** `backend/app/main.py`.
- **APIs:** `POST /dependencies/analyze` (auth), `GET /dependencies/catalog` (auth).
- **Formats:** package.json, requirements.txt, pyproject.toml, go.mod, Gemfile.lock, composer.json, Pipfile (safe parsers that never raise on malformed input).
- **Output:** per-SDK provider/package/ecosystem/file/installed/latest known major/status/severity/confidence/evidence/reason; unsupported packages listed as "not evaluated"; summary; honest scope note.
- **Limits:** max 10 files, 300 KB each, supported manifest names only, no storage of contents.
- **Tests:** `tests/test_dependencies_api.py` (7 tests) + existing `tests/test_dependencies.py`.

---

## Overall

All seven features have working implementations in the working tree. Two are already verified in production (1, 6). Five need deployment and external configuration for end-to-end verification. No feature was silently skipped or downgraded.
