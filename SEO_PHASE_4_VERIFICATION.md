# Breaklytix — Phase 4 Verification Evidence

**Date:** 2026-12-04 · **Environment:** local production build (`next build` + `next start`). **Not deployed.**

---

## 1. Build, type and tests

| Command | Result |
|---|---|
| `npx tsc --noEmit` | Clean |
| `npm run build` | **BUILD_EXIT=0**; `/blog`, `/blog/[slug]`, `/blog/category/[category]` present as static/SSG routes |
| `npm run test:share` | 10 passed, 0 failed |
| `npm run seo:validate` | 41 sitemap URLs checked, 47 internal links, **FAILURES: 0, WARNINGS: 0** |
| Backend pytest | Not re-run — no backend code changed in Phase 4 (Phase 2: 466 passed) |

Build initially failed once on `no-html-link-for-pages` for `<a href="/blog/...">` links added to `/docs`; fixed by switching to `next/link`. Rebuild passed.

---

## 2. Blog route crawl (rendered HTML)

| Route | HTTP | Title length | Desc length | Canonical | Robots | H1 | Schema types |
|---|---:|---:|---:|---|---|---:|---|
| `/blog` | 200 | 62 | 142 | self HTTPS | index, follow | 1 | Blog, ItemList, BreadcrumbList, Organization |
| `/blog/category/monitoring` | 200 | 36 | 146 | self HTTPS | index, follow | 1 | CollectionPage, ItemList |
| `/blog/category/deprecations` | 200 | 37 | 147 | self HTTPS | index, follow | 1 | CollectionPage, ItemList |
| `/blog/category/code-impact` | 200 | 33 | 143 | self HTTPS | index, follow | 1 | CollectionPage, ItemList |
| `/blog/reading-api-changelogs` | 200 | 64 | 158 | self HTTPS | index, follow | 1 | Article, BreadcrumbList, Organization |
| `/blog/deprecation-vs-breaking-change` | 200 | 60 | 134 | self HTTPS | index, follow | 1 | Article, BreadcrumbList, Organization |
| `/blog/find-code-affected-by-api-change` | 200 | 59 | 132 | self HTTPS | index, follow | 1 | Article, BreadcrumbList, Organization |
| `/blog/does-not-exist` | 404 | — | — | none | noindex | 0 | none |

Article visible word counts: 623 / 560 / 539. No fabricated word-count target was applied.

---

## 3. Site-wide checks after adding blog (41 URLs)

| Check | Result |
|---|---|
| HTTP 200 | 41/41 |
| Unique titles | 41/41 (0 duplicates) |
| Unique descriptions | 41/41 (0 duplicates) |
| Title length 30–70 | 41/41 |
| Description length 80–165 | 41/41 |
| Exactly one H1 | 41/41 |
| HTTPS self-canonical | 41/41 |
| JSON-LD parse errors | 0 |
| Broken internal links | 0 (47 internal link targets checked by validator) |
| Sitemap | 41 URLs, unique, all HTTPS, real dates |

---

## 4. Internal linking verification

- `/docs` → 3 blog articles with descriptive anchors (using `next/link`).
- Each article → 2 related articles + 2 documentation links + 1 contextual product CTA.
- `/blog` → 3 category hubs + all articles.
- Category hubs → their articles + "All articles".
- No forced product link in unrelated educational text; one CTA per article.

---

## 5. Content accuracy review (performed before registry entry)

Each seed article was checked against:
- `lib/providers/registry.ts` (44 providers)
- `/docs/providers`, `/docs/alerts`, `/docs/breaking-api-changes`, `/docs/code-breaks`, `/docs/repository-scanner`, `/docs/impact-overview`
- Backend `app/routers/fixes.py`, `app/engine/fixer/pr.py`, `AUTO_CREATE_PR`

No fabricated customers, screenshots, statistics, credentials or dates appear. Author is an organization, not an invented person.

---

## 6. Honest gaps

- **No deployment**: live site still serves the pre-Phase-4 build.
- **No owner editorial sign-off**: articles are reviewed against code/docs but require owner approval before production.
- **No GSC/analytics data**: no performance claims, no baseline invented.
- **No visual mobile/accessibility emulation**: semantic structure and viewport verified, visual QA pending.
- **No keyword export**: no volume/difficulty figures asserted.
- **Programmatic SEO**: no pages generated; feasibility documented separately.
