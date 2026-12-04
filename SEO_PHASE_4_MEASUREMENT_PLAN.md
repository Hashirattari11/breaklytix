# Breaklytix — Phase 4 Measurement & Reporting Plan

**Date:** 2026-12-04 · **Rule:** no baseline or result is asserted without a real data source.

---

## 1. Available data sources

| Source | Status | What it gives |
|---|---|---|
| Google Search Console | Not accessed (owner authorization needed) | Organic clicks, impressions, average position, indexed pages, queries, landing pages |
| Bing Webmaster Tools | Not accessed | Bing impressions/clicks, indexation |
| GTM / first-party `dataLayer` | Present in site (`GTM-MGTNL7FR`, `lib/analytics.ts`) | Conversion events: `landing_page_view`, `story_*`, `scan_started`, `github_signup_clicked`, etc. |
| Backend analytics events | Present (`instant_scan_events`, admin funnel) | Scan funnel counts, email captures, shares, badge copies |
| Analytics provider (GA4/Plausible/PostHog) | Not configured in this environment | Would add sessions, engagement, conversions — to be connected only by owner |
| CrUX / PageSpeed Insights | Not accessed | Real field Core Web Vitals |

**No baseline metrics are invented.** The Phase 1/2/3 "baseline" numbers are crawl/audit measurements, not GSC performance data.

---

## 2. Metrics to track

| Category | Metric | Source | Cadence |
|---|---|---|---|
| Search visibility | Organic clicks, impressions, average position | GSC | Weekly (first 8 weeks), then monthly |
| Indexation | Indexed pages, excluded reasons, sitemap coverage | GSC + local sitemap check | Weekly |
| Keyword visibility | Queries per article, positions by cluster | GSC | Monthly |
| Article performance | Clicks/CTR per `/blog/*` URL, engagement time (when analytics connected) | GSC + analytics | Monthly |
| Conversion | `story_started → story_completed → github_signup_clicked`, `scan_started → scan_completed → email_captured` | dataLayer + backend events | Weekly |
| Sign-ups from content | Organic landing pages leading to authenticated accounts | GSC + backend `instant_scans.user_id` | Monthly |
| Engagement | Scroll depth / related-article clicks (if instrumented) | Analytics | Monthly |
| Technical health | 200 status, canonical, JSON-LD validity, broken links | `npm run seo:validate` + crawl | Each deploy |

---

## 3. Instrumentation requirements

1. Confirm GTM container publishes `dataLayer` events to an analytics property; no new dependency needed.
2. Add UTM tags to all distributed links (`utm_source`, `utm_medium`, `utm_campaign`, `utm_content=slug`) — see distribution strategy.
3. If Article schema uses `author: Organization`, keep site-wide consistent; do not fabricate a person.
4. Keep article `dateModified` truthful when content changes; sitemap reads the same registry.

---

## 4. Reporting template (filled only with real data)

```
Period: [dates]
Organic clicks (GSC): [value]   Impressions: [value]   Avg position: [value]
Indexed / submitted pages: [value] / 41
Top blog articles by clicks: [URL, clicks, impressions]
Top queries by cluster: [query, clicks, position]
Conversions from content: [event counts from dataLayer / backend]
Technical checks: [seo:validate result, JSON-LD errors, broken links]
Notes: [what changed, what to test next]
```

Until GSC/analytics access is granted, these fields remain blank — they are not estimated.

---

## 5. Decision rules for Phase 5

- Expand a cluster only if at least two articles in it earn real impressions/clicks.
- Rewrite (not delete) pages with impressions but low CTR — test title/description.
- Drop planned topics that show no demand after a real keyword export is obtained.
- Keep publishing cadence quality-gated: skip a week rather than publish filler.
- Re-baseline `SEO_BASELINE_METRICS.md` with the first full month of real GSC data.
