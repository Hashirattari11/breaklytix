# Breaklytix — SEO Remediation Roadmap (Phase 2 onward)

**Prepared:** 2026-12-04 · **Status:** plan only — Phase 1 made no code changes.
**Priority key:** P0 = critical (none open) · P1 = canonical/sitemap/structured data/metadata verification · P2 = content & internal linking · P3 = performance & advanced technical · P4 = growth.

---

## P0 — Indexing, crawling, security (no open critical issues)

| Task | Evidence | Verdict |
|---|---|---|
| Confirm public/private boundary stays intact | 34 public URLs `index, follow`; all private routes `noindex, nofollow`; backend 401 without token | **Verified** — no remediation needed |
| Confirm robots.txt is not blocking private routes | Live `Allow: /`; private pages crawlable with noindex | **Verified** — do not re-add disallow rules |

**Rule:** any future change to `app/layout.tsx` metadata defaults must preserve the "private by default, public by explicit opt-in" model. Breaking it would expose dashboard content or deindex the whole site.

---

## P1 — Verification and small technical cleanups

### P1-1 — Clear stale GSC "Blocked by robots.txt" report
- **URL:** Google Search Console → Indexing → Pages (affected: `/dashboard`, `/auth/github`, `/legal-acceptance`)
- **Problem:** GSC still shows blocks from the old robots.txt configuration.
- **Evidence:** live `robots.txt` is `User-Agent: * / Allow: /` + sitemap; the 6 flagged routes return 200 with `noindex, nofollow`.
- **Fix:** click **Validate Fix**; resubmit `https://breaklytix.site/sitemap.xml`; request indexing for `/`, `/api-change-monitoring`, `/api-breaking-changes`.
- **Benefit:** report clears after recrawl; no code change.
- **Risk:** none. **Dependency:** GSC access (user-side). **Verification:** Page indexing report moves to "Excluded by noindex" within 1–2 weeks.

### P1-2 — Re-validate structured data (single SEMrush flag)
- **URL:** `/`, `/pricing` (and all pages with FAQPage)
- **Problem:** SEMrush reported 1 structured-data markup error; live crawl found 0 JSON parse errors across all 34 pages.
- **Evidence:** valid `@graph` types; no `Review`/`AggregateRating`; `/logo.png` 200.
- **Fix:** run the exact URL through Schema.org Validator / GSC Rich Results Test. Only change markup if a real error is returned.
- **Benefit:** closes the only unresolved audit flag without speculative edits.
- **Risk:** low. **Dependency:** validator access. **Verification:** validator shows zero errors.

### P1-3 — Confirm Offer/AggregateOffer schema reflects a real purchasable state
- **URL:** `/`, `/pricing`, `/docs/billing`
- **Problem:** schema exposes `AggregateOffer` (500–10000 USD) and `Offer` with `availability: InStock`; an earlier ops audit found Paddle keys absent in production.
- **Evidence:** prices match visible pricing and docs, so they are not fabricated — but `InStock` implies purchasability.
- **Fix:** if billing is not actually live, remove `availability` or the `Offer` nodes until it is; keep visible pricing text unchanged.
- **Benefit:** factual accuracy of machine-readable data. **Risk:** low. **Dependency:** billing status confirmation. **Verification:** validator + visible-page consistency check.

### P1-4 — Optional: normalize homepage sitemap URL
- **URL:** `https://breaklytix.site` in `sitemap.xml`
- **Problem:** SEMrush flagged 1 orphaned sitemap page; internal links use `href="/"` (normalized to `https://breaklytix.site/`).
- **Evidence:** canonical on homepage is `https://breaklytix.site` (no slash); both forms return 200; no actual orphan exists.
- **Fix:** emit `https://breaklytix.site/` in `app/sitemap.ts` so sitemap and internal links match byte-for-byte.
- **Benefit:** clears a cosmetic notice. **Risk:** minimal. **Dependency:** none. **Verification:** sitemap contains trailing slash; GSC notice clears on recrawl.

### P1-5 — Optional: add `X-Robots-Tag: noindex, nofollow` to private routes
- **URL:** `/login`, `/auth/*`, `/dashboard/*`, `/admin/*`, `/legal-acceptance`, `/checkout`, `/authorize/*`
- **Problem:** exclusion currently relies on meta robots only; no header found on any of the 73 audited URLs.
- **Evidence:** meta noindex present and effective because robots.txt allows crawling; no leak found in server HTML.
- **Fix:** add defensive header for private path prefixes in `next.config.js` headers(), leaving public pages untouched.
- **Benefit:** defense-in-depth; explicit signal in HTTP layer. **Risk:** medium if prefixes are wrong — must exclude public pages. **Dependency:** careful path matching. **Verification:** `curl -I` on public + private routes; public pages must keep `index, follow`.

---

## P2 — Content quality, keyword mapping, internal linking

### P2-1 — Decide the `/providers` external nofollow policy
- **URL:** `/providers`
- **Problem:** 72 outbound links carry `rel="noopener noreferrer nofollow"`; SEMrush lists them as a notice.
- **Evidence:** source explicitly sets nofollow on official-changelog links; they are citations to authoritative provider sites.
- **Fix:** choose one: (a) keep nofollow — no ranking harm, deliberate; or (b) drop `nofollow`, keep `noopener noreferrer`, if citation value is desired. Document the decision; do not change blindly.
- **Benefit:** policy clarity. **Risk:** low either way. **Dependency:** product/SEO owner decision. **Verification:** re-crawl link attributes and SEMrush notice count.

### P2-2 — Improve `/providers` external anchor text
- **URL:** `/providers`
- **Problem:** 72 repeated anchors read "Official changelog ↗" / "Release notes ↗".
- **Evidence:** live crawl shows repeated generic anchors with SVG suffix text.
- **Fix:** include the provider name in the accessible anchor text, e.g. `aria-label="Stripe official changelog"` or visible text "Stripe changelog ↗".
- **Benefit:** clearer context for users and crawlers. **Risk:** low. **Dependency:** none. **Verification:** crawl anchors; no empty/generic repeats.

### P2-3 — Deepen unique body copy on the 5 SEO landing pages
- **URL:** `/api-change-monitoring`, `/api-breaking-changes`, `/api-deprecation-monitoring`, `/code-impact-analysis`, `/third-party-api-monitoring`
- **Problem:** shared template yields word-level Jaccard 0.38–0.44.
- **Evidence:** unique H1/H2s and FAQs confirmed; not duplicate pages.
- **Fix:** add 1–2 genuinely unique, product-supported sections per page (examples grounded in existing docs); do **not** create new near-identical pages or keyword-stuff.
- **Benefit:** stronger topical distinctness. **Risk:** low. **Dependency:** content review for factual accuracy. **Verification:** re-measure overlap; keep word counts 450–700.

### P2-4 — Optional expansion of `/contact`
- **URL:** `/contact`
- **Problem:** 183 words; SEMrush's only "low word count" page.
- **Evidence:** it is a contact/conversion page; thinness matches intent.
- **Fix:** optionally add a short "What to include in your report" or "Response expectations" section — factual only.
- **Benefit:** marginal. **Risk:** low. **Dependency:** support owner input on response times. **Verification:** word count ~250–350; no unsupported SLA claims.

### P2-5 — Disambiguate cannibalized anchors (no page merges)
- **URL:** `/api-change-monitoring` ↔ `/docs/api-change-monitoring` ↔ `/docs/overview`; `/code-impact-analysis` ↔ `/docs/code-breaks`
- **Problem:** shared head terms blur commercial vs informational intent.
- **Evidence:** see `SEO_KEYWORD_MAP.md` §3.
- **Fix:** keep pages; adjust internal anchor text and first-paragraph framing so commercial pages own "detect/monitor/tool" and docs own "what is/how to".
- **Benefit:** clearer intent signals. **Risk:** low. **Dependency:** content edits. **Verification:** anchor-text crawl; titles/H1s remain unique.

### P2-6 — Add contextual link from `/providers` to `/docs/providers`
- **URL:** `/providers`
- **Problem:** directory page does not deeply link the "how coverage works" explainer.
- **Evidence:** 14 incoming links but link graph shows no direct `/providers → /docs/providers` path in the top anchors.
- **Fix:** add one descriptive inline link "How provider coverage and detection work".
- **Benefit:** distributes authority to informational doc. **Risk:** none. **Verification:** internal link graph re-crawl.

---

## P3 — Performance and advanced technical

### P3-1 — Measure Core Web Vitals properly
- **URL:** all public pages
- **Problem:** LCP/INP/CLS cannot be measured from a server-side crawl; SEMrush "slow page load" warnings are generic.
- **Evidence:** live warm fetch 88–416 ms, Brotli, edge cache `s-maxage=3600`; one cold 6 s 404 outlier.
- **Fix:** collect CrUX field data or add `web-vitals` RUM; investigate before optimizing.
- **Benefit:** evidence-based performance work. **Risk:** none. **Verification:** real LCP/INP/CLS values per template.

### P3-2 — Keep bundle growth bounded
- **URL:** all pages (13 JS/CSS assets on homepage; ~165–196 KB/page in SEMrush)
- **Problem:** framework output is normal but should not grow unchecked.
- **Evidence:** lazy interactive-story chunk and edge caching already implemented in the previous cycle.
- **Fix:** budget-check bundles on each deploy; keep below-fold components dynamically imported.
- **Benefit:** stable first paint. **Risk:** none. **Verification:** bundle report per deploy.

### P3-3 — Polish `llms.txt`
- **URL:** `/llms.txt`
- **Problem:** SEMrush notice "Llms.txt has formatting issues".
- **Evidence:** 200, plain text, 5 KB, 667 words.
- **Fix:** optional format normalization; low priority because it is not a Google ranking factor.
- **Benefit:** minor. **Risk:** none. **Verification:** 200 + readable structure.

### P3-4 — Optional favicon alias
- **URL:** `/favicon.ico`
- **Problem:** 404 when requested directly.
- **Evidence:** Next.js `app/icon.png` exists and is emitted as `<link rel="icon">`, so browsers use it.
- **Fix:** optional `/favicon.ico` alias or `metadata.icons` entry if third-party tools require the classic path.
- **Benefit:** cosmetic. **Risk:** none. **Verification:** 200 on `/favicon.ico` if implemented.

---

## P4 — Content expansion and organic growth

| Task | URLs / scope | Problem / opportunity | Evidence | Fix | Benefit | Risk | Dependencies | Verification |
|---|---|---|---|---|---|---|---|---|
| P4-1 | New `/github-repository-scanner` (new distinct page) | Instant repo scan has no indexable dedicated page | Feature exists on homepage; `/scan/{id}` is noindexed | Create a genuinely distinct page targeting "scan GitHub repo for API dependencies"; do not duplicate existing landing pages | New intent coverage | Medium (new page must be unique) | Content + product accuracy review | 200, unique H1, in sitemap, self-canonical |
| P4-2 | `/docs/*` provider-specific guides | Only one provider example exists (`stripe-changelog-example`) | Documented 44-provider monitoring | Add guides following that pattern, grounded in existing detection behavior | Long-tail coverage | Low | Factual review per provider | Unique title/H1, Article schema only if editorial |
| P4-3 | New `/blog/*` (optional) | No editorial content; no `Article` schema used | No blog routes exist | Publish genuine articles; add `Article` schema only to real editorial pages | Organic growth | Medium (content velocity) | Editorial process | Schema validator + indexability checks |
| P4-4 | Internal linking review after new content | Authority distribution may shift | Current pages have 13–19 incoming links | Re-run link graph; ensure new pages reachable within 2 clicks with descriptive anchors | Crawl efficiency | Low | P4-1..P4-3 complete | Crawl depth report |

---

## Explicitly forbidden actions (preserve functionality and honesty)

- No `noindex` on public pages; no removal of `noindex` from private routes.
- No robots.txt disallow rules for private routes.
- No deletion of pages or legacy 308 redirects.
- No stripping of Next.js RSC payloads or JSON-LD to improve text-to-HTML ratio.
- No fabricated ratings/reviews/prices, no unsupported feature claims, no keyword stuffing, no duplicate landing pages, no AMP.
- No code changes in Phase 1 — this document is the plan, not the implementation.

---

## Verification checklist for Phase 2 completion

1. All 34 public URLs: 200, `index, follow`, self-canonical, in sitemap.
2. All private routes: 200, `noindex, nofollow`, not in sitemap, no user data in HTML, backend 401/403 without token.
3. `robots.txt`: `Allow: /` + sitemap reference; no public page blocked.
4. Schema.org validator: zero errors on changed pages.
5. Internal link re-crawl: 0 broken, 0 chains, 0 orphans (after normalization).
6. Performance: no regression in warm fetch time; bundles remain within budget.
7. GSC: stale reports validated; sitemap resubmitted.
