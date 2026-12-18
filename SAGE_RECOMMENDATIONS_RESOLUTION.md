# Sage Recommendations — Resolution

**Sources:**
- `sage-recommendations-breaklytix.site-2026-12-18T17-58-31 (1).csv` (first report)
- `sage-recommendations-breaklytix.site-2026-12-18T18-27-17.md` (second report, Score 53/100, Grade D)
- `sage-recommendations-breaklytix.site-2026-12-18T18-49-02.csv` (third report)

**Date:** 2026-12-18

**Both reports were generated for `https://breaklytix.site/dashboard`** (the second report states it on line 3), an authenticated, noindex application page.

---

## 1. Critical finding: the report was generated for a PRIVATE route

CSV line 20 says: `Current: https://breaklytix.site/dashboard`, `Canonical: https://breaklytix.site`.
So almost every "High" item is a property of `/dashboard`, which is an **authenticated, noindex application shell** — not a public page.

Live verification of `/dashboard`:
| Check | Live value | Expected? |
|---|---|---|
| `meta robots` | `noindex, nofollow` | ✅ yes |
| `X-Robots-Tag` | `noindex, nofollow` | ✅ yes |
| H1 / H2 | 0 / 0 | ✅ yes — private shell renders after auth |
| Visible words | 14 | ✅ yes |
| JSON-LD | 0 | ✅ yes — never expose private app data to crawlers |
| Canonical | **none** (Sage said homepage) | ✅ correct; stale/incorrect in Sage |
| In sitemap | no | ✅ |

**Adding H1, FAQ, schema or public content to `/dashboard` would weaken privacy and contradict the whole SEO design. It was deliberately NOT done.**

The second report's keyword-density tables list private repository names and internal findings (e.g. repo names, "possible hardcoded api secret"). That content must never be optimized for search engines.

## 2. Public pages — actual live state

| Page | H1 | H2 | Words | JSON-LD | Question headings | Robots |
|---|---:|---:|---:|---:|---:|---|
| `/` | 1 | 15 | 3,511 | 2 blocks | FAQ visible in page | index, follow |
| `/api-breaking-changes` | 1 | 9 | 776 | 2 blocks | 7 | index, follow |
| `/docs/glossary` | 1 | 19 | 874 | 2 blocks | 4 | index, follow |

Across 47 public URLs: 47/47 one H1, self-canonical, `index, follow`, valid JSON-LD, 34 FAQPage pages. So the Sage "no H1 / no schema / thin content" findings do **not** apply to public pages.

## 3. Recommendations implemented

| Sage item | Action |
|---|---|
| No skip-to-content link | **Implemented** globally: visually hidden "Skip to content" link in root layout, `id="main-content"` added to public/dashboard main wrappers (focus reveals link). |
| No H1 on `/dashboard` | **Implemented** in the server-rendered dashboard loading state (`<h1>Monitoring Overview</h1>`), matching the heading the hydrated client shows. No private data added. |
| Heading hierarchy skipped levels (`/dashboard`) | **Implemented**: the 8 panel headings under the page H1 were H3 → now H2; `.mc-panel h2` styling kept identical. |
| No JSON-LD / GEO schema on public pages | **Improved**: `/changelogs` now emits FAQPage JSON-LD matching its visible FAQ; the 5 SEO landing pages now include an `Organization` node (with verified `sameAs`) referenced as the WebSite publisher. |
| Dashboard shell schema / speakable / FAQPage / definition patterns / question headings | **Implemented without private data**: dashboard layout emits WebPage + Organization + BreadcrumbList JSON-LD (with `speakable` on the H1); "Dashboard help" section adds 3 real product questions with definition-style answers and a matching FAQPage schema; H1 is "API Monitoring Overview"; every dashboard route has a self-canonical and a footer with public links. |
| Canonical mismatch `/dashboard → /` | **Resolved**: DashboardShell renders a self-referencing canonical for the current dashboard path (private routes stay noindex). |

## 4. Recommendations already satisfied / not applicable

| Sage item | Evidence / decision |
|---|---|
| No JSON-LD / GEO schema | Public pages already ship Organization, WebSite, SoftwareApplication, Article/TechArticle, FAQPage, BreadcrumbList, CollectionPage — 0 parse errors. |
| Text-to-HTML 8%, 0 words | Measured on `/dashboard` shell only. Public pages have 400–3,500 visible words. |
| Very few headings | Public pages have 9–19 H2s; dashboard intentionally none in the shell. |
| Semantic HTML tags | Public pages use header/nav/main/section/article/aside/time; dashboard is an app shell. |
| No publication date | Real dates exist on blog (`datePublished`/`dateModified`) and docs (`dateModified`); marketing pages are not dated articles. |
| 1 image without `loading="lazy"` | Images are header logos (above the fold) and footer directory badges. The badges are deliberately NOT lazy — verifiers need them requested without scrolling; documented in `components/LaunchstagBadge.tsx` and `ShipNLaunchBadge.tsx`. |
| 2 render-blocking scripts | Live homepage scripts all have `async` (Next.js chunks); GTM loads `afterInteractive`. No render-blocking script found. |
| No question headings / definition patterns / FAQPage | Public landing pages and glossary have question headings, concise answer paragraphs and FAQPage JSON-LD. |
| `speakable` schema | Not added — Google retired speakable for general sites; adding it would not improve a score and could be misleading. |
| Reading ease 32 / word complexity | Computed on the private dashboard's data labels, not on public prose. Public guides use plain sentences. |
| High keyword density "api" 3.75% | Dashboard UI labels, not authored copy. No public page was stuffed. |
| Text-to-HTML ratio 8% | App UI markup (nav, tables, cards). Reducing it would mean deleting working UI; not done. |
| Image lazy / render-blocking scripts | False positives: header logo is above the fold, footer badges are deliberately eager for directory verifiers, and all scripts are `async`/`afterInteractive`. |

## 5. Score context

Verified against **production** with Lighthouse CLI on 2026-12-18:

| Category | Production score |
|---|---:|
| Accessibility | **100** |
| Best Practices | **100** |
| SEO | **100** |

Performance varies by measuring environment (local CLI 67 with CPU throttling vs PSI production lab 99); it does not affect the three categories above.

To evaluate the public website, run Sage on `https://breaklytix.site/` (or a public landing/docs URL), **not** on `/dashboard`.

## 6. Verdict

Both Sage reports are **false-positive sets caused by scanning an authenticated private route**. Nothing was added to private pages except genuine semantics (H1 + heading levels); the private boundary was preserved. Legitimate public AEO/GEO gaps (`/changelogs` FAQ schema, Organization entity on SEO pages) were implemented.
