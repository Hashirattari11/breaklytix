# Breaklytix — SEO URL Inventory (Phase 1 evidence)

**Audit date:** 2026-12-04 · **Method:** live HTTP crawl of 73 URLs + `sitemap.xml` parse.
**Legend:** Indexable = HTTP 200 + `index, follow` + self-canonical + in sitemap. "Noindex" = intentionally excluded, never to be made indexable.

## A. All 34 sitemap URLs — public, audited and indexable

| # | URL | HTTP | Canonical | Meta robots | H1 | Visible words | Structured data | Indexing status |
|---:|---|---|---|---|---:|---|---|
| 1 | `/` | 200 | self (`https://breaklytix.site`) | index, follow | 1 | 1602 | SoftwareApplication, AggregateOffer, Organization, WebSite, FAQPage | **Indexable** |
| 2 | `/pricing` | 200 | self | index, follow | 1 | 336 | Organization, Product, Brand, Offer, FAQPage | **Indexable** |
| 3 | `/providers` | 200 | self | index, follow | 1 | 1038 | CollectionPage, WebSite, ItemList, BreadcrumbList, FAQPage | **Indexable** |
| 4 | `/docs` | 200 | self | index, follow | 1 | 597 | BreadcrumbList, ListItem | **Indexable** |
| 5 | `/api-change-monitoring` | 200 | self | index, follow | 1 | 493 | WebPage, WebSite, FAQPage, BreadcrumbList | **Indexable** |
| 6 | `/api-breaking-changes` | 200 | self | index, follow | 1 | 497 | WebPage, WebSite, FAQPage, BreadcrumbList | **Indexable** |
| 7 | `/api-deprecation-monitoring` | 200 | self | index, follow | 1 | 447 | WebPage, WebSite, FAQPage, BreadcrumbList | **Indexable** |
| 8 | `/code-impact-analysis` | 200 | self | index, follow | 1 | 448 | WebPage, WebSite, FAQPage, BreadcrumbList | **Indexable** |
| 9 | `/third-party-api-monitoring` | 200 | self | index, follow | 1 | 438 | WebPage, WebSite, FAQPage, BreadcrumbList | **Indexable** |
| 10 | `/about` | 200 | self | index, follow | 1 | 475 | Global graph (Org/WebSite) | **Indexable** |
| 11 | `/security` | 200 | self | index, follow | 1 | 693 | Global graph (Org/WebSite) | **Indexable** |
| 12 | `/contact` | 200 | self | index, follow | 1 | 183 | Global graph (Org/WebSite) | **Indexable** (thin by intent — see report) |
| 13 | `/docs/overview` | 200 | self | index, follow | 1 | 859 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 14 | `/docs/quickstart` | 200 | self | index, follow | 1 | 851 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 15 | `/docs/breaking-api-changes` | 200 | self | index, follow | 1 | 1279 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 16 | `/docs/sign-in` | 200 | self | index, follow | 1 | 968 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 17 | `/docs/repository-scanner` | 200 | self | index, follow | 1 | 876 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 18 | `/docs/providers` | 200 | self | index, follow | 1 | 958 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 19 | `/docs/runtime-intelligence` | 200 | self | index, follow | 1 | 869 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 20 | `/docs/code-breaks` | 200 | self | index, follow | 1 | 1222 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 21 | `/docs/impact-overview` | 200 | self | index, follow | 1 | 1135 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 22 | `/docs/alerts` | 200 | self | index, follow | 1 | 1196 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 23 | `/docs/agency-mode` | 200 | self | index, follow | 1 | 1043 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 24 | `/docs/cli` | 200 | self | index, follow | 1 | 976 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 25 | `/docs/settings` | 200 | self | index, follow | 1 | 936 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 26 | `/docs/billing` | 200 | self | index, follow | 1 | 880 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 27 | `/docs/troubleshooting` | 200 | self | index, follow | 1 | 1378 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 28 | `/docs/api-change-monitoring` | 200 | self | index, follow | 1 | 1228 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 29 | `/docs/github-api-change-impact` | 200 | self | index, follow | 1 | 1165 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 30 | `/docs/stripe-changelog-example` | 200 | self | index, follow | 1 | 1096 | WebPage, FAQPage, BreadcrumbList | **Indexable** |
| 31 | `/privacy` | 200 | self | index, follow | 1 | 854 | Global graph (Org/WebSite) | **Indexable** |
| 32 | `/terms` | 200 | self | index, follow | 1 | 923 | Global graph (Org/WebSite) | **Indexable** |
| 33 | `/acceptable-use` | 200 | self | index, follow | 1 | 476 | Global graph (Org/WebSite) | **Indexable** |
| 34 | `/cookies` | 200 | self | index, follow | 1 | 442 | Global graph (Org/WebSite) | **Indexable** |

**Shared evidence for all 34:** exactly one canonical tag; no `X-Robots-Tag`; `lang="en"`; viewport present; OG + Twitter tags present; 0 images missing ALT; 0 broken internal links; Brotli (`br`) encoding; `Cache-Control: public, s-maxage=3600, stale-while-revalidate=86400`; HSTS on HTTPS responses.

## B. Private routes — intentionally excluded (verified, do not change)

| URL(s) | HTTP | Meta robots | In sitemap | Private data in HTML | Decision |
|---|---|---|---|---|---|
| `/login` | 200 | `noindex, nofollow` | No | None | **Stay excluded** |
| `/auth/github` | 200 | `noindex, nofollow` | No | None (shell only) | **Stay excluded** |
| `/auth/callback` | 200 | `noindex, nofollow` | No | None | **Stay excluded** |
| `/dashboard` | 200 | `noindex, nofollow` | No | None | **Stay excluded** |
| `/dashboard/billing` | 200 | `noindex, nofollow` | No | None | **Stay excluded** |
| `/dashboard/onboarding` | 200 | `noindex, nofollow` | No | None | **Stay excluded** |
| `/dashboard/settings` | 200 | `noindex, nofollow` | No | None | **Stay excluded** |
| `/dashboard/repos`, `/alerts`, `/providers`, `/health`, `/impact`, `/cli`, `/agency`, `/changelog`, `/health/issues`, `/health/errors`, and other `/dashboard/*` routes | 200 | `noindex, nofollow` | No | None | **Stay excluded** |
| `/admin`, `/admin/users`, `/admin/health`, `/admin/funnel`, `/admin/subscriptions`, `/admin/api-monitoring`, `/admin/repositories`, `/admin/analytics`, `/admin/notifications`, `/admin/security`, `/admin/settings` (+ nested) | 200 | `noindex, nofollow` | No | None; server gate `users.is_admin` | **Stay excluded** |
| `/legal-acceptance` | 200 | `noindex, nofollow` | No | None | **Stay excluded** (post-signup consent) |
| `/checkout` | 200 | `noindex, nofollow` | No | None | **Stay excluded** (transactional) |
| `/authorize/{token}` | 200 | `noindex, nofollow` | No | None | **Stay excluded** (single-use invite) |
| `/scan/{id}` (valid share pages) | 200 | `index:false, follow:true` (source-level) | No | Scan result only, no account data | **Stay excluded** (user-generated) |
| `/scan/{unknown-id}` | 404 | `noindex, nofollow` | No | None | Correct 404 |

`robots.txt` intentionally allows crawling of all of the above so the noindex signal is visible to Googlebot. Do not re-block them.

## C. Auxiliary and redirect routes

| URL | HTTP | Result / evidence | Decision |
|---|---|---|---|
| `/robots.txt` | 200 | `User-Agent: *`, `Allow: /`, `Sitemap: https://breaklytix.site/sitemap.xml` | Keep |
| `/sitemap.xml` | 200 | 34 `<loc>` entries, all public 200 self-canonical URLs | Keep |
| `/llms.txt` | 200 | Plain text, ~5 KB, 667 words | Keep (low-priority formatting notice) |
| `https://www.breaklytix.site/` | 308 | → `https://breaklytix.site/` (single hop) | Correct |
| `http://breaklytix.site/` | 308 | → `https://breaklytix.site/` (single hop) | Correct |
| `http://www.breaklytix.site/` | 308 | → `https://www.breaklytix.site/` → apex | Correct |
| `/api-breaking-changes/` (any trailing slash) | 308 | → no-slash canonical | Correct |
| `/signup`, `/get-started`, `/newaccount` | 308 | → `/auth/github` (legacy, deliberate) | Keep |
| `/docs/changelog` | 308 | → `/docs/providers` (legacy, deliberate) | Keep |
| `/nonexistent-xyz-404` | 404 | Root not-found page, `noindex, nofollow` | Correct |

## D. Crawl-depth distribution (SEMrush Dec 4 baseline)

| Depth | Pages | Share |
|---:|---:|---:|
| 1 click | 16 | 36.4% |
| 2 clicks | 25 | 56.8% |
| 3 clicks | 3 | 6.8% |
| **Total** | **44** | **100%** |

**Shallow and healthy.** The 3 depth-3 pages are private dashboard routes found via public login links; no important public page is deeper than 2 clicks.
