# Breaklytix — Phase 4 Blog Architecture (Implementation Status)

**Status:** implemented on local production build; **not deployed** (authorization + editorial review required).

---

## 1. What was inspected

No `/blog` route existed. The site already had a documentation system (`/docs`, `/docs/[slug]`) and SEO landing pages (`SeoLandingPage`). Phase 4 added a **separate editorial blog** rather than duplicating docs or product pages.

---

## 2. Files added / changed

| File | Purpose |
|---|---|
| `frontend/lib/blog.ts` | New content registry: typed `BlogBlock`s, 3 reviewed articles, helpers `getArticle`, `categories`, `categoryArticles`, `relatedArticles`. Real dates, organization author, no fabricated credentials |
| `frontend/components/BlogShell.tsx` | Shared sticky header + breadcrumb slot + content container + `LegalFooter`; reuses existing design tokens and brand component |
| `frontend/app/blog/page.tsx` | `/blog` index: server-rendered, unique metadata, `Blog` + `ItemList` + `BreadcrumbList` JSON-LD, topic chips, article cards |
| `frontend/app/blog/[slug]/page.tsx` | Article template: `generateStaticParams`, `generateMetadata`, `Article` + `BreadcrumbList` JSON-LD, featured image with ALT, author/date, blocks, product CTA, related articles |
| `frontend/app/blog/category/[category]/page.tsx` | Category hub: `generateStaticParams`, `CollectionPage` + `ItemList` JSON-LD, article list |
| `frontend/lib/sitemap.ts` | Added `/blog`, 3 category pages, 3 articles using real `publishedAt`/`updatedAt` — no `new Date()` |
| `frontend/app/docs/page.tsx` | "From the engineering blog" section with 3 descriptive internal links (`next/link`) |

No new npm dependency, no markdown parser, no CMS, no client-side fetching for content.

---

## 3. Routes and SEO behaviour (verified locally)

| Route | HTTP | Title length | Description length | Canonical | Robots | Schema |
|---|---:|---:|---:|---|---|---|
| `/blog` | 200 | 62 | 142 | self HTTPS | index, follow | Blog, ItemList, BreadcrumbList, Organization |
| `/blog/category/monitoring` | 200 | 36 | 146 | self HTTPS | index, follow | CollectionPage, ItemList |
| `/blog/category/deprecations` | 200 | 37 | 147 | self HTTPS | index, follow | CollectionPage, ItemList |
| `/blog/category/code-impact` | 200 | 33 | 143 | self HTTPS | index, follow | CollectionPage, ItemList |
| `/blog/reading-api-changelogs` | 200 | 64 | 158 | self HTTPS | index, follow | Article, BreadcrumbList, Organization |
| `/blog/deprecation-vs-breaking-change` | 200 | 60 | 134 | self HTTPS | index, follow | Article, BreadcrumbList, Organization |
| `/blog/find-code-affected-by-api-change` | 200 | 59 | 132 | self HTTPS | index, follow | Article, BreadcrumbList, Organization |
| `/blog/does-not-exist` | 404 | — | — | none | noindex | none |

- Article JSON-LD includes `headline`, `description`, `url`, `datePublished`, `dateModified`, `inLanguage`, `articleSection`, `author` (Organization), `publisher`, `image`, `keywords`, `mainEntityOfPage`.
- OG metadata for articles uses `type: article` with published/modified times and the featured image with ALT.
- Sitemap now has **41 URLs** (34 prior + 7 blog), all HTTPS, unique, 200.

---

## 4. Requirements coverage

| Requirement | Implementation |
|---|---|
| Server-rendered / static article HTML | Static generation via `generateStaticParams`; content in HTML |
| Crawlable | `index, follow`, no robots block, included in sitemap |
| Unique title/description/canonical | Per-article metadata from the registry |
| Publication + updated dates | Real ISO dates in registry and JSON-LD; displayed in article header |
| Author information | `Breaklytix Engineering` (organization author) — no fabricated person or credentials |
| Featured image + ALT | Existing site OG image reused with accurate ALT; explicit width/height prevent CLS |
| Breadcrumb navigation | Visible breadcrumb + `BreadcrumbList` JSON-LD (Home › Blog › Category › Article) |
| Related articles | `relatedSlugs` → related list per article |
| Relevant internal links | Docs + product landing links inside articles; docs hub links back to all 3 articles |
| Responsive layout | `max-width` containers, flex-wrap nav, auto-fit grids, percentage-width image |
| Accessible typography | Semantic `h1/h2/h3`, `p`, `ul`, `aside`, `time`, `aria-label` on nav/breadcrumb |
| Fast loading | No new dependencies; static HTML; shared bundles unchanged (103 kB first-load JS) |

---

## 5. Deliberate limitations

- No tag route (`/blog/tag/[tag]`) — tags are metadata/JSON-LD keywords only; no proven demand for tag archives.
- No article comments, search, or author archive — avoid thin pages and extra complexity.
- No new category until at least two reviewed articles exist (prevents empty category pages).
- Featured image is the existing site OG image, not a fabricated product screenshot.
- Content is prepared locally; production publishing requires owner review and explicit deploy authorization.
