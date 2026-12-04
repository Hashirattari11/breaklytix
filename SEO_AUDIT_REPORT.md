# Breaklytix — Complete SEO Investigation & Audit Report (Phase 1)

**Site:** https://breaklytix.site
**Audit date:** 2026-12-04
**Phase:** Investigation, diagnosis and planning only. **No application code was modified.**
**Auditor method:** Senior Technical SEO Engineer review of supplied SEMrush reports + full live HTTP crawl of 73 URLs + source-code inspection of routing, metadata, robots, sitemap, structured data and internal links.

---

## 1. Scope and constraints

- Reviewed all three supplied SEMrush artifacts:
  - `breaklytix.site_pages_20261204.csv` (44 crawled pages, per-page load times, ILR, schema, canonical, links)
  - `breaklytix.site_issues_20261204.csv` (complete issue checklist, 101 checks)
  - `Semrush-Site_Audit__Statistics-breaklytix_site-4th_Dec_2026.pdf` (statistics; text extracted with `pypdf` because the PDF is not image-readable in this environment)
- Live re-crawl performed on 2026-12-04: 73 URLs (34 sitemap URLs, 38 private/auxiliary routes, legacy redirects, 404 probe).
- No page deleted, no `noindex`/canonical added, no application code changed. Nothing in this report claims Google ranking or actual Google indexing — all statements are about **indexability signals and crawl evidence** only.

---

## 2. Executive summary

The site is in **good technical health**. The December 4 SEMrush audit has a clean HTTP profile (43 × 2xx, 1 × 3xx, 0 × 4xx, 0 × 5xx), and the live re-crawl confirms it. Most of the flagged warnings are either **intentional design decisions** or **false positives caused by Next.js App Router output**.

**Confirmed healthy:**
- All 34 sitemap URLs return HTTP 200 with `index, follow` and an exact self-canonical.
- All 6 requested private routes (and every other private route) carry `<meta name="robots" content="noindex, nofollow">`, are absent from the sitemap, and expose no user data in server HTML.
- `robots.txt` is `User-Agent: * / Allow: /` + sitemap reference — nothing public is blocked.
- `www → apex`, `http → https`, and trailing-slash → canonical are clean single 308 hops; HSTS is present.
- No broken internal links, no internal redirect chains, no missing image ALT attributes, no duplicate H1, no fabricated ratings/reviews in schema.

**Real items worth planned action (none are P0 emergencies):**
1. `/providers` has 72 outbound links with `rel="noopener noreferrer nofollow"` — deliberate, but worth a policy decision (P2).
2. The five SEO landing pages share a template; word-level overlap is ~0.38–0.44 (topics and H2s are unique) — deepen unique body copy rather than add new pages (P2).
3. `/contact` is thin (183 words) — acceptable for a contact page, optional expansion (P2).
4. Homepage appears "orphaned" in SEMrush because the sitemap URL has no trailing slash while internal links use `/` — normalization nuance, not a real orphan (P1 optional cleanup).
5. SEMrush reported 1 structured-data error — **not reproducible** in the live crawl (all 119 JSON-LD blocks parse). Treat as stale until Schema.org validator disagrees (P1 verification only).
6. No `X-Robots-Tag` header on private routes — meta noindex is sufficient because robots.txt allows crawling, but a header would add defense-in-depth (P1 optional).

---

## 3. SEMrush baseline review — finding-by-finding verdict

| SEMrush finding | Count | Live evidence | Verdict | Action |
|---|---|---|---|---|
| 5xx / 4xx errors | 0 / 0 | 0 on 73 live URLs; one 404 probe returns correct 404 + noindex | Clean | None |
| Title missing/empty | 0 | All 34 public pages have 46–55 char titles | Clean | None |
| Duplicate title / meta description | 0 | All 34 unique (the one apparent duplicate is the legacy `/docs/changelog → /docs/providers` 308, which is not two indexable pages) | False positive explained | Document |
| Duplicate content | 0 | No duplicate indexable pages; template overlap on 5 SEO pages is moderate, not duplication | Clean / monitor | P2 depth |
| Broken internal links | 0 | 42 unique internal targets re-fetched: 0 × 4xx, 0 × 5xx, 0 chains | Clean | None |
| Pages not crawled / DNS issues | 0 | 73/73 reachable | Clean | None |
| Invalid robots.txt / sitemap.xml format | 0 | Both 200, parse cleanly, sitemap references in robots.txt | Clean | None |
| Incorrect pages in sitemap | 0 | 34/34 are public, 200, self-canonical, indexable; 0 private URLs | Clean | None |
| www resolve issues | 0 | `https://www.* → 308 → https://breaklytix.site/` | Clean | None |
| Non-secure / mixed content / cert issues | 0 | All HTTPS, HSTS `max-age=63072000`, no mixed content detected | Clean | None |
| Broken canonical URLs / multiple canonicals | 0 | Exactly one `<link rel=canonical>` per public page, self-referencing | Clean | None |
| Meta refresh / redirect chains and loops | 0 | Only single 308 hops: http→https, www→apex, trailing-slash→canonical, legacy docs URLs | Clean | None |
| Missing H1 / multiple H1 | 0 | Exactly 1 H1 on all 34 public pages | Clean | None |
| Title too short / too long | 0 | 46–55 chars | Clean | None |
| Missing meta description | 0 | 111–154 chars on all 34 | Clean | None |
| Viewport not configured | 0 | `<meta name="viewport">` on every HTML page | Clean | None |
| **Blocked from crawling (6)** | 6 | Robots.txt now `Allow: /`; the 6 private routes are crawlable and carry noindex | **Stale / intentional** | Validate Fix in GSC (user-side) |
| **Structured data markup errors (1)** | 1 | All JSON-LD blocks across 34 pages parse as valid JSON; expected types present; no `Review`/`AggregateRating`; logo.png 200 | **Not reproducible** | P1: re-validate with Schema.org validator |
| **Low text-to-HTML ratio (29)** | 29 | Ratios 0.052–0.104; caused by Next.js RSC flight payloads (`self.__next_f.push`), inline JSON-LD, nav/footer — real body text is 438–1602 words | **Benign by design** | None; do not strip content |
| **Low word count (1)** | 1 | `/contact` = 183 words; it is a contact/conversion page | **Acceptable** | Optional P2 expansion |
| **Nofollow in external links (72)** | 72 | All 72 are on `/providers`, explicitly `rel="noopener noreferrer nofollow"` on official-changelog links | **Intentional** | P2 policy decision |
| **Orphaned sitemap pages (1)** | 1 | Homepage: sitemap `https://breaklytix.site` (no slash) vs internal `href="/"` → normalized to `/` | **False positive** | Optional P1: add slash in sitemap |
| No HSTS / old protocol | 0 notices | HSTS present, TLS 1.3 | Clean | None |
| AMP issues | 0 | No AMP pages (100% pages without AMP link) | Clean — no AMP needed | None |
| Hreflang issues | 0 | Single-language site; `lang="en"` present, no hreflang required | Clean | None |
| `Llms.txt` not found / formatting | notices | `/llms.txt` returns 200, plain text, 5 KB | Low priority | Optional P3 polish |
| Too many JS/CSS files / uncached / unminified | warnings | Next.js production bundles: 10–13 files, ~165–196 KB/page (SEMrush), Brotli + edge cache live | Acceptable framework output | P3 bundle review |

---

## 4. Site architecture and indexability policy

### 4.1 Public — should be indexed (34 URLs, all 200 + `index, follow` + self-canonical)

Homepage, Pricing, Providers, About, Contact, Security, Privacy, Terms, Acceptable Use, Cookies, Documentation hub (`/docs`) + 18 guide pages, and 5 SEO landing pages (`/api-change-monitoring`, `/api-breaking-changes`, `/api-deprecation-monitoring`, `/code-impact-analysis`, `/third-party-api-monitoring`).

Full table with evidence: `SEO_URL_INVENTORY.md`.

### 4.2 Private — must remain excluded (no changes made)

| Route | Evidence |
|---|---|
| `/auth/github`, `/auth/callback` | `noindex, nofollow`; absent from sitemap; server HTML = shell only, no tokens/user data |
| `/login` | `noindex, nofollow`; self-canonical but intentionally not in sitemap |
| `/dashboard` and all `/dashboard/*` (14+ routes) | `noindex, nofollow`; absent from sitemap; all data fetched client-side behind bearer auth (backend returns 401 without token) |
| `/admin` and all `/admin/*` (12 routes) | `noindex, nofollow`; server-gated by `users.is_admin` |
| `/legal-acceptance`, `/checkout`, `/authorize/*` | `noindex, nofollow`; transactional/session-only |
| `/scan/{id}` | `robots: { index: false, follow: true }` (code-level); unknown ids 404 + noindex; user-generated share pages intentionally not in sitemap |

**robots.txt deliberately allows these routes** so Googlebot can fetch and honour the `noindex` directive. Blocking them in robots.txt would hide the noindex and create "Blocked by robots.txt" reports — this was already fixed earlier and must not be reverted.

### 4.3 Auxiliary

`/robots.txt` (200), `/sitemap.xml` (200, 34 URLs), `/llms.txt` (200). Legacy redirects: `/signup`, `/get-started`, `/newaccount` → 308 `/auth/github`; `/docs/changelog` → 308 `/docs/providers`. All single-hop.

---

## 5. Technical SEO findings (with evidence)

| ID | Finding | Exact URL / evidence | Severity | Verdict |
|---|---|---|---|---|
| T1 | HTTP→HTTPS consistent | `http://breaklytix.site/` → 308 `https://breaklytix.site/` | None | Correct |
| T2 | WWW canonicalization | `https://www.breaklytix.site/` → 308 `https://breaklytix.site/`; both serve identical HTML with canonical to apex | None | Correct |
| T3 | Trailing-slash canonicalization | `/api-breaking-changes/` → 308 `/api-breaking-changes`; all canonicals self-referencing | None | Correct |
| T4 | No redirect chains/loops | 42 internal link targets + all auxiliary routes checked; max chain length 1 | None | Correct |
| T5 | Private route data exposure | Logged-out server HTML of `/dashboard`, `/admin`, `/auth/github`, `/login`: no emails, tokens, `is_admin`, or pre-filled account fields; backend `/auth/me`, `/admin/*` → 401 | None | Correct |
| T6 | No `X-Robots-Tag` | Header absent on all 73 URLs; noindex is meta-only | Low | Optional hardening |
| T7 | Favicon | `/favicon.ico` → 404, but Next.js ships `/icon.png` and emits `<link rel="icon">` | Low | No user impact; optional alias |
| T8 | Hreflang | Not applicable (English-only); `lang="en"` present on all HTML pages | None | Correct |
| T9 | Structured data parse | 119 JSON-LD blocks in SEMrush baseline; live crawl: 0 parse errors across 34 pages | Low | Re-validate the 1 stale flag |
| T10 | 404 handling | Unknown routes return 404 with `noindex, nofollow` (root `not-found.tsx`) | None | Correct |

---

## 6. On-page SEO findings

- **Titles:** 46–55 characters, all unique, no stuffing. Pattern: `Primary topic · Breaklytix`.
- **Descriptions:** 111–154 characters, all unique, factual, no unsupported claims.
- **H1:** exactly one per public page; H2 hierarchy 5–16 per page; no skipped-level issues detected.
- **OG/Twitter:** present on 34/34 public pages; `og:image` + `twitter:image` confirmed in the earlier audit cycle.
- **Images:** 0 missing ALT attributes across audited pages (4–5 images/page are badge SVGs with explicit alt text).
- **Anchors:** 2 empty anchors/page (icon-only links, low impact); `/providers` uses generic "Official changelog ↗" anchor text ×72 — descriptive in context but repetitive.
- **Duplicate H1/title:** none.
- **Thin page:** `/contact` (183 words) is the only low-word-count page; acceptable for its intent.

---

## 7. Content & keyword findings

- Five commercial landing pages target five distinct head terms and have unique H2s, FAQs and copy; shared chrome causes ~0.38–0.44 word overlap (see `SEO_KEYWORD_MAP.md`). Not duplicate pages.
- Informational/commercial split is mostly correct (`/api-breaking-changes` commercial vs `/docs/breaking-api-changes` informational), but three clusters need clearer differentiation: "API change monitoring" across `/api-change-monitoring`, `/docs/api-change-monitoring`, `/docs/overview`; "code impact" across `/code-impact-analysis` and `/docs/code-breaks`; "provider coverage" across `/providers` and `/docs/providers`.
- No blog/article section exists → no `Article` schema, no editorial content opportunities used. Genuine opportunity (P4) for provider-specific migration guides without inventing capabilities.
- A dedicated indexable "GitHub repository scanner / instant scan" page does not exist — the feature lives on the homepage and on noindexed `/scan/{id}` result pages. Consider a new, distinct page in P4 (not a duplicate of existing pages).

---

## 8. Performance findings

- Live fetch times (warm): homepage 88 ms, pricing 315 ms, providers 386 ms, docs 356 ms, SEO pages 312–416 ms; one cold 404 probe 6.0 s (isolated).
- Public pages are edge-cached (`Cache-Control: public, s-maxage=3600, stale-while-revalidate=86400`) and Brotli-compressed (`content-encoding: br`) — confirmed live.
- SEMrush per-page HTML load times: 0.011–0.179 s (CSV), no slow-page failures live.
- SEMrush bundle estimate: 10–13 JS/CSS files, 165–196 KB per page — normal Next.js App Router output, not excessive.
- Low text-to-HTML ratio (29 pages) is caused by inlined React Server Component payloads and JSON-LD, **not** by thin content: median public page has ~500–1200 visible words. Do not "fix" by removing markup.
- Core Web Vitals (LCP/INP/CLS) cannot be measured from this environment (no field data / lab harness). No claims made. Recommended P3: collect CrUX/PSI or add web-vitals RUM.
- No render-blocking external stylesheet found; all assets are same-origin hashed Next.js bundles.

---

## 9. Structured data assessment

| Type | Where | Verdict |
|---|---|---|
| `Organization`, `WebSite` | Global | Appropriate; `logo.png` 200 |
| `SoftwareApplication` + `AggregateOffer` | Homepage | Appropriate; prices 500–10000 USD match `/pricing` and `/docs/billing`. **Verify billing is actually live** before retaining `Offer` availability (Paddle keys were absent in an earlier ops audit) |
| `Product` + `Offer` | `/pricing` | Appropriate, consistent with visible pricing |
| `FAQPage` + `Question`/`Answer` | Homepage, pricing, providers, 5 SEO pages, docs | Valid JSON and visible FAQ content confirmed; note Google limits FAQ rich results to authoritative sites — schema is still valid, no rich-result claim made |
| `BreadcrumbList` | Docs, SEO pages, providers | Appropriate |
| `CollectionPage` / `ItemList` | `/providers` | Appropriate for a provider directory |
| `Article` | None | Not added — no genuine editorial articles exist |
| `Review` / `AggregateRating` | None | Correctly absent; no fabricated ratings |

**Conclusion:** no fabricated schema. The single SEMrush structured-data flag is not reproducible; verify with Schema.org validator in Phase 2 before changing anything.

---

## 10. Internal linking

- Sitemap pages have 13–19 incoming internal links each (header + footer + cross-links); docs pages have 18–23 outgoing links (sidebar + related guides).
- 42 unique internal link targets re-fetched: **0 broken, 0 redirect chains**.
- SEO landing pages cross-link to each other via "Related guides" and the footer "Guides" column — this resolved the earlier "URL is unknown to Google" GSC note.
- **One flagged orphan is a normalization artifact:** sitemap lists `https://breaklytix.site` (no slash) while internal links point to `/`. Both resolve to the same resource; add the trailing slash to the sitemap entry if the flag must be cleared.
- `/providers` has 74 external links, 72 with `nofollow` — a deliberate choice to avoid passing authority to provider sites. Reconsider only if citation value is desired; not an error.

---

## 11. What must NOT be changed

- Do not add `noindex` to any public marketing, legal, docs or SEO page.
- Do not remove `noindex` from `/login`, `/dashboard/*`, `/admin/*`, `/auth/*`, `/legal-acceptance`, `/checkout`, `/authorize/*`, `/scan/{id}`.
- Do not block private routes in robots.txt (would hide their noindex).
- Do not delete the legacy 308 redirects (`/signup`, `/get-started`, `/newaccount`, `/docs/changelog`).
- Do not strip RSC payloads or inline JSON-LD to chase a text-to-HTML score.
- Do not add AMP, fabricated ratings/reviews/prices, keyword-stuffed text, or duplicate landing pages.

---

## 12. Conclusion and Phase 2 next steps

**Verdict:** No P0 indexing, crawling, or security problem exists. The site's public/private boundary is correctly implemented and verified with live evidence. Recommended Phase 2 work is limited to verification, small cleanups, and content depth — see `SEO_REMEDIATION_ROADMAP.md`.

**Immediate next steps (Phase 2, no code changes in Phase 1):**
1. In GSC: Validate Fix for "Blocked by robots.txt" (stale) and resubmit `sitemap.xml`. Request indexing for `/`, `/api-change-monitoring`, `/api-breaking-changes`.
2. Validate the homepage/pricing JSON-LD with the Schema.org validator; confirm billing availability before keeping `Offer` schema.
3. Decide the `/providers` external `nofollow` policy; optionally normalize the homepage sitemap URL to include `/`.
4. Then implement P2/P3 items from the roadmap with code changes, each verified against live checks.

**Deliverables:** `SEO_AUDIT_REPORT.md`, `SEO_URL_INVENTORY.md`, `SEO_KEYWORD_MAP.md`, `SEO_REMEDIATION_ROADMAP.md`, `SEO_BASELINE_METRICS.md`.
