# Breaklytix — Phase 4 Programmatic SEO Feasibility

**Date:** 2026-12-04 · **Decision:** do not build programmatic pages in Phase 4. Revisit only with verified inputs.

---

## 1. Evaluation criteria (all five must pass)

1. Genuine search demand (evidence required — none supplied).
2. Unique value per page, not a template with a swapped provider name.
3. Information can be maintained accurately over time.
4. Pages are not near-duplicates of each other or of existing pages.
5. The product genuinely supports the subject.

---

## 2. Candidate assessment

| Candidate | Demand evidence | Unique value | Maintainability | Duplicate risk | Product support | Verdict |
|---|---|---|---|---|---|---|
| Provider information pages (`/providers/stripe`, etc.) | Not supplied | Low — mostly repeated directory fields | High churn: changelog URLs and detection rules change | **High** vs existing `/providers` directory | Yes (44 providers) | **No** — would create 44 thin near-duplicates |
| Provider-specific changelog resources | Not supplied | Medium if each includes a genuinely different worked example | Medium — must re-verify official sources | Medium vs `/docs/stripe-changelog-example` | Partly (monitoring, not hosting changelogs) | **Defer** — at most a few reviewed guides, not generated sets |
| API compatibility guides | Not supplied | Medium if tied to distinct failure modes | Medium | Medium vs cluster A/B articles | Yes (breaking-change detection) | **Defer** — write editorial articles first |
| Integration documentation pages | Not supplied | Low — docs already cover features | High churn with product changes | **High** vs `/docs/*` | Yes | **No** — existing docs are the canonical source |
| Provider-specific monitoring guides | Not supplied | Medium with verified, maintained data | Low — requires per-provider review | High vs SEO landing pages | Yes (44 providers) | **Defer** until data pipeline + editorial review exist |

---

## 3. Why not now

- No keyword export was supplied; no volume/difficulty figures may be invented.
- The existing `/providers` page already lists all 44 providers with official source links and is a single, maintained, indexable directory — splitting it would create doorway-style duplication.
- Auto-generated provider pages almost always fail the "unique value" and "maintainable accuracy" tests.
- Phase 4 just established a **reviewed editorial workflow**; programmatic pages should not bypass it.

---

## 4. Conditions for revisiting

A limited programmatic layer could be considered only if all of the following are true:
1. A keyword export or GSC data shows demand for specific provider-named queries.
2. Each page contains at least one genuinely unique, human-reviewed element (worked example, verified changelog fields, specific migration pattern) not present on other pages.
3. A maintenance owner and a verification script keep official source URLs and provider facts accurate.
4. Canonicals, sitemap inclusion and internal links are checked for duplication against `/providers`, `/docs/providers` and the SEO landing pages.
5. No more than a handful of pages are launched in a pilot, measured, and only then expanded.

---

## 5. Decision statement

**No programmatic SEO pages were created in Phase 4.** Recommended path: grow topical authority with the reviewed editorial calendar first, then evaluate a small, data-backed pilot. Do not generate hundreds of thin provider pages.
