# Breaklytix — Phase 3 Verification Evidence

**Date:** 2026-12-04 · **Environment:** local production build (`next build` + `next start`), not deployed.
**Comparison baseline:** Phase 1 Dec 4 crawl + SEMrush Dec 4 reports.

---

## 1. Build, type and automated tests

| Command | Result |
|---|---|
| `npx tsc --noEmit` | Clean — no diagnostics |
| `npm run test:share` | 10 passed, 0 failed, 0 skipped |
| `npm run build` | **BUILD_EXIT=0**; full route table generated |
| `npm run seo:validate` (local build) | sitemap URLs: 34 (checked 34), internal links: 40, **FAILURES: 0, WARNINGS: 0** |

No backend code changed in Phase 3, so backend pytest was not re-run in this phase (Phase 2: 466 passed).

---

## 2. Rendered-HTML crawl of all 34 indexable URLs

| Check | Before | After |
|---|---:|---:|
| HTTP 200 | 34/34 | 34/34 |
| Self-canonical HTTPS | 34/34 | 34/34 |
| `index, follow` | 34/34 | 34/34 |
| Title length outside 30–70 | 0 | **0** |
| Description length outside 80–165 | 0 | **0** |
| Duplicate titles | 0 | **0** |
| Duplicate descriptions | 0 | **0** |
| Pages without exactly one H1 | 0 | **0** |
| Heading-level skips (h1→h3) | 0 | **0** (17 representative pages checked, incl. all changed) |
| Images missing ALT | 0 | **0** |
| JSON-LD name/description conflicting with meta | 6 pages | **0** |
| Broken internal links | 0 | **0** (40 unique targets) |

---

## 3. Changed-page metrics

| URL | Words before → after | H2 before → after | New docs link | JSON-LD matches title |
|---|---:|---:|---|---|
| `/` | 1602 → 1603 | 16 → 16 | — | yes |
| `/api-change-monitoring` | 493 → 601 | 8 → 9 | `/docs/alerts` | yes |
| `/api-breaking-changes` | 497 → 603 | 8 → 9 | `/docs/breaking-api-changes` | yes |
| `/api-deprecation-monitoring` | 447 → 552 | 8 → 9 | `/docs/code-breaks` | yes |
| `/code-impact-analysis` | 448 → 550 | 8 → 9 | `/docs/repository-scanner` | yes |
| `/third-party-api-monitoring` | 438 → 536 | 8 → 9 | `/docs/providers` | yes |
| `/contact` | 183 → 306 | 6 → 7 | — | yes |

**SEO-page template overlap:** 0.383–0.439 → **0.309–0.426** (avg 0.377). Distinct H1/H2/FAQ retained; no duplicate pages.

---

## 4. Title/description validation

- All 34 titles unique; after changes: 6 metadata updates, 28 intentionally unchanged (each already keyword-bearing, unique and within length limits).
- All 34 descriptions unique; 6 rewritten, 28 unchanged.
- Rendered homepage title is exactly one absolute title: `API Change Monitoring & Code Impact | Breaklytix` (no double brand suffix).
- OG title equals meta title on the homepage and all 5 SEO landing pages.

---

## 5. Mobile / accessibility

| Check | Result |
|---|---|
| Viewport meta | Present on 34/34 public pages (Phase 2/3 verification) |
| `lang="en"` | Present on 34/34 |
| Single H1 per page | Verified |
| Heading hierarchy | Verified (no skips) |
| Image ALT | Verified (0 missing) |
| Full visual mobile emulation | **Not performed** — no browser device harness in this environment. Listed under remaining issues. |

---

## 6. Private-route regression check

Not changed in Phase 3; Phase 2 verification still applies: `/login`, `/auth/*`, `/dashboard/*`, `/admin/*`, `/legal-acceptance`, `/checkout`, `/authorize/*`, `/scan/*` return `noindex, nofollow` (or `noindex` for scan) via meta + `X-Robots-Tag`, are absent from the sitemap, and expose no user data in server HTML.

---

## 7. What was compared against SEMrush Dec 4 baseline

| SEMrush metric | Baseline | Phase 3 local result |
|---|---:|---:|
| Crawled / 2xx | 44 / 43 | 34 public URLs all 200 (+ private/aux probes) |
| Missing/duplicate titles | 0 | 0 |
| Missing/duplicate descriptions | 0 | 0 |
| Missing/multiple H1 | 0 | 0 |
| Low word count | 1 (`/contact`) | **0** (contact now 306 words) |
| Low text-to-HTML ratio | 29 | Still 29 by markup composition — investigated, benign (RSC payloads); no markup stripped |
| Structured-data errors | 1 | 0 reproduced |
| Orphaned sitemap page | 1 | Sitemap canonical form + contextual links; GSC recrawl still user-side |

---

## 8. Honest gaps

- No production deployment (authorization pending).
- No GSC access; no ranking/index-status claims.
- No CrUX/PSI field data; no LCP/INP/CLS claims.
- No visual device emulation for mobile responsiveness (viewport meta verified only).
- No keyword volume/difficulty tool data; none invented.
