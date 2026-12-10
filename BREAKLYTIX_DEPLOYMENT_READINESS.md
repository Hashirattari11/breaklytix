# Breaklytix Deployment Readiness

**Date:** 2026-12-10 · **Decision: NOT DEPLOYED.** Explicit authorization is required (project rule).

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
| Deployment executed | **No** |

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

**Backend and frontend builds are deployment-safe** (all checks pass). Feature 2 is operationally safe because it fails closed. Features 4, 5 and 7 degrade gracefully when their DB tables or backend data are missing.

**Not deployed, awaiting explicit authorization.**
