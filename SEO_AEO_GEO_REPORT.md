# Breaklytix — AEO & GEO Report

**Date:** 2026-12-18 · **Scope:** Answer Engine Optimization (AEO) and Generative Engine Optimization (GEO) readiness, measured on the live site.
**Evidence:** live crawl of all 46 sitemap URLs + rendered JSON-LD + `llms.txt`. No ranking or AI-citation claims are made.

---

## 1. AEO (Answer Engine Optimization)

### 1.1 Live structured-data inventory

| Schema type | Pages | Where |
|---|---:|---|
| `Organization` | 47 | Global graph / every article publisher |
| `FAQPage` + `Question` / `Answer` | **26 pages** (103 Q&As) | Homepage, pricing, providers, 5 SEO landing pages, docs guides, changelog hub, 4 provider pages (new) |
| `TechArticle` | 18 | Documentation guides (`dateModified` from real `DOC_SEO`) |
| `Article` | 3 | Blog articles (datePublished/dateModified, author, publisher, image) |
| `Blog` + `ItemList` | 1 / 6 | Blog hub + article/provider lists |
| `BreadcrumbList` | 41 | Docs, SEO, blog, changelog pages |
| `WebPage` | 30 | Landing/changelog pages |
| `SoftwareApplication` + `AggregateOffer` | 1 | Homepage (real published prices) |
| `Product` + `Offer` | 1 / 3 | Pricing page |
| `CollectionPage` | 5 | Providers, blog categories, changelog hub, provider category |
| `ContactPage` + `ContactPoint` | 1 | Contact |
| `AboutPage` | 1 | About |
| `ImageObject` | 25 | Article images |

**Result: 0 of 46 indexable pages have no structured data.** Every JSON-LD block parses; no fabricated ratings/reviews.

### 1.2 Answer-readiness checklist

| Check | Evidence | Status |
|---|---|---|
| Direct-answer Q&A on informational pages | 103 visible Q&As paired with FAQPage schema; answers are 1–3 factual sentences | ✅ |
| Question-style keywords mapped to pages | ~210 keyword catalog, incl. "how to read an API changelog", "deprecation vs breaking change", "find code affected by API change" | ✅ |
| FAQ answers visible in HTML (not schema-only) | Hub + provider FAQ cards, `SeoLandingPage` FAQ sections, docs FAQ blocks | ✅ |
| Strong entity definition | Organization name/url/logo consistent across graph; WebSite publisher reference | ✅ |
| Concise first paragraph answering the H1 | Every public page has a descriptive intro | ✅ |
| Breadcrumb hierarchy | 41 pages with BreadcrumbList, matching visible navigation | ✅ |
| `llms.txt` | Live 5,583 chars, title + 4 sections, honest capability description | ✅ (see §2.3) |
| Canonical + indexability | 46/46 self-canonical HTTPS, `index, follow` | ✅ |

### 1.3 AEO gaps (honest)

1. FAQ rich results are limited by Google to authoritative health/gov sites — the schema is valid but may not render. This is not a reason to remove it; answer engines still parse it.
2. The exact GSC "duplicate without canonical" URL is unknown without Search Console access — see `SEO_GSC_INDEXING_RESOLUTION.md`.
3. Google/Bing/AI crawlers cannot be verified from this environment; no citation/impressions data available.

---

## 2. GEO (Generative Engine Optimization)

### 2.1 Fact density and verifiability

| Principle | Implementation | Evidence |
|---|---|---|
| Facts over claims | Capability statements tied to the product's documented behaviour: 44 providers, daily changelog fetch, file/line mapping, alerts, reviewable PRs | `/docs/*`, `SEO_PHASE_4_CONTENT_GUIDELINES.md` §2 |
| Source attribution | Every changelog entry links its official source; blog answers reference official docs and internal guides | Live provider pages show `Original source ↗` |
| No fabricated data | No ratings, testimonials, customer counts, invented deprecation dates; empty changelog state says "No verified entries stored yet" | `tests/test_changelog_public.py` |
| Honest limits | "A static scan cannot see runtime-only behaviour"; "does not detect every API/SDK mismatch" | Changelog pages, dependency API note |
| Machine-readable dates | Articles: `datePublished`/`dateModified`; sitemap `lastModified` from real content dates; docs `dateModified` from `DOC_SEO` | Live JSON-LD + sitemap |
| Clear authorship | Organization author/publisher (`Breaklytix Engineering`), no invented human credentials | Blog Article JSON-LD |
| Stable entity URL | `metadataBase` + self-canonicals + Organization `@id` | 46/46 |

### 2.2 `llms.txt` assessment

- Live: `/llms.txt` → 200, text/plain, 5,583 chars, title + 4 sections.
- Content describes the real product (44-provider changelog monitoring, repo scanning, file/line alerts, reviewable fixes) and links canonical pages.
- **Caveat:** `llms.txt` is a convention, not a standard; it does not guarantee AI-search visibility or ranking. Keep it accurate and maintained.

### 2.3 Crawlability for generative engines

| Check | Result |
|---|---|
| Static/crawlable HTML for all public content | 46/46 pages 200, server-rendered/static, no client-only content |
| Internal linking depth | 52 unique internal link targets; max 2 clicks to main pages |
| No AI-bot blocking | robots.txt `Allow: /` for all user agents |
| Structured data parse errors | 0 |
| Duplicate/conflicting metadata | 0 duplicate titles/descriptions |

### 2.4 GEO gaps and next steps

1. **Add `Article` schema with a named, real author** when an actual named engineer approves being credited — not fabricated.
2. **Add explicit `citation`/`sameAs` links** to official provider changelog URLs from provider hub pages (already present as visible links; add as `sameAs` in Organization/WebPage only where factual).
3. **Keep `llms.txt` updated** whenever capabilities or page URLs change; add changelog hub + provider pages if not yet listed.
4. **Collect real evidence of AI referrals** (analytics referrer data) before claiming GEO impact.
5. **Consider `speakable` only if genuine** — not required for current pages.

---

## 3. Combined scorecard

| Dimension | Score | Notes |
|---|---:|---|
| Structured data coverage | 46/46 pages | 0 parse errors |
| FAQ/answer coverage | 26 pages / 103 Q&As | Visible + schema |
| Factual sourcing | Strong | Official source links, honest empty states |
| Entity consistency | Strong | Organization @id, canonical, metadataBase |
| Crawler access | Open | `Allow: /`, no disallow |
| Field evidence | Missing | No GSC/analytics access — no ranking or citation claims |

**Verdict:** the site is well prepared for answer engines and generative discovery: factual, structured, source-linked and crawlable. Remaining work is measurement and small schema enrichments, not a redesign.
