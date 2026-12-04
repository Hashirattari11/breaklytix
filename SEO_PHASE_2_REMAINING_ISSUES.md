# Breaklytix — SEO Phase 2 Remaining Issues

**Date:** 2026-12-04 · **Scope:** items not resolved by Phase 2 code changes, with honest status and next action.
Nothing here is marked complete without evidence. See `SEO_PHASE_2_VERIFICATION.md` for what was verified.

---

## 1. Open items

| # | Issue / URL | Evidence | Status | Next action | Owner | Risk if deferred |
|---:|---|---|---|---|---|---|
| R1 | GSC still shows "Blocked by robots.txt" for `/dashboard`, `/auth/github`, `/legal-acceptance` | Live robots.txt is `Allow: /`; private routes return noindex + X-Robots-Tag | **User-side, not a code defect** | Click **Validate Fix**; resubmit `https://breaklytix.site/sitemap.xml`; request indexing for `/`, `/api-change-monitoring`, `/api-breaking-changes` | GSC owner | Report stays stale 1–2 weeks |
| R2 | SEMrush "Structured data markup errors: 1" | Local validation: 71 JSON-LD blocks, 0 parse errors, 0 missing fields; no `Review`/`AggregateRating` | **Not reproducible** | Run the exact URLs through Schema.org Validator / GSC Rich Results Test; only change markup if a real error appears | SEO owner | Cosmetic audit flag |
| R3 | `Offer.availability: InStock` on `/` and `/pricing` while billing readiness unconfirmed | Prices match visible content and `/docs/billing`; earlier ops audit found Paddle keys absent in production | **Needs product decision** | If not purchasable, remove `availability` (or `Offer` nodes) until billing is live; keep visible prices unchanged | Product/ops | Machine-readable claim may overstate availability |
| R4 | `/providers` — 72 external links with `rel="...nofollow"` | Source explicitly sets nofollow; SEMrush notices it | **Policy decision deferred** | Choose keep (deliberate, no ranking harm) or drop `nofollow` (keep `noopener noreferrer`) for citation value; document decision | SEO/product owner | Notice persists; no functional harm |
| R5 | 5 SEO landing pages share template — word-level overlap 0.38–0.44 | Unique H1/H2/FAQ per page; not duplicate content | **Deferred to content phase (P2)** | Deepen unique, product-supported sections per page; do not create new near-identical pages | Content owner | Weaker topical distinctness |
| R6 | `/contact` 183 visible words (only low-word-count page) | SEMrush's single "low word count" | **Accepted by intent** | Optional: add factual "what to include in a report" / response-expectation copy; no invented SLA | Support owner | Minor thinness notice |
| R7 | Core Web Vitals (LCP/INP/CLS) not measured | No CrUX/PSI/RUM access in this environment | **Measurement gap** | Add `web-vitals` RUM or check CrUX/PSI before performance work | Dev/perf owner | No evidence-based perf optimisation |
| R8 | `/llms.txt` SEMrush "formatting issues" notice | 200, plain text, ~5 KB | **Low priority** | Optional format cleanup; not a Google ranking factor | SEO owner | Cosmetic |
| R9 | `/favicon.ico` 404 when requested directly | Next.js `app/icon.png` exists and is emitted as `<link rel="icon">` (200) | **Cosmetic** | Optional classic-path alias if a third-party tool requires it | Dev owner | Browser uses icon.png; no user impact |
| R10 | Low text-to-HTML ratio on 29 pages | Caused by Next.js RSC flight payloads + inline JSON-LD; real content 438–1602 words/page | **Accepted by design** | Do not strip markup to chase the score | — | False optimisation risk |
| R11 | Production deployment | All verification ran on a local production build | **Blocked on authorization** | User must explicitly authorize deployment; then re-run the same checks on `breaklytix.site` | User | Production still serves pre-Phase-2 build |
| R12 | Local `/admin` probes returned 307 → login (production previously 200 shell) | Unauthenticated local requests trigger the server auth gate redirect | **Expected local behaviour** | No action; verify again post-deploy with production checks | — | None |

---

## 2. Intentional non-changes (decisions, not oversights)

1. **robots.txt not disallowing private routes** — Phase 1 evidence: a disallow hides the noindex signal and recreates the stale GSC "Blocked by robots.txt" report. Authentication/authorization, not robots.txt, protects private data.
2. **No canonical added to private routes** — would contradict their noindex and the 308 redirects.
3. **Homepage sitemap URL kept as `https://breaklytix.site`** (no trailing slash) — this is the exact canonical form; changing it would make the sitemap disagree with the canonical (Task 3 requires canonical URLs). The "orphan" notice is a normalization artifact, mitigated by the new contextual internal link.
4. **No new pages, no page deletions, no redirects removed** — all legacy 308 redirects preserved.
5. **No fabricated ratings, reviews, prices or feature claims** — schema and content unchanged in those respects.
6. **No UI redesign, no animation/bundle/image changes** — outside Phase 2 scope.

---

## 3. Validator policy adjustment (disclosed)

`frontend/scripts/validate-seo.mjs` asserted the September 2026 robots policy (`Disallow: /dashboard /admin /auth /legal-acceptance`). Phase 1 determined that policy was harmful. The assertion was changed to require `Allow: /` and **no** disallow for those prefixes. This is a test/policy alignment, not a weakening of SEO checks — the validator still checks sitemap URLs, canonicals, JSON-LD, indexability and internal links, and now reports 0 failures. It is recorded here so the change is auditable.

---

## 4. Definition of done for the next checkpoint

Phase 2 code work is complete and locally verified. It becomes fully complete when:
1. User authorizes deployment and the same verification suite passes against `https://breaklytix.site`.
2. GSC "Blocked by robots.txt" is validated and the sitemap resubmitted (user-side).
3. R2–R4 receive explicit owner decisions (validator result, billing availability, nofollow policy).
