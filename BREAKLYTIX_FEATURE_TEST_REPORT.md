# Breaklytix Feature Test Report

**Date:** 2026-12-10 · **Environment:** local Windows dev box, backend venv, local production frontend build. Nothing deployed.

---

## 1. Backend test suite (pytest)

| Run | Result |
|---|---|
| Full suite (existing + new) | **527 passed, 2 warnings, 6 subtests passed** (6.07 s) |
| Before this feature work | 466 passed |
| New tests added | **61** (58 first pass + 3 alert-pipeline tests) |

### New test files

| File | Tests | What is covered |
|---|---:|---|
| `tests/test_notify_channels.py` | 19 | Webhook URL validation + SSRF rejection (http, wrong host, credentials, custom port, localhost/IP), masking, severity threshold, Discord/Teams payload shapes, retry-then-success, no retry on 4xx, severity skip, dedupe, sent/failed history records, DB-missing fail-soft, alert severity mapping, alert forwarding, alert error swallowing |
| `tests/test_github_pr.py` | 20 | HMAC signature valid/invalid/missing/empty-secret, multi-hunk added-line numbering, real provider detection with line numbers, empty patch, SDK version old/new pairing, no-old ignored, non-manifest ignored, comment marker, secret redaction, honest empty comment, severity-policy matrix ×5, webhook no-secret 503, bad signature 401, signed ping 200, other event ignored, duplicate delivery not reprocessed |
| `tests/test_changelog_public.py` | 7 | Registry-backed provider list, unknown provider 404, provider metadata, DB failure → honest empty state (`history_available=false`), classification + no internal-field leak (`content_hash`, `processed_at`), cache headers |
| `tests/test_dependencies_api.py` | 7 | Catalog formats, three manifest formats analysed together, outdated/unknown-latest/confidence/evidence, unsupported manifest 400, mixed supported/rejected, malformed JSON safe, 10-file limit 422, duplicate manifest name rejected |

## 2. Frontend checks

| Command | Result |
|---|---|
| `npx tsc --noEmit` | **Clean** (0 diagnostics) |
| `npm run build` | **exit 0** (final build after all edits) |
| `npm run test:share` | 10 passed, 0 failed |
| `npm run seo:validate` (local build) | 46 sitemap URLs checked, 52 internal links, **0 failures, 0 warnings** |

## 3. Local route checks (rendered HTML)

| Route | HTTP | Robots | H1 | Notes |
|---|---:|---|---:|---|
| `/changelogs` | 200 | index, follow | 1 | Hub with 4 verified provider cards |
| `/changelogs/stripe` | 200 | index, follow | 1 | Honest empty state (backend unreachable in this local check) |
| `/changelogs/openai` | 200 | index, follow | 1 | Same |
| `/changelogs/twilio` | 200 | index, follow | 1 | Same |
| `/changelogs/shopify` | 200 | index, follow | 1 | Same |
| `/changelogs/nope` | 404 | noindex | 0 | Unknown provider |
| `/dashboard/health/dependencies` | 200 | noindex, nofollow | 1 | Private dashboard page renders |
| `/docs` | 200 | index, follow | 1 | README badge documentation added |

## 4. What is NOT tested

- **Live GitHub webhook delivery** (requires deployed endpoint + `GITHUB_WEBHOOK_SECRET` + App configuration). Signature/analysis/comment logic is unit-tested with fakes; real API calls are not exercised.
- **Live Discord/Teams send** (requires a real webhook URL after deployment).
- **Changelog hub with real stored events** (local env has no production DB; the DB-failure path was tested instead).
- **Dependency mapper with real user auth** (auth dependency is overridden in tests; the page uses the real bearer token).
- **Mobile visual QA** of new pages.
- **Deployment dry run** beyond `next build`.

## 5. Verdict per feature

| Feature | Test evidence | Status |
|---|---|---|
| 1 Public Repo Scanner | Existing instant-scan tests, full suite | VERIFIED (existing) |
| 2 GitHub PR Check | 20 tests | IMPLEMENTED (external config pending) |
| 3 AI Migration & Fixes | Existing fix/impact tests, full suite | IMPLEMENTED (existing) |
| 4 Slack/Discord/Teams | 19 channel tests incl. pipeline hook | IMPLEMENTED (live send pending) |
| 5 Changelog Hub | 7 backend tests + local page checks | IMPLEMENTED |
| 6 Badges | Existing badge tests + docs | VERIFIED (existing) |
| 7 Dependency Mapper | 7 API tests + existing parser tests | IMPLEMENTED |
