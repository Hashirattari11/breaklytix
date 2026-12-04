# Breaklytix — SEO Phase 2 Implementation Record

**Date:** 2026-12-04 · **Status:** implementation complete on local production build. **NOT deployed** (explicit authorization required).
**Basis:** Phase 1 documents (`SEO_AUDIT_REPORT.md`, `SEO_URL_INVENTORY.md`, `SEO_REMEDIATION_ROADMAP.md`, `SEO_BASELINE_METRICS.md`, `SEO_KEYWORD_MAP.md`) + SEMrush Dec 4 CSV/PDF.

---

## 1. Task status summary

| Task | Status | What happened |
|---|---|---|
| 1 — Canonical URLs | **Verified, no code change** | All 34 indexable public pages already have exactly one self-canonical HTTPS URL. The 9 SEMrush "no canonical" URLs are private routes (by design). |
| 2 — robots.txt | **Verified, no code change** (deliberate exception documented) | Kept `Allow: /`. Disallowing private routes would hide their noindex and recreate the stale GSC "Blocked by robots.txt" report. Phase 1 §P0 explicitly says do not re-add disallow rules. |
| 3 — XML sitemap | **Verified, no code change** | 34 URLs, all HTTPS, unique, all 200, self-canonical, indexable, real `lastModified` from `CONTENT_UPDATED`/`DOC_SEO`. No redirects/404/private URLs. Homepage entry kept as the canonical no-slash form. |
| 4 — HTTP/redirects | **Verified, no code change** | http→https, www→apex, trailing-slash→canonical all single 308 hops; legacy redirects preserved; no chains/loops. |
| 5 — Indexability | **Implemented** (defense-in-depth) | Added `X-Robots-Tag` headers for private route prefixes in `next.config.js`; public pages unaffected. |
| 6 — HTTP status codes | **Verified, no code change** | Public 200, redirects 308, unknown routes 404 + noindex, no fake 200s. |
| 7 — Structured data | **Validated, no code change** | 71 JSON-LD blocks across 34 pages parse with zero errors and zero missing required fields; no fabricated ratings/reviews; SEMrush's 1 error not reproducible. |
| 8 — HTML/language foundations | **Verified, no code change** | `lang="en"`, viewport, charset, exactly one H1, valid hierarchy, no broken internal resources. |
| 9 — Internal linking | **Implemented** | `/providers` → `/docs/providers` contextual link with descriptive anchor; provider changelog links now carry the provider name. |
| 10 — Performance foundations | **Verified, no code change** | Brotli, edge cache, hashed/minified Next bundles, lazy story chunk, fixed-size badges without lazy loading (deliberate for verifiers). |
| 11 — Verification | **Implemented & documented** | Build, tsc, tests, seo validator, local re-crawl, structured-data and redirect checks — see `SEO_PHASE_2_VERIFICATION.md`. |

---

## 2. Modifications (exact, with evidence)

### M1 — `D:\autofix\frontend\next.config.js` (+39 lines)
- **Exact change:** added 8 new `headers()` entries emitting `X-Robots-Tag`:
  - `noindex, nofollow` on `/login`, `/auth/:path*`, `/dashboard/:path*`, `/admin/:path*`, `/legal-acceptance`, `/checkout`, `/authorize/:path*`
  - `noindex` on `/scan/:id` (mirrors its existing `index:false, follow:true` metadata; does not force nofollow)
- **Reason:** Phase 1 P1-5 / Phase 2 Task 5 — private routes were excluded only by meta robots; HTTP-layer repetition adds defense-in-depth without changing routing or access control.
- **URLs affected:** the private routes above only. **No public page matches any pattern.**
- **Before:** no `X-Robots-Tag` on any of 73 audited URLs.
- **After (local build):** all private routes return `X-Robots-Tag: noindex, nofollow` (or `noindex` for `/scan/:id`); 34 public pages return no such header and keep `index, follow`.
- **Verification:** see `SEO_PHASE_2_VERIFICATION.md` §4 — 0 public pages with the header, 16/16 private probes with the expected header, no user data in HTML.

### M2 — `D:\autofix\frontend\app\providers\page.tsx` (+12 / −2 lines)
- **Exact change 1:** after the stats `<dl>`, added a paragraph with a contextual internal link:
  `How provider coverage and detection work` → `/docs/providers`.
- **Exact change 2:** the 72 outbound changelog/release-note anchors changed from generic text ("Official changelog ↗", "Release notes ↗") to provider-specific text and `aria-label`, e.g. `Stripe official changelog ↗`, `Twilio release notes ↗`.
- **Reason:** Phase 1 P2-6 + P2-2 / Phase 2 Task 9 — resolve the flagged "orphan"/authority distribution signal with a genuinely relevant contextual link and descriptive anchors. No new page, no irrelevant links.
- **URLs affected:** `/providers` (source), `/docs/providers` (destination).
- **Before:** no direct `/providers → /docs/providers` link; 72 generic anchors.
- **After:** contextual link present; 190 provider-named anchor occurrences; 72 `nofollow` attributes intentionally unchanged (policy decision pending — see remaining issues).
- **Verification:** local crawl confirmed `contextualLink: true`; `seo:validate` reported 40 internal links, 0 failures.

### M3 — `D:\autofix\frontend\scripts\validate-seo.mjs` (+9 / −1 lines)
- **Exact change:** replaced the assertion `robots.txt must contain /dashboard, /admin, /auth, /legal-acceptance` (interpreted as disallow) with assertions that robots.txt contains `Allow: /` and contains **no** `Disallow:` rule for those prefixes.
- **Reason:** the validator encoded the September 2026 robots policy, which Phase 1 declared harmful (hides noindex, recreates "Blocked by robots.txt" in GSC). This aligns the test with the documented Phase 1 policy — it **adds** two checks and removes none of the sitemap/canonical/JSON-LD/indexability checks.
- **URLs affected:** none (test script only).
- **Before:** `FAILURES: 4` (all "robots.txt does not disallow …").
- **After:** `FAILURES: 0, WARNINGS: 0` with 34 sitemap URLs and 40 internal links checked.
- **Risk noted:** changing a validator is only legitimate when the policy itself changed with evidence; that evidence is Phase 1 §2, §5 and §P0. No production SEO signal was altered by this edit alone.

---

## 3. Task-by-task implementation notes

### Task 1 — Canonicals
Verified on the local build: all 34 public URLs have exactly one canonical, self-referencing, HTTPS, apex domain; 0 canonicals on private routes except `/login` (self-canonical but noindex — pre-existing and intentional). The SEMrush "9 without canonical" correspond to `/dashboard`, `/auth/github`, `/dashboard/billing`, `/dashboard/onboarding`, `/dashboard/settings` and siblings — all private. No canonical was added to them, avoiding contradictions with noindex.

### Task 2 — robots.txt (deliberate non-change)
Phase 2 asked to block private routes "where appropriate"; Phase 1 evidence shows it is **not** appropriate here:
- `/dashboard`, `/auth/*`, `/login`, `/legal-acceptance` are crawlable and return `noindex, nofollow` (now also `X-Robots-Tag`).
- A `Disallow:` would prevent Google from seeing that directive, converting correct "Excluded by noindex" into "Blocked by robots.txt" — the exact stale GSC report the site just cleared.
- robots.txt is **not** an access-control mechanism; authentication/authorization remains the real protection.
The current robots.txt is valid, allows public assets (`/_next/` never disallowed), references the correct sitemap, and does not block the whole site.

### Task 3 — sitemap.xml
`lib/sitemap.ts` already: uses `SITE_URL` (HTTPS apex), `absolute()` maps `/` to `https://breaklytix.site` (the exact canonical form), `lastModified` comes from real per-route dates (`CONTENT_UPDATED`, `DOC_SEO[slug].updated`) — never `new Date()`. 34 unique URLs, no redirects, no 404s, no private routes. No change needed.

### Task 4 — redirects
`next.config.js` `redirects()` and Vercel domain config already implement permanent (308) single-hop redirects. Verified locally: `/api-breaking-changes/ → /api-breaking-changes`, `/signup|/get-started → /auth/github`, `/docs/changelog → /docs/providers`. No unrelated page redirects to the homepage.

### Task 5 — indexability
Meta `robots` default (`index:false, follow:false` in root layout) with per-page public overrides remains the authoritative model; M1 adds HTTP headers for private paths. No public page was deindexed.

### Task 6 — status codes
Public = 200; unknown routes = genuine 404 with `noindex, nofollow`; legacy URLs = 308; private admin routes locally 307 (auth redirect to login — expected for unauthenticated requests). No route was altered to manufacture a perfect status score.

### Task 7 — structured data
Validated with a field-aware parser over rendered HTML: `Organization`, `WebSite`, `SoftwareApplication`+`AggregateOffer`, `Product`+`Offer`, `FAQPage`+`Question`+`Answer`, `BreadcrumbList`, `CollectionPage`/`ItemList`. Zero JSON parse errors, zero missing required fields, zero `Review`/`AggregateRating`, no conflicting duplicate `@id`. No markup changed because no real error was found.

### Task 8 — HTML/language
`lang="en"`, viewport, charset and single-H1 confirmed on all 34 public pages by the local crawl. No document structure changes.

### Task 9 — internal linking
M2 implemented the one justified contextual link and descriptive anchors. No link added purely to inflate counts.

### Task 10 — performance
Brotli + `s-maxage=3600` on public pages; private pages `no-store`; hashed minified Next.js bundles; below-fold story lazy-loaded; badge images deliberately not lazy (directory verifiers need them requested). No UI redesign, no image or bundle changes.

### Task 11 — verification
See `SEO_PHASE_2_VERIFICATION.md`.

---

## 4. Deployment note

**No deployment was performed.** All verification ran against a local `next start` server built from the current working tree. Production (`breaklytix.site`) still serves the previous build. Deployment requires explicit authorization.
