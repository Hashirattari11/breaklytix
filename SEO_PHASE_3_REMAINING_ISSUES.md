# Breaklytix — Phase 3 Remaining Issues & Phase 4 Next Steps

**Date:** 2026-12-04 · Status after Phase 3 implementation and verification.

---

## 1. Open items

| # | Issue | Evidence | Status | Next action | Owner |
|---:|---|---|---|---|---|
| R1 | GSC "Blocked by robots.txt" still stale | Live robots `Allow: /`; private routes noindex + X-Robots-Tag | **User-side** | Validate Fix; resubmit sitemap; Request indexing for `/`, `/api-change-monitoring`, `/api-breaking-changes` | GSC owner |
| R2 | SEMrush 1 structured-data error not reproducible | 71 JSON-LD blocks, 0 parse errors, 0 missing fields; names now match titles | **Unresolved flag** | Run Schema.org Validator / Rich Results Test on changed pages; change markup only if a real error is returned | SEO owner |
| R3 | `Offer.availability: InStock` vs billing readiness | Prices match visible content; Paddle keys previously absent | **Product decision pending** | Remove `availability`/`Offer` if not purchasable; keep visible prices | Product/ops |
| R4 | `/providers` 72 external `nofollow` links | Deliberate `rel="noopener noreferrer nofollow"` | **Policy pending** | Keep or drop `nofollow` for citation value; document decision | SEO owner |
| R5 | SEO-template overlap still 0.309–0.426 | Reduced from 0.383–0.439; H1/H2 unique | **Improved, not eliminated** | Phase 4: deepen with provider-specific, product-supported examples; do not add duplicate pages | Content owner |
| R6 | Low text-to-HTML ratio (29 pages) | Next.js RSC payloads + JSON-LD; real word counts 438–1603 | **Accepted by design** | No action; do not strip markup | — |
| R7 | Core Web Vitals not measured | No CrUX/PSI/RUM data | **Measurement gap** | Add `web-vitals` RUM or PSI check before perf work | Dev/perf |
| R8 | Visual mobile responsiveness not emulated | Viewport meta + single H1 verified, but no device harness | **Verification gap** | Run a real mobile emulation pass in Phase 4 | QA |
| R9 | `/llms.txt` formatting notice | 200 plain text | Low priority | Optional cleanup | SEO owner |
| R10 | `/favicon.ico` direct 404 | `app/icon.png` emitted as `<link rel="icon">` (200) | Cosmetic | Optional alias if tool requires classic path | Dev |
| R11 | No keyword volume/difficulty data supplied | No Semrush keyword export in inputs | **Evidence gap** | Obtain keyword export before setting numeric targets; all current targets are intent-based | SEO owner |
| R12 | No production deployment | All Phase 2/3 verification on local production build | **Blocked on authorization** | User must authorize push + `vercel --prod`; then re-run verification live | User |

---

## 2. Resolved during Phase 3

- `/contact` thin content (183 → 306 words) — resolved.
- 5 SEO pages' metadata/JSON-LD inconsistency — resolved (single source constants; names match titles).
- SEO-template overlap reduced (~0.41 → 0.377 avg) — improved.
- Homepage keyword placement in title, description and visible hero copy — resolved.
- New contextual internal links to documentation (5 pages) — resolved.

---

## 3. Explicitly not done (by design)

- No duplicate/doorway landing pages, no new pages, no page deletions.
- No private/dashboard/admin content changes.
- No fabricated keyword volumes, difficulty scores, rankings, reviews, testimonials or customer logos.
- No keyword stuffing or filler text added to chase audit scores.
- No theme/UI redesign, no image asset or bundle changes.
- No deployment.

---

## 4. Exact Phase 4 next steps

1. **Deploy with authorization** (R12): push + `vercel --prod`, then re-run `npm run seo:validate`, the 34-URL crawl, canonical/JSON-LD/ALT checks against `https://breaklytix.site`.
2. **User-side GSC work** (R1): Validate Fix, sitemap resubmit, request indexing; then compare actual coverage.
3. **Decide R3 and R4** (billing schema availability; external nofollow policy) — both need owner input, not code guesswork.
4. **Acquire keyword data** (R11): import Semrush keyword export; only then assign volume/difficulty targets.
5. **Content expansion (grounded)**: new distinct `/github-repository-scanner` page and provider-specific guides following `/docs/stripe-changelog-example`; no near-duplicate landing pages.
6. **Measurement**: add `web-vitals` RUM and run mobile emulation + accessibility pass (R7, R8).
7. **Re-baseline** after deployment and GSC recrawl; update `SEO_BASELINE_METRICS.md` with real field data.

---

## 5. Phase 3 completion statement

Implementation and verification evidence are documented in `SEO_PHASE_3_IMPLEMENTATION.md`, `SEO_PHASE_3_KEYWORD_MAPPING.md`, `SEO_PHASE_3_METADATA_REPORT.md`, `SEO_PHASE_3_CONTENT_IMPROVEMENTS.md` and `SEO_PHASE_3_VERIFICATION.md`. All local checks pass. Phase 3 is **not** marked complete for production until R12 (deployment) and the user-side GSC actions are done.
