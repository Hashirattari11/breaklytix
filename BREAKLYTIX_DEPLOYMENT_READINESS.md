# Breaklytix Deployment Readiness

**Date:** 2026-12-10 · **Update (same day):** the frontend and backend were deployed after explicit authorization (`b67962c`), and live verification was run. Remaining external configuration is listed in §2.

---

## 0. Live verification after deployment

| Check | Result |
|---|---|
| `/changelogs` + 4 provider pages | 200, `index, follow`, 1 H1 |
| `/changelogs/<unknown>` | 404, noindex |
| Sitemap | 46 URLs, 5 changelog pages |
| `/docs` README badge section | Live |
| `POST /webhooks/github` | 503 "Webhook is not configured" (fail closed, as designed) |
| `GET /channels` unauthenticated | 401 |
| `POST /dependencies/analyze` unauthenticated | 401 |
| `GET /changelog/providers` | 200 (44 providers) |
| Provider pages with real data | Stripe 1 entry, OpenAI 50, Twilio 39, Shopify 50 (all with official source URLs and real dates) |

---

## 1. Readiness checks

| Check | Result |
|---|---|
| Backend imports (152 API paths registered) | Pass |
| Backend full test suite | 527 passed |
| Frontend TypeScript | Clean |
| Frontend production build | exit 0 |
| SEO validator (46 URLs) | 0 failures |
| DB migration file prepared | `db/migration_feature_roadmap.sql` |
| Deployment executed | **Yes** (authorized): frontend + backend, commit `b67962c` |

## 2. Required before verification on production

| # | Step | Who | Why |
|---|---|---|---|
| 1 | Apply `db/migration_feature_roadmap.sql` in the Supabase SQL editor (project `khvzefeehqmhuyyzhfqh`) | Operator | Enables channel history, webhook idempotency and PR policies (features degrade honestly without it) |
| 2 | Set `GITHUB_WEBHOOK_SECRET` in Vercel backend env | Operator | Webhook endpoint returns 503 (fail closed) without it |
| 3 | In GitHub App settings: set the webhook URL to `https://backend-virid-ten-43.vercel.app/webhooks/github`, subscribe to **Pull request** events, grant **Pull requests: write** and **Commit statuses: write** | Operator | Feature 2 end-to-end |
| 4 | Authorize deployment (`vercel --prod` for frontend, push for backend) | User | Rule: no deploy without explicit authorization |
| 5 | Create a real Discord/Teams webhook and send a test from Settings → Integrations | User | Feature 4 live verification |
| 6 | Open a real PR in an installed repo and confirm comment + status | Operator | Feature 2 VERIFIED |
| 7 | Submit the updated sitemap in GSC (46 URLs) | User | Discoverability of changelog pages |

## 3. Environment variables

| Variable | Needed | Status |
|---|---|---|
| `GITHUB_WEBHOOK_SECRET` | Yes for F2 | Not set |
| `GITHUB_APP_ID`, `GITHUB_APP_PRIVATE_KEY`, `GITHUB_APP_SLUG` | Yes for F2 (installation token) | Existing agency configuration |
| `TOKEN_ENCRYPTION_KEY` | Yes for F4 | Existing |
| `SLACK_*` | Existing Slack | Existing |
| No new variable for Discord/Teams | Webhooks are per-user, stored encrypted | — |

## 4. Rollback plan

- Frontend: Vercel instant rollback to the previous deployment.
- Backend: revert the commit / redeploy previous Vercel deployment.
- DB: the migration is additive (`create table if not exists`) and needs no rollback; the new tables can be dropped later without affecting existing data.
- The webhook endpoint returns 503 when the secret is absent, so removing the secret disables F2 safely.

## 5. Deployment verdict

**Deployed and live.** All builds passed. Feature 2 fails closed (503) until `GITHUB_WEBHOOK_SECRET` is set and the GitHub App webhook is configured. Features 4 and 7 degrade gracefully: channel management returns 503/empty until `db/migration_feature_roadmap.sql` is applied, and the changelog hub already serves real verified data.

Remaining work is external configuration only (§2), not product code.
