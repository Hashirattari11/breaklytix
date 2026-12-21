# Breaklytix — Provider Reliability & Coverage Upgrade Report

**Date:** 2026-12-21 · **Scope:** all 44 supported providers; no new providers added.
**Verification level:** local (full backend suite + frontend build). Not deployed, so no production claim is made.

---

## 1. Exact files changed

### Backend (production code)
| File | Change |
|---|---|
| `backend/app/signatures.py` | `MONITORED_APIS` now **derived** from `changelog.sources.PROVIDER_SOURCES` (source_kind ≠ NONE); `PLANNED_APIS` = signature providers without a source. Removed the stale 12-provider literal. |
| `backend/app/changelog/base.py` | `resolve_url` now uses RFC 3986 `urljoin` (fixes doubled paths) and refuses non-http(s); strict HTML raises `FetchError` on "no candidate blocks" / "blocks but no parseable date" instead of silently returning `[]`; best-selector selection no longer discards a single valid block; RSS rejects non-feed payloads; RSS and GitHub releases dedupe entry ids; **bounded HTTP retries (2 attempts, 0.5 s backoff) for transient failures only (connection errors, timeouts, 429, 5xx) — 4xx is never retried**; module docstring updated. |
| `backend/app/changelog/sources.py` | Added `STATUS_NOT_VERIFIED` to the status vocabulary. |
| `backend/app/changelog/router.py` | Monitoring matrix: missing providers → `NOT_VERIFIED` (never a configured-but-unfetched "healthy"); every row gains `health` (healthy / delayed / fetch_failed / parsing_failed / not_verified), `last_success_at` (only from a real successful fetch), `latest_event_at`; response adds `counts` and `latest_events_available`. |

### Frontend
| File | Change |
|---|---|
| `frontend/lib/providers/types.ts` | `ProviderHealthStatus` includes `NOT_VERIFIED`; matrix row type adds `health`, `latest_event_at`, `last_success_at`, `last_http_status`, `duration_ms`. |
| `frontend/app/dashboard/providers/page.tsx` | Missing providers shown as **Not Verified** (was "LIMITED"); added health + latest-event columns and health summary cards; honest explanation that configuration alone is not health. |

### Database
| File | Change |
|---|---|
| `db/migration_provider_reliability.sql` (new) | Index `changelog_events(api_name, detected_at desc)`; SQL function `provider_latest_events()` returning latest event date per provider. Additive and idempotent. |

### Tests
| File | Tests |
|---|---|
| `backend/tests/test_provider_reliability.py` (new) | **38 tests** |

## 2. Exact provider count verified

**44 providers**, verified against four independent sources that must agree:

| Source | Count |
|---|---:|
| `frontend/lib/providers/registry.ts` (parsed in test) | 44 |
| `backend/app/changelog/sources.py` | 44 |
| `backend/app/signatures.py` (`API_SIGNATURES`) | 44 |
| `backend/app/changelog/parsers/__init__.py` (`FETCHERS`) | 44 |

`MONITORED_APIS` = 44, `PLANNED_APIS` = 0, `status_for_api(pid) == "monitored"` for all 44.

Changelog source mix: **4 feed-based** (Shopify RSS, GitHub RSS, Redis and Sentry GitHub releases) and **40 HTML_STRICT**.

## 3. Monitoring health counts

The matrix now computes these at runtime. **Production counts cannot be read without an authenticated admin session**, which this environment does not have, so no numbers are asserted here. The mapping is:

| Stored outcome | Health |
|---|---|
| ACTIVE | healthy |
| LIMITED, RATE_LIMITED | delayed |
| TIMED_OUT, TEMPORARILY_UNAVAILABLE, ACCESS_BLOCKED, SOURCE_NOT_FOUND, ERROR | fetch_failed |
| PARSER_ERROR | parsing_failed |
| SOURCE_UNAVAILABLE, NOT_VERIFIED | not_verified |

## 4. Tests run

| Check | Result |
|---|---|
| New reliability suite | **38 passed** |
| Full backend suite | **568 passed**, 0 failed, 6 subtests passed |
| `npx tsc --noEmit` (frontend) | clean |
| `npm run build` (frontend) | exit 0 |

Key regression tests: all 44 providers across four registries, every source HTTPS + adapter exists, HTML valid/no-date/no-block/out-of-window/duplicate fixtures, RSS valid/non-feed/duplicate, releases bad payload/duplicate, `RawEntry` invariant, 8 failure classifications (never LIMITED), health mapping, `latest_events` fail-soft, SDK mapping shape, version verdicts, three manifest formats.

## 5. Real defects found and fixed

1. **Stale coverage flag:** `MONITORED_APIS` listed 12 while 44 providers are monitored → dashboard/admin counters under-reported (fixed by derivation).
2. **Silent parser failures:** a changed provider page with no parseable dates was reported as LIMITED ("no new entries") instead of PARSER_ERROR (fixed).
3. **Wrong source URLs:** relative changelog links were concatenated onto the base path, producing URLs like `https://docs.stripe.com/changelog/changelog/dahlia` (fixed with `urljoin`).
4. **Non-feed payload accepted:** an HTML error page from an RSS endpoint looked like an empty feed (fixed: FetchError).
5. **Duplicate entries within one response:** RSS and release items were emitted twice when ids repeated (fixed by dedupe).
6. **UI labelled never-fetched providers "Limited"** (fixed: Not verified).
7. **No retry on transient HTTP failures:** a single 5xx/timeout made a provider look failed for the whole day (fixed: bounded 2-attempt retry for transient errors only).

## 6. SDK mapping review

Mappings now cover **15 providers** (35 package entries). Each package name was checked against an authoritative registry on 2026-12-21 (npm registry, PyPI JSON API, RubyGems API, Packagist, Go module proxy): **35/35 resolved, 0 invalid.**

- Previously mapped (12): Stripe, OpenAI, Anthropic, Twilio, SendGrid, GitHub, Vercel, Supabase, Firebase, Slack, Resend, Shopify.
- Newly added after checking official SDK docs (3): **Sentry** (`@sentry/node`, `sentry-sdk`), **Algolia** (`algoliasearch` npm/pip), **PostHog** (`posthog-js`, `posthog`).
- Latest-major values remain only for Stripe (18), SendGrid (8) and Supabase (2) — no version was guessed. Newly mapped providers report **"package mapped, version unknown"**.
- No other mappings were added because their official package identity was not verified in this pass.

## 7. Remaining limitations

- Production health counts and live parser outcomes require an authenticated session; not verified here.
- 40 HTML_STRICT sources can still break when a provider redesigns its page; they now fail loudly with PARSER_ERROR instead of silently.
- SDK latest-major intelligence is per provider (not per package/ecosystem) and covers 3 providers.
- `latest_event_at` requires the new migration; without it the API reports `latest_events_available: false` instead of a fake date.
- No live webhook/browser E2E of the dashboard matrix.

## 8. Migration & deployment requirements

1. Apply `db/migration_provider_reliability.sql` (Supabase SQL editor) for `latest_event_at` and the aggregate index.
2. Deploy backend + frontend (not done; requires authorization).
3. After deploy, open Dashboard → Providers authenticated and confirm the health counts.
