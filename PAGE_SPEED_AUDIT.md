# Breaklytix — PageSpeed Insights Audit (Mobile)

**Source:** https://pagespeed.web.dev/analysis/https-breaklytix-site/1n0rxi3n7sap6kkf6spxnz (report generated **Dec 18, 2026, 10:05 PM**, form factor: mobile).
**Extraction:** PSI API quota was exhausted (HTTP 429), so the Lighthouse JSON embedded in the report page itself was parsed.

---

## 1. Field data (real users)

**No Data** — Chrome UX Report does not have sufficient real-world speed data for this origin. All numbers below are **lab (simulated mobile) data**, not measured field Core Web Vitals. No ranking or real-user claim is made.

## 2. Lighthouse category scores (lab, mobile)

| Category | Score |
|---|---:|
| Performance | **99** |
| Accessibility | **88** |
| Best Practices | **92** |
| SEO | **100** |
| Agentic Browsing (new Lighthouse category) | **67** |

## 3. Lab metrics

| Metric | Value | Assessment |
|---|---:|---|
| First Contentful Paint | 1.7 s | Good |
| Largest Contentful Paint | 1.7 s | Good (< 2.5 s) |
| Total Blocking Time | 10 ms | Excellent |
| Cumulative Layout Shift | 0 | Excellent |
| Speed Index | ~0.8–1.7 s | Good |
| Time to Interactive | 2.9 s | Acceptable |
| Max Potential FID | 70 ms | Good |
| Main-thread work | 0.6 s | Good |
| Bootup time | 0.2 s | Good |

Performance is already very strong after the earlier optimization pass (edge caching, deferred GTM, lazy below-fold API grid).

## 4. Failing audits / opportunities

| Audit | Impact | Notes |
|---|---|---|
| `color-contrast` | Accessibility | Background/foreground pairs below sufficient contrast ratio |
| `aria-required-children` | Accessibility | An ARIA role has missing required child roles |
| `target-size` | Accessibility (mobile) | Some touch targets lack sufficient size/spacing |
| `agent-accessibility-tree` / `agentic-browsing` 67 | AI/agent discovery | Accessibility tree not well formed for agents |
| `errors-in-console` | Best Practices | Browser errors logged to console |
| `inspector-issues` | Best Practices | Chrome DevTools Issues panel entries |
| `render-blocking-insight` | Performance (small) | Estimated saving ~100 ms |
| `legacy-javascript-insight` | Performance (small) | Estimated saving ~12 KiB |

SEO category is 100 — no SEO failures in this report.

## 5. Recommended order of work (not yet applied)

1. Locate and fix the exact colour-contrast pairs and ARIA tree issue (Accessibility 88 → target 95+).
2. Enlarge/spread small mobile tap targets (header/nav or footer links are common culprits).
3. Inspect console errors and DevTools issues and fix the source (likely a client script/hydration or third-party script warning) — do not suppress them.
4. Then evaluate the small render-blocking (100 ms) and legacy JS (12 KiB) opportunities only if they do not remove product functionality.
5. Re-run PSI and, when CrUX has enough data, confirm real-user LCP/INP/CLS.

## 6. Verification status

- No code was changed for this audit.
- Previous performance work remains deployed and live.
- Field CWV still unavailable — this report is lab data only.
