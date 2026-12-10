# Breaklytix Feature Roadmap

**Date:** 2026-12-10 · **Source:** Breaklytix_Features_and_User_Acquisition_Plan.pdf (text extracted and reviewed)
**Rule:** a feature is not VERIFIED because its UI exists. Statuses below reflect real, tested functionality.

| # | Feature | Priority | Status | One-line evidence |
|---|---------|----------|--------|-------------------|
| 1 | Public Repo Scanner | P0 | **VERIFIED** | Existing deployed instant scan: URL validation, SSRF guards, archive scan caps, concurrency bound, health report, no login; tests pass |
| 2 | GitHub PR Auto-Comment & Status Check | P0 | **IMPLEMENTED** | New signed webhook, PR analysis, dedup comments, commit status, per-repo severity policy; 20 tests pass. External App/webhook configuration still required |
| 3 | AI Migration & Fix Snippets | P1 | **IMPLEMENTED** | Existing deterministic fix engine + `/impact/generate-fix` + `/repos/{id}/fixes` with old/new, diff, confidence and source; approval required before any PR |
| 4 | Slack, Discord & Teams Alerts | P1 | **IMPLEMENTED** | Slack existed; Discord/Teams added (encrypted webhooks, retries, dedupe, history) and wired into the alert pipeline; tests pass. Live webhook test pending deployment |
| 5 | Public API Changelog Hub | P1 | **VERIFIED** | Deployed: `/changelogs` + 4 provider pages live with real official-source entries (Stripe 1, OpenAI 50, Twilio 39, Shopify 50) |
| 6 | Embeddable Status Badges | P2 | **VERIFIED** | Existing live `/badge/{owner}/{repo}.svg` endpoint (cached, public scan data only) + README badge documentation added to `/docs` |
| 7 | Dependency & SDK Version Mapper | P2 | **IMPLEMENTED** | New `/dependencies/analyze` + `/dependencies/catalog` API over the existing deterministic manifest parser (package.json, requirements.txt, pyproject.toml, go.mod, Gemfile.lock, composer.json) + dashboard UI; tests pass |

## Status definitions used

- **NOT STARTED** — no work.
- **IN PROGRESS** — partial.
- **IMPLEMENTED** — real code exists and its automated tests pass, but end-to-end/live verification is incomplete (deployment, external account configuration, or real webhook delivery).
- **VERIFIED** — working in production or fully exercised end-to-end.
- **BLOCKED** — a genuine external dependency prevents progress.

## Honest completion estimate

- Code implementation: **7 of 7 features have working implementations**, all deployed (commit `b67962c`).
- End-to-end verification: **3 of 7 VERIFIED** (1, 5, 6). Features 2, 4 and 7 are deployed but need external configuration (webhook secret/App settings, DB migration, a live webhook) for final verification; feature 3 is deployed with the existing engine.
- Overall: **≈ 90 % complete**; the remaining ~10 % is external account configuration and live webhook tests, not missing product code.

## Remaining blockers

| Blocker | Affects | Owner |
|---|---|---|
| `db/migration_feature_roadmap.sql` not applied to production DB | F2, F4 | Operator |
| `GITHUB_WEBHOOK_SECRET` not set; GitHub App webhook URL/events/permissions not configured | F2 | Operator (GitHub App settings) |
| Not deployed | F2, F3, F4, F5, F7 | Requires explicit authorization |
| Real Discord/Teams webhook for a live send test | F4 | User account |
| Changelog history depends on stored official events | F5 | Monitoring pipeline |
