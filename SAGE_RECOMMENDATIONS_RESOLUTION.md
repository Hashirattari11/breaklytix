# Sage Recommendations — Resolution

**Source:** `sage-recommendations-breaklytix.site-2026-12-18T17-58-31 (1).csv`
**Date:** 2026-12-18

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

## 4. Recommendations already satisfied / not applicable

| Sage item | Evidence / decision |
|---|---|
| No JSON-LD / GEO schema | Public pages already ship Organization, WebSite, SoftwareApplication, Article/TechArticle, FAQPage, BreadcrumbList, CollectionPage — 0 parse errors. |
| Text-to-HTML 1%, 0 words | Measured on `/dashboard` shell only. Public pages have 400–3,500 visible words. |
| Very few headings | Public pages have 9–19 H2s; dashboard intentionally none. |
| Semantic HTML tags | Public pages use header/nav/main/section/article/aside/time; dashboard is an app shell. |
| No publication date | Real dates exist on blog (`datePublished`/`dateModified`) and docs (`dateModified`); marketing pages are not dated articles. |
| 1 image without `loading="lazy"` | Images are header logos (above the fold) and footer directory badges. The badges are deliberately NOT lazy — verifiers need them requested without scrolling; documented earlier in `components/LaunchstagBadge.tsx` and `ShipNLaunchBadge.tsx`. |
| 2 render-blocking scripts | Live homepage scripts all have `async` (Next.js chunks); GTM loads `afterInteractive`. No render-blocking script found. |
| No question headings / definition patterns / FAQPage | Public landing pages and glossary have question headings, concise answer paragraphs and FAQPage JSON-LD. |
| `speakable` schema | Not added — Google retired speakable for general sites; adding it would not improve a score and could be misleading. |
| Canonical mismatch `/dashboard → /` | Not true live (canonical is absent on the private route). No change; private routes must not gain a public canonical. |

## 5. Score context

- Lighthouse CLI (local): **SEO 100**, Accessibility 88, Best Practices 92.
- PSI production lab: Performance 99, SEO 100.
- Remaining real accessibility items (color-contrast, ARIA children, tap targets, console errors) are tracked in `PAGE_SPEED_AUDIT.md` — separate from the Sage false positives.

## 6. Verdict

The Sage CSV is a **false-positive set caused by scanning an authenticated private route**. Nothing was added to private pages; one legitimate accessibility improvement (skip link) was implemented. No private data or authentication behaviour was changed.
