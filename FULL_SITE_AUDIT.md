# Breaklytix — Full Website Audit (routes, tabs, sections, features)

**Date:** 2026-12-19 · **Environment:** production (`https://breaklytix.site`) + backend OpenAPI (`backend-virid-ten-43.vercel.app`) + source inspection. Read-only audit except the one UI bug fix listed in §6.

---

## 1. Frontend routes audited

**74 concrete routes** checked live:

| Group | Count | Result |
|---|---:|---|
| Public marketing, SEO, legal, docs, glossary, blog, changelog hub | 30 | All HTTP 200, `index, follow`, exactly one H1, self-canonical |
| Private app (dashboard pages, settings tabs, integrations, API keys, admin sections, authorize, checkout, consent, login, auth callbacks) | 44 | All `noindex, nofollow` or 307 → login; 0 indexable private pages; 0 data leaks |
| Unknown share id `/scan/{random}` | 1 | 404 + noindex (correct) |

No route returned an unexpected error status.

## 2. Sitemap and robots

- `sitemap.xml`: 47 URLs, unique, HTTPS, all 200, all indexable, 0 private URLs.
- `robots.txt`: `Allow: /` for all user agents (plus explicit private prefixes), 0 `Disallow`, sitemap declared.
- Every public page found in the repo appears in the sitemap; nothing private does.

## 3. Backend features (OpenAPI)

**162 documented endpoints probed without credentials:**

| Result | Count | Meaning |
|---|---:|---|
| 401 Unauthorized | 142 | Auth enforced (expected) |
| 422 Validation | 7 | Body validated before auth (expected for POST) |
| 200 OK | 6 | Public endpoints (meta, public changelog) |
| 404 Not Found | 4 | Resource-scoped routes with a dummy id |
| 400 Bad Request | 2 | Input validation |
| 503 | 1 | `POST /webhooks/github` fails closed because `GITHUB_WEBHOOK_SECRET` is not configured |
| **500 Internal Server Error** | **0** | No hidden server errors |

Feature groups present in the API: auth, consent, billing, CLI, fixes, repos, changelog, Slack, public API, agency, admin, health, notifications, impact, digital twin, instant scan, badges, webhooks, notification channels, dependencies, public changelog.

## 4. Navigation, tabs and sections

- **Dashboard sidebar:** 12 top-level items + 4 section groups; every `href` maps to an existing route.
- **Admin sidebar:** 12 sections (Overview, Users, Subscriptions, API Monitoring, Repositories, Analytics, Notifications, Alert Queue, Instant Scan Funnel, System Health, Security & Audit, Settings) — every route exists.
- **Settings tabs:** General, Notifications, Email, Billing, Session — all render.
- **47 unique static internal links** in source: all resolve to existing routes. 0 dead `href="#"`, 0 empty hrefs, 0 empty click handlers.
- Footer "Guides" column and Related-guides cross-links resolve.

## 5. Code hygiene

- `TODO/FIXME/HACK` in backend: **1**, documented limitation (`health/risk.py`: multi-file issues not yet supported).
- `TODO/FIXME` in frontend: **0**.
- `console.log` left in components: **0**.
- Unused `ComingSoon` placeholder component: none (removed from the only placeholder path by the fix below).
- Decorative emoji in dashboard/features: removed (previous pass), 0 remaining in public HTML.

## 6. Real bug found and fixed

`components/ui.tsx` → `StatusPill` rendered **"Coming soon"** for every status except `monitored`. On `/dashboard/billing` a plan in `trial` or `past_due` was therefore labelled as an unreleased feature.

Fix: explicit labels/tones for `monitored`, `active` (green), `trial`/`trialing` (amber), `past_due`/`suspended`/`cancelled`/`canceled`/`expired`/`unpaid` (red), and a humanized fallback for anything else. No other behaviour changed.

## 7. Responsive check

- Viewport meta present on every HTML page.
- Landing nav: fixed overflow at 800–900 px (links hidden ≤900 px, compact CTA shown) — verified in the browser at 800 px with **0 horizontal overflow**.
- Content grids use `auto-fit/minmax` and `flex-wrap`; no fixed-width layout on audited public pages.

## 8. SEO/AEO/GEO state (already documented in detail)

- 47/47 public URLs: unique title + description, one H1, HTTPS self-canonical, valid JSON-LD, OG/Twitter.
- 34 FAQ-bearing pages, Organization `sameAs`, glossary, changelog provider pages with real sourced entries.
- Lighthouse production: **Accessibility 100 · Best Practices 100 · SEO 100** (0 failing audits).

## 9. Remaining known limitations (honest)

1. `GITHUB_WEBHOOK_SECRET` not configured → PR webhook returns 503 (fail-closed); needs GitHub App settings.
2. `db/migration_feature_roadmap.md` migration not applied → Discord/Teams storage and PR policies degrade gracefully.
2. No real Discord/Teams webhook tested end-to-end.
3. Multi-file issue grouping not supported (`health/risk.py` TODO).
4. Core Web Vitals field data unavailable (CrUX has insufficient data); PSI lab only.
5. GSC-side stale reports need "Validate Fix" by the account owner.
6. `llms.txt` formatting notice (low priority).
7. Visual mobile QA beyond viewport/overflow checks not automated.

## 10. Verdict

No broken route, dead tab, missing feature page, exposed private page or backend 500 was found. The only functional UI defect (StatusPill) was fixed. The site is internally consistent across public and private surfaces.
