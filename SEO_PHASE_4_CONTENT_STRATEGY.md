# Breaklytix — Phase 4 Content Strategy

**Date:** 2026-12-04 · **Audience:** developers, engineering teams, API consumers, technical decision-makers.
**Status:** strategy + reviewed seed content; nothing published to production.

---

## 1. Market research: genuine developer problems

Based on existing Breaklytix documentation, SEMrush page data, and public SERP observation (no invented volume data):

| Problem developers actually describe | Evidence | Genuine question they search |
|---|---|---|
| A provider changes a field/endpoint and production fails before anyone reads the changelog | `/docs/breaking-api-changes`, `/api-breaking-changes` | "How do I detect breaking API changes before production?" |
| Changelogs are noisy; most entries do not affect your code | `/docs/providers`, FAQ on SEO pages | "How do I know if a changelog entry affects my code?" |
| Deprecations are announced early but nobody owns the migration | `/api-deprecation-monitoring`, `/docs/code-breaks` | "API deprecation vs breaking change — when do I act?" |
| Dependency manifests do not list REST endpoints, model IDs or env vars | `/docs/repository-scanner`, `/docs/api-change-monitoring` | "How do I find the code affected by an API change?" |
| Multiple providers change on different schedules across many repos | `/docs/agency-mode`, `/docs/alerts` | "How do I manage API changes across multiple projects?" |
| Spec-diff tools exist but do not map changes to application call sites | Public SERP observation: oasdiff/Breakra (spec diff), Harbyn/Upseam/FixApi/APISynQ (code impact) | "How do I monitor external API dependencies?" |
| Teams want confidence, not guesswork | `/docs/impact-overview` (verification status), FAQ "Does Breaklytix guess?" | "How do I reduce unexpected code compatibility issues?" |

**No search volume, keyword difficulty or ranking opportunity is asserted** — no keyword export was supplied in Phase 1–4 inputs.

---

## 2. Strategic positioning

The realistic differentiation visible in the SERP set:
- Many tools compare **two API specs** (CI-time diff).
- Several tools read **changelogs** and alert.
- Fewer combine: official changelog monitoring for **44 providers** + a **repository scan** that finds usage + **file/line** alerting + a **no-account instant scan** + **reviewable** fix proposals.

Content should teach the **workflow** (read notice → inventory usage → match → triage → verify) and show where Breaklytix automates the matching step. Educational articles must remain useful without the product.

---

## 3. Audience and intent mapping

| Audience | Dominant intent | Content format | Product path |
|---|---|---|---|
| Individual developers debugging an integration | Informational / how-to | Step-by-step guides, checklists | Instant scan on homepage |
| Engineering teams owning services | Commercial investigation | Monitoring workflow explainers | API monitoring landing pages |
| Tech leads / architects | Evaluation | Change-management and multi-repo workflow | `/docs/impact-overview`, `/pricing` |
| Agencies managing client repos | Evaluation | Access/invite and multi-project workflow | `/docs/agency-mode`, `/contact` |

---

## 4. Content principles

1. **Solve first, mention product second.** One contextual CTA per article, never mid-paragraph interruptions.
2. **No cannibalization.** Landing pages = commercial intent; docs = feature/reference intent; blog = educational "how/why" intent.
3. **Accuracy over volume.** Every capability claim is checked against the codebase/docs before writing (Phase 3 Task 12 and Phase 4 Task 6).
4. **Evidence over invention.** No fabricated statistics, customer stories, testimonials, authors with invented credentials, or unverified dates.
5. **Maintainability.** Topics must stay accurate as the product changes; anything that needs frequent unverifiable updates is deferred.

---

## 5. Current state and what Phase 4 actually delivered

- No blog existed. Implemented `/blog`, `/blog/[slug]`, `/blog/category/[category]` with server-rendered/crawable HTML, Article/CollectionPage JSON-LD, breadcrumbs, canonicals, related articles, descriptive internal links, and sitemap entries using real editorial dates.
- **Three reviewed seed articles** were added (not mass-generated): changelog reading, deprecation-vs-breaking-change, finding affected code. Each is grounded in existing verified documentation and contains no invented claims.
- **Nothing deployed.** Production requires explicit authorization and owner review of content.

---

## 6. Success criteria for the content program

- Articles are discovered, indexed and cited for genuinely informational queries.
- Readers move from an educational article → relevant landing page / docs → instant scan or GitHub sign-in without forced sales copy.
- Measurement uses real GSC/analytics data only (see `SEO_PHASE_4_MEASUREMENT_PLAN.md`); no baseline is invented.
