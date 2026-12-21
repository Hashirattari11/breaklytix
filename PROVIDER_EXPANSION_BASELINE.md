# Breaklytix — Provider Expansion Baseline (Phase 0 Audit)

**Date:** 2026-12-21 · **Mode:** read-only audit. No source code, dependency, migration, deployment or production configuration was changed.
**Method:** direct inspection of the current repository + live production probes. Previous reports were cross-checked against the code, not trusted as-is.

---

## 1. Verified architecture

| Layer | Implementation | Verified fact |
|---|---|---|
| Frontend | Next.js 15 App Router (`frontend/`) | Provider registry `lib/providers/registry.ts` = 44 entries, all `monitoringStatus: "supported"`, all `detectionEnabled: true` |
| Backend API | FastAPI (`backend/app/`) | 152 documented API paths; provider routers for repos, health, changelog, impact, fixes, instant scan, dependencies |
| Provider sources | `changelog/sources.py` | 44 `ProviderSource` entries; 40 `HTML_STRICT`, 2 `RSS` (Shopify, GitHub), 2 `GITHUB_RELEASES` (Redis, Sentry), 0 `NONE` |
| Adapters | `changelog/adapters.py` → `changelog/parsers/__init__.py` | `AdapterFactory` builds one adapter per provider; `FETCHERS` has exactly 44 entries |
| Detection signatures | `signatures.py` | `API_SIGNATURES` covers 44 providers; `MONITORED_APIS` is derived from the source registry (44); `PLANNED_APIS` = 0 |
| Matching | `changelog/matching.py`, `instant_scan.match_risks` | Provider + endpoint/SDK/symbol/value matching with confidence; provider-name-only overlap is discarded |
| SDK mapping | `health/dependencies.py` | 15 providers mapped across npm/pip/gem/composer/gomod; latest-major known for 3 (Stripe 18, SendGrid 8, Supabase 2) |
| Parsers | `changelog/base.py` | Strict HTML/RSS/releases; failure detection raises `FetchError` instead of returning "no changes"; entries deduped; RFC 3986 URL resolution |
| HTTP safety | `changelog/base.py` | Per-request timeout derived from `FETCH_TIMEOUT_SECONDS` (10 s default); 2-attempt retry for transient errors only (connection, timeout, 429, 5xx), never 4xx; SSRF host allow-list |
| Scheduling | `changelog/scheduler.py` | Daily 06:00 UTC run, bounded thread pool, per-provider hard timeout, total budget |
| Duplicate events | `changelog/fingerprint.py`, `store_entries` | Fingerprint/external-id upsert → duplicates update `last_seen_at`, never insert twice |
| Health monitoring | `provider_monitoring_status` + `changelog/router.py` | Honest outcome statuses; matrix exposes `health`, `last_success_at`, `latest_event_at`, `counts`; never-fetched = `NOT_VERIFIED` |
| Dashboard | `dashboard/providers/page.tsx`, admin panels | Monitoring Matrix with health/status/source/last fetch/latest event/error; admin counters use the derived `MONITORED_APIS` |
| Production | `breaklytix.site` + `backend-virid-ten-43.vercel.app` | Both reachable (200); `GET /changelog/providers` returns 44 |

## 2. Implementation status summary

| Capability | Count |
|---|---:|
| Provider integration (code detection) | 44 |
| Official changelog source configured | 44 |
| Breaking-change matching capable | 44 |
| SDK package mapped | 15 |
| Verified latest-major (version verdicts) | 3 |
| Registered but non-functional | 0 |
| Documentation-only | 0 |

## 3. Provider inventory

| # | Provider | Category | Source format | SDK package(s) | Latest-major verdict |
|---|---|---|---|---|---|
| 1 | Anthropic (`anthropic`) | ai | HTML_STRICT | npm:@anthropic-ai/sdk, pip:anthropic | Package mapped, version unknown |
| 2 | ElevenLabs (`elevenlabs`) | ai | HTML_STRICT | Not mapped | No SDK mapping |
| 3 | Google AI / Gemini (`googleai`) | ai | HTML_STRICT | Not mapped | No SDK mapping |
| 4 | Hugging Face (`huggingface`) | ai | HTML_STRICT | Not mapped | No SDK mapping |
| 5 | OpenAI (`openai`) | ai | HTML_STRICT | npm:openai, pip:openai | Package mapped, version unknown |
| 6 | Intercom (`intercom`) | analytics | HTML_STRICT | Not mapped | No SDK mapping |
| 7 | Mixpanel (`mixpanel`) | analytics | HTML_STRICT | Not mapped | No SDK mapping |
| 8 | PostHog (`posthog`) | analytics | HTML_STRICT | npm:posthog-js, pip:posthog | Package mapped, version unknown |
| 9 | Segment (`segment`) | analytics | HTML_STRICT | Not mapped | No SDK mapping |
| 10 | AWS (`aws`) | cloud | HTML_STRICT | Not mapped | No SDK mapping |
| 11 | Cloudinary (`cloudinary`) | cloud | HTML_STRICT | Not mapped | No SDK mapping |
| 12 | DigitalOcean (`digitalocean`) | cloud | HTML_STRICT | Not mapped | No SDK mapping |
| 13 | Firebase (`firebase`) | cloud | HTML_STRICT | npm:firebase, pip:firebase-admin | Package mapped, version unknown |
| 14 | Vercel (`vercel`) | cloud | HTML_STRICT | npm:vercel, pip:vercel | Package mapped, version unknown |
| 15 | Discord (`discord`) | communication | HTML_STRICT | Not mapped | No SDK mapping |
| 16 | Mailgun (`mailgun`) | communication | HTML_STRICT | Not mapped | No SDK mapping |
| 17 | Postmark (`postmark`) | communication | HTML_STRICT | Not mapped | No SDK mapping |
| 18 | Pusher (`pusher`) | communication | HTML_STRICT | Not mapped | No SDK mapping |
| 19 | Resend (`resend`) | communication | HTML_STRICT | npm:resend, pip:resend | Package mapped, version unknown |
| 20 | SendGrid (`sendgrid`) | communication | HTML_STRICT | npm:@sendgrid/mail, pip:sendgrid | Known major v8 |
| 21 | Slack (`slack`) | communication | HTML_STRICT | npm:@slack/web-api, pip:slack-sdk | Package mapped, version unknown |
| 22 | Telegram (`telegram`) | communication | HTML_STRICT | Not mapped | No SDK mapping |
| 23 | Twilio (`twilio`) | communication | HTML_STRICT | gem:twilio-ruby, npm:twilio, pip:twilio | Package mapped, version unknown |
| 24 | Twitter (X) (`twitter`) | communication | HTML_STRICT | Not mapped | No SDK mapping |
| 25 | WhatsApp (`whatsapp`) | communication | HTML_STRICT | Not mapped | No SDK mapping |
| 26 | Zoom (`zoom`) | communication | HTML_STRICT | Not mapped | No SDK mapping |
| 27 | Airtable (`airtable`) | database | HTML_STRICT | Not mapped | No SDK mapping |
| 28 | MongoDB (`mongodb`) | database | HTML_STRICT | Not mapped | No SDK mapping |
| 29 | Redis (`redis`) | database | GITHUB_RELEASES | Not mapped | No SDK mapping |
| 30 | Supabase (`supabase`) | database | HTML_STRICT | npm:@supabase/supabase-js, pip:supabase | Known major v2 |
| 31 | Algolia (`algolia`) | devtools | HTML_STRICT | npm:algoliasearch, pip:algoliasearch | Package mapped, version unknown |
| 32 | Auth0 (`auth0`) | devtools | HTML_STRICT | Not mapped | No SDK mapping |
| 33 | Clerk (`clerk`) | devtools | HTML_STRICT | Not mapped | No SDK mapping |
| 34 | GitHub (`github`) | devtools | RSS | npm:@octokit/rest, pip:PyGithub | Package mapped, version unknown |
| 35 | Sentry (`sentry`) | devtools | GITHUB_RELEASES | npm:@sentry/node, pip:sentry-sdk | Package mapped, version unknown |
| 36 | YouTube (`youtube`) | media | HTML_STRICT | Not mapped | No SDK mapping |
| 37 | Mapbox (`mapbox`) | other | HTML_STRICT | Not mapped | No SDK mapping |
| 38 | Notion (`notion`) | other | HTML_STRICT | Not mapped | No SDK mapping |
| 39 | OpenWeather (`openweather`) | other | HTML_STRICT | Not mapped | No SDK mapping |
| 40 | SerpApi (`serpapi`) | other | HTML_STRICT | Not mapped | No SDK mapping |
| 41 | PayPal (`paypal`) | payment | HTML_STRICT | Not mapped | No SDK mapping |
| 42 | Plaid (`plaid`) | payment | HTML_STRICT | Not mapped | No SDK mapping |
| 43 | Shopify (`shopify`) | payment | RSS | gem:shopify_api, npm:@shopify/shopify-api, pip:shopifyapi | Package mapped, version unknown |
| 44 | Stripe (`stripe`) | payment | HTML_STRICT | composer:stripe/stripe-php, gem:stripe, gomod:github.com/stripe/stripe-go, npm:stripe, pip:stripe | Known major v18 |

## 4. Database schema and pending migrations

Migration files present in `db/` (read-only inspection; applied state cannot be verified without production DB access):

| File | Purpose | Applied state |
|---|---|---|
| `schema.sql`, `schema_phase2.sql`, `schema_phase3.sql`, `migration_phase_b.sql` | Core schema (users, repos, scans, findings, changelog_events, alerts, fixes, billing) | Assumed applied (production works) |
| `migration_paddle_billing.sql` | Paddle billing | Unknown |
| `migration_instant_scan.sql`, `migration_instant_scan_user_id.sql`, `migration_instant_scan_p1.sql` | Instant scan tables/columns | P1 reported pending earlier; unverified now |
| `migration_digital_twin.sql` | Digital twin | Unknown |
| `migration_alerts_test_alerts.sql`, `migration_detection_email.sql`, `migration_all_pending.sql`, `migration_agency_github_app.sql`, `migration_admin_columns.sql`, `migration_admin_management.sql` | Feature-specific columns/tables | Unknown |
| `migration_feature_roadmap.sql` | Channels, deliveries, webhook deliveries, PR policies | Unknown / likely pending |
| `migration_provider_reliability.sql` | `provider_latest_events()` + index | **Not applied in this session**; status unverified |

No migration was run. No database was touched.

## 5. Automated tests and coverage

| Check | Result (2026-12-21) |
|---|---|
| Backend `pytest -q` | **568 passed**, 0 failed, 6 subtests passed |
| Frontend `tsc --noEmit` | Clean |
| Frontend `next build` (last run) | exit 0 |
| Provider consistency tests | 44 across four registries, coverage counters, parser fixtures, retries, SSRF, SDK shape |

Coverage gaps: live provider fetches are not tested (network), authenticated dashboard flows are not tested in this environment, and no frontend unit test runner exists beyond `test:share`.

## 6. Production deployment status

Verified live (read-only HTTP): frontend 200, backend 200, public changelog providers 44. Vercel deployments were last observed as **Ready (Production)** for both projects. Authenticated health counts cannot be read from this session.

## 7. Audit verdict

The 44-provider system is real, consistent and tested. The main unresolved items are external: production DB migration state, authenticated health counts, and 40 HTML_STRICT sources whose page structure can change (now fail loudly rather than silently).
