# Breaklytix — SEO Baseline Metrics (Phase 1)

**Captured:** 2026-12-04 · **Sources:** SEMrush `pages`/`issues` CSVs + `Semrush-Site_Audit__Statistics` PDF + live crawl of 73 URLs.
These numbers are the reference point for measuring Phase 2 changes. No field/ranking data is claimed.

---

## 1. SEMrush Dec 4 baseline (supplied reports)

### Crawl and status
| Metric | Value |
|---|---:|
| Crawled URLs | 44 |
| HTTP 2xx | 43 (97.7%) |
| HTTP 3xx | 1 (2.3%) — `www` → apex |
| HTTP 4xx / 5xx | 0 / 0 |
| Pages with no code | 0 |

### Canonicalization (PDF statistics)
| Metric | Value |
|---|---:|
| Self-canonical | 35 (79.5%) |
| Canonical to other page | 0 (0%) |
| Without `rel=canonical` | 9 (20.5%) — private routes (by design) |
| AMP links | 0 pages (100% without AMP) |

### Crawl depth (PDF statistics)
| Depth | Pages | Share |
|---:|---:|---:|
| 1 click | 16 | 36.4% |
| 2 clicks | 25 | 56.8% |
| 3 clicks | 3 | 6.8% |
| Total | 44 | 100% |

### Failed checks (issues CSV)
| Check | Failed / Total |
|---|---:|
| Blocked from crawling (NOTICE) | 6 / 40 |
| Structured data markup errors (ERROR) | 1 / 119 |
| Low text-to-HTML ratio (WARNING) | 29 / 34 |
| Low word count (WARNING) | 1 / 34 |
| Nofollow attributes in external links (NOTICE) | 72 / 113 |
| Orphaned sitemap pages (NOTICE) | 1 / 34 |
| 5xx, 4xx, broken internal links, broken images, duplicate titles/descriptions, missing H1, invalid robots/sitemap, redirect chains, mixed content, hreflang issues | 0 failures each |

### Per-page load time (SEMrush pages CSV)
| Metric | Value |
|---|---:|
| Fastest reported page | 0.010 s (`/docs/quickstart`) |
| Slowest reported public page | 0.179 s (`/api-change-monitoring`) |
| Homepage | 0.035 s |
| Dashboard (private) | 0.819 s |
| Reported JS/CSS per page | 10–13 files, 165–196 KB |
| Schema.org JSON-LD | 1 on 33/34 pages (0 on `/dashboard`) |
| Open Graph / Twitter Cards | 1 on all 34 HTML pages |

---

## 2. Live crawl baseline (Dec 4, same date)

### Coverage
| Metric | Value |
|---|---:|
| URLs fetched | 73 |
| Sitemap URLs | 34 (all HTTP 200) |
| Private/auxiliary routes | 38 |
| Legacy/redirect/404 probes | included in 73 |
| Unique internal link targets re-fetched | 42 |
| Broken internal links | 0 |
| Internal redirect chains | 0 |
| Pages with `X-Robots-Tag` | 0 |
| JSON-LD parse errors | 0 |

### Indexability snapshot
| Segment | Count | HTTP | Robots | Canonical | Sitemap |
|---|---:|---|---|---|---|
| Public indexable | 34 | 200 | `index, follow` | self | yes |
| Private excluded | 30+ | 200 | `noindex, nofollow` | none (by design) | no |
| `/scan/{id}` share pages | dynamic | 200 | `index:false, follow:true` (source) | none | no |
| Unknown/404 | probed | 404 | `noindex, nofollow` | none | no |
| Auxiliary text files | 3 | 200 | n/a | n/a | no |

### Warm fetch time (live, seconds)
| Page | Time |
|---|---:|
| `/` | 0.088 |
| `/pricing` | 0.315 |
| `/providers` | 0.386 |
| `/docs` | 0.356 |
| 5 SEO landing pages | 0.312–0.416 |
| Private routes (typical) | 0.15–0.99 |
| Cold 404 probe (outlier) | 6.029 |

### Decoded HTML size and text-to-HTML ratio (representative)
| Page | KB | Ratio | Visible words |
|---|---:|---:|---:|
| `/` | 99 | 0.104 | 1602 |
| `/providers` | 139 | 0.052 | 1038 |
| `/docs` | 44 | 0.087 | 597 |
| `/api-change-monitoring` | 39 | 0.082 | 493 |
| `/api-breaking-changes` | 39 | 0.080 | 497 |
| `/pricing` | 30 | 0.072 | 336 |
| `/contact` | ~13 | ~0.06 | 183 (lowest) |

**Cause of low ratio:** Next.js App Router inlines React Server Component flight payloads and JSON-LD into the HTML; these count as markup but are not visible text. Content depth is genuine (438–1602 words on public pages). Do not optimise by removing them.

---

## 3. On-page metadata baseline (all 34 public pages)

| Metric | Value |
|---|---:|
| Title length range | 46–55 characters |
| Description length range | 111–154 characters |
| Duplicate titles/descriptions among indexable pages | 0 |
| H1 count | exactly 1 on every page |
| H2 count range | 5–16 |
| OG + Twitter tags | 34/34 pages |
| `lang="en"` | 34/34 |
| Viewport meta | 34/34 |
| Images missing ALT | 0 |
| Empty (icon-only) anchors | 2 per page |

---

## 4. Structured data inventory (live)

| Type | Pages | Notes |
|---|---:|---|
| `Organization` + `WebSite` | global graph | `logo.png` returns 200 |
| `SoftwareApplication` + `AggregateOffer` | `/` | lowPrice 500, highPrice 10000, USD, offerCount 3 |
| `Product` + `Offer` ×3 + `Brand` | `/pricing` | Starter/Growth/Enterprise, `InStock` |
| `FAQPage` + `Question`/`Answer` | 26 pages (home, pricing, providers, 5 SEO pages, docs) | Visible FAQ content present; valid JSON |
| `BreadcrumbList` / `ListItem` | docs + SEO pages + providers | Valid |
| `CollectionPage` + `ItemList` | `/providers` | Provider directory |
| `Article` | 0 | No editorial content — correctly absent |
| `Review` / `AggregateRating` | 0 | No fabricated ratings |

---

## 5. Security, delivery and redirect baseline

| Check | Result |
|---|---:|
| HSTS | `max-age=63072000` on HTTPS responses |
| Compression | Brotli (`br`) on HTML/JS/CSS |
| Public page cache | `public, max-age=0, s-maxage=3600, stale-while-revalidate=86400` |
| Private page cache | `private, no-cache, no-store, max-age=0, must-revalidate` |
| `http://` → `https://` | 308, single hop |
| `www` → apex | 308, single hop |
| Trailing slash → canonical | 308, single hop |
| Legacy `/signup`, `/get-started`, `/newaccount` | 308 → `/auth/github` |
| Legacy `/docs/changelog` | 308 → `/docs/providers` |
| `robots.txt` | `Allow: /` + sitemap URL |
| `sitemap.xml` | 34 URLs, 200, valid XML |

---

## 6. Keyword/content baseline

| Metric | Value |
|---|---:|
| Indexable landing pages | 5 (one per head term) |
| Documentation guides | 18 + hub |
| SEO-landing template overlap (Jaccard) | 0.383–0.439 |
| Unique H2s per SEO landing page | 3 content H2s + FAQ + related + footer groups |
| Blog/article pages | 0 |
| Dedicated GitHub-repo-scanner landing page | 0 (opportunity) |

---

## 7. Measurement gaps (must close in Phase 2/3)

- **Core Web Vitals (LCP, INP, CLS):** no field data available from this environment. Do not infer from load time.
- **Google indexing/ranking:** no GSC/API data available. Statements in this audit are about indexability signals only.
- **SEMrush 1 structured-data error:** not reproducible in live crawl; needs validator re-check.
- **GSC "Blocked by robots.txt":** stale; needs Validate Fix after live robots change.

---

## 8. Reproducing the baseline

- Supplied reports: `C:\Users\Zs\Downloads\breaklytix.site_pages_20261204.csv`, `breaklytix.site_issues_20261204.csv`, `Semrush-Site_Audit__Statistics-breaklytix_site-4th_Dec_2026.pdf`.
- Live crawl method: Node 18+ `fetch` over the 34 sitemap URLs plus private/auxiliary routes, capturing status chain, headers, canonical, meta robots, H1/H2, word count, JSON-LD parse, OG/Twitter, images/ALT, and all internal links; then re-fetching 42 unique internal targets for status verification.
- Raw crawl artifacts were written to the session temp folder (`seo_audit_raw.json`, `seo_digest.json`, `seo_query.json`, `seo_query2.json`) and are not committed to the repository.
