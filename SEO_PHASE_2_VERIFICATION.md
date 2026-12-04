# Breaklytix — SEO Phase 2 Verification Evidence

**Date:** 2026-12-04 · **Environment:** local production build (`next build` + `next start` on `127.0.0.1:3000`).
**Important:** production `breaklytix.site` was **not** redeployed. All results below are from the modified working tree built locally.

---

## 1. Build, type and test results

| Command | Result |
|---|---|
| `npx tsc --noEmit` | Clean — no diagnostics |
| `npm run build` | **BUILD_EXIT=0**; route table generated; static/dynamic classification intact |
| `npm run test:share` | `pass 10`, `fail 0`, `cancelled 0`, `skipped 0` (437 ms) |
| Backend `pytest -q` | `466 passed, 2 warnings, 6 subtests passed` (23.29 s) |
| `npm run seo:validate` (against local build) | `sitemap URLs: 34 (checked 34)`, `internal links: 40`, **FAILURES: 0, WARNINGS: 0** |

Note: `npm test` does not exist in this repo; the frontend test script is `test:share` (10 share-text assertions). The SEO validator originally reported 4 failures from an obsolete robots policy assertion; after aligning that assertion with Phase 1 evidence (`X-Robots-Tag`/noindex instead of robots disallow), it reports 0 failures — see implementation record M3.

---

## 2. Public URL re-crawl (34 sitemap URLs, local build)

| Check | Result |
|---|---|
| HTTP 200 | **34/34** |
| `index, follow` meta robots | **34/34** |
| Exactly one self-canonical HTTPS URL | **34/34** |
| `X-Robots-Tag` on public pages | **0** (correct) |
| Exactly one H1 | **34/34** |
| `lang="en"` | **34/34** |
| Viewport meta | **34/34** |
| JSON-LD parse/missing-field errors | **0** |
| Crawl errors | **0** |

---

## 3. Private route verification (16 probes, local build)

| Route | HTTP | Meta robots | X-Robots-Tag | Canonical | User data in HTML |
|---|---:|---|---|---|---|
| `/login` | 200 | noindex, nofollow | noindex, nofollow | self (pre-existing) | none |
| `/auth/github`, `/auth/callback` | 200 | noindex, nofollow | noindex, nofollow | none | none |
| `/dashboard` + `/billing`, `/onboarding`, `/settings`, `/repos`, `/alerts` | 200 | noindex, nofollow | noindex, nofollow | none | none |
| `/admin`, `/admin/users`, `/admin/settings` (unauthenticated) | 307 → login | n/a (redirect) | noindex, nofollow | none | none |
| `/legal-acceptance`, `/checkout`, `/authorize/test-token` | 200 | noindex, nofollow | noindex, nofollow | none | none |
| `/scan/{unknown-id}` | 404 | noindex, nofollow | noindex | none | none |

Backend auth boundary (unchanged): `/auth/me`, `/admin/overview`, `/admin/users`, `/admin/settings` → 401 without bearer token.

---

## 4. `X-Robots-Tag` before/after

| Segment | Before | After (local build) |
|---|---|---|
| 34 public pages | no header | **no header** (unchanged; `index, follow` meta preserved) |
| Private routes | no header | `noindex, nofollow` (or `noindex` for `/scan/:id`) |
| `/admin/*` 307 redirects | no header | `noindex, nofollow` on the redirect response |

---

## 5. Robots / sitemap / redirects

| Check | Evidence |
|---|---|
| `robots.txt` | `User-Agent: *`, `Allow: /`, `Sitemap: https://breaklytix.site/sitemap.xml`; no `Disallow:` for any public or private path; `/_next/` never blocked |
| `sitemap.xml` | 34 `<loc>` entries; all HTTPS; 34 unique; 0 private/redirect/404 URLs; real `lastModified` values from `CONTENT_UPDATED`/`DOC_SEO` |
| HTTP→HTTPS | 308 single hop (verified previously against production; unchanged in code) |
| WWW→apex | 308 single hop (unchanged in code) |
| Trailing slash | `/api-breaking-changes/` → 308 `/api-breaking-changes` |
| Legacy redirects | `/signup`, `/get-started` → 308 `/auth/github`; `/docs/changelog` → 308 `/docs/providers` |
| Chains/loops | 0 |

---

## 6. Structured-data validation (rendered HTML)

| Metric | Result |
|---|---|
| Pages with JSON-LD | 34 |
| JSON-LD blocks | 71 |
| Parse errors | **0** |
| Missing required fields | **0** |
| `Review` / `AggregateRating` | **0** (no fabricated ratings) |
| Conflicting duplicate `@id` | **0** |
| Homepage types | AggregateOffer, Answer, FAQPage, Organization, Question, SoftwareApplication, WebSite |
| Pricing types | Answer, Brand, FAQPage, Offer, Organization, Product, Question |
| `logo.png` | 200 image/png (Phase 1 check) |

SEMrush's single "Structured data that contains markup errors" flag was **not reproducible** in this validation; no markup was changed speculatively.

---

## 7. Internal linking after M2

| Check | Result |
|---|---|
| `/providers` → `/docs/providers` contextual link | Present ("How provider coverage and detection work") |
| Provider-specific external anchor text | Present (190 provider-named anchor occurrences) |
| `nofollow` on `/providers` external links | Still 72 — policy decision deferred, not silently changed |
| Internal links checked by validator | 40, 0 broken |

---

## 8. Comparison with Dec 4 SEMrush baseline

| Metric | Dec 4 baseline | Local Phase 2 build | Change |
|---|---:|---:|---|
| Public indexable URLs | 34 (self-canonical, index/follow) | 34 (verified) | unchanged |
| 2xx / 3xx / 4xx / 5xx (crawled set) | 43 / 1 / 0 / 0 | 34 public 200; 308 redirects; 404 for unknown; no 5xx | equivalent, no regression |
| Pages without canonical | 9 (all private) | 9 private remain (intentional); 34 public all canonical | correct |
| Blocked from crawling | 6 (stale) | 0 blocked; private noindex + X-Robots-Tag | improved signal clarity |
| Structured-data parse errors | 1 reported | 0 reproduced | unresolved flag remains |
| Low text-to-HTML ratio | 29 | unchanged (RSC payloads, benign) | accepted |
| External nofollow | 72 | 72 (policy pending) | unchanged |
| Orphaned sitemap page | 1 (normalization artifact) | sitemap = canonical no-slash form; contextual internal link added to docs | mitigated, GSC notice needs recrawl |
| `X-Robots-Tag` on private | 0 | private routes covered | improved |
| Provider anchor text | generic ×72 | provider-specific | improved |

---

## 9. What was NOT verified (honest gaps)

- **Production deployment:** not performed; live site still runs the previous build. Requirements say deploy only with explicit authorization.
- **Google Search Console data:** no access; "Validate Fix"/"Request indexing" and actual index status are user-side actions.
- **Core Web Vitals field data:** no CrUX/PSI/RUM available; no LCP/INP/CLS claims.
- **Third-party Schema.org validator / Rich Results Test:** not available offline; validation here is structural (parse + required fields), not a Google tool result.
