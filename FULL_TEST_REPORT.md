# Breaklytix — Full Tooling Test Report

**Date:** 2026-12-18 · **Environment:** local Windows dev box, repo `D:\autofix`, local production build (`next start` on `127.0.0.1:3000`). Production was NOT load-tested.

---

## 1. Autocannon (load test, local production build)

Command: `npx -y autocannon -c 10 -d 10 -p 10 http://127.0.0.1:3000/`

| Metric | Result |
|---|---:|
| Duration | 10.09 s |
| Connections / pipelining | 10 / 10 |
| Requests | **2,022** (≈181 req/s) |
| Throughput | **14.3 MB/s** avg |
| Latency p50 | 471 ms |
| Latency p97.5 | 1,077 ms |
| Latency p99 | 1,264 ms |
| Max latency | 8,630 ms |
| Errors / non-2xx | 0 reported |

Interpretation: single local Node instance under 100 in-flight requests stays stable with zero errors. p50 ~470 ms is expected for a single local server rendering a 77 KB HTML page; production edge cache shows `HIT/PRERENDER` and warm TTFB 0.19–0.43 s.

## 2. Lighthouse (CLI, local production build, mobile emulation)

Command: `npx -y lighthouse http://127.0.0.1:3000/ --only-categories=performance,accessibility,best-practices,seo --chrome-flags="--headless --no-sandbox --disable-gpu" --output=json`

| Category | Score |
|---|---:|
| Performance | **69** |
| Accessibility | 88 |
| Best Practices | 92 |
| SEO | **100** |

| Metric | Value |
|---|---:|
| FCP | 2.0 s |
| LCP | 2.0 s |
| TBT | **1,870 ms** |
| CLS | **0** |
| Speed Index | 3.3 s |
| TTI | 4.6 s |

Main-thread breakdown: `styleLayout 4.08 s`, `scriptEvaluation 1.6 s`, `other 1.4 s`. Long tasks: 17, largest 1,192 ms (mostly unattributed/layout work).

**Important discrepancy:** the PSI report for the deployed production homepage (same design, Dec 18 lab run) scored **Performance 99, TBT 10 ms, LCP 1.7 s**. The local CLI run happens on a dev machine with CPU throttling, no Vercel edge cache, and ran immediately after a 10 s load test — its lower Performance score is **not** representative of production. No production regression claim is made from it.

Common failures in both local and PSI runs:
- `color-contrast`
- `aria-required-children`
- `target-size` (mobile tap targets)
- `errors-in-console` / `inspector-issues`

These are known and documented in `PAGE_SPEED_AUDIT.md`; not fixed in this pass.

## 3. gitleaks v8.30.1 (secret scan)

Command: `gitleaks detect --source D:\autofix --report-format json --report-path … --redact --no-banner`
Scanned **182 commits**, 6.54 MB, found **29 findings**.

| Rule | Count | Classification |
|---|---:|---|
| `stripe-access-token` | 13 | Synthetic fixtures in tests (`sk_live_abcdefghijklmnop1234`, placeholders) — false positives |
| `generic-api-key` | 14 | Sample/test strings (`STRIPE_TEST_KEY`, placeholders, test admin tokens) + the **public IndexNow key** in `frontend/scripts/indexnow.mjs` (designed to be public at `/<key>.txt`) |
| `slack-bot-token` | 2 | Placeholder `xox…` strings in `test_health_intelligence.py` — false positives |

All 29 findings are in test fixtures or an intentionally public verification key. **No live credential was found in tracked source or history by this scan.** A `.gitleaksignore` baseline was deliberately NOT added — it could hide a real future leak. Earlier operational advice about rotating the exposed Supabase PAT remains separate from this repo scan.

## 4. Existing verification re-used (no changes this pass)

| Check | Result |
|---|---|
| Backend pytest | 530 passed |
| `npx tsc --noEmit` | clean |
| `npm run build` | exit 0 |
| `npm run seo:validate` | 47 URLs, 0 failures |
| Sitemap / robots / canonical / private noindex | verified live (`SEO_INDEXING_AUDIT.md`) |
| PSI field data (CrUX) | No Data — lab data only |

## 5. Honest conclusions

- Load test: stable, zero errors under local synthetic load.
- Lighthouse: SEO 100; Accessibility 88 and console issues remain real improvement targets. Local Performance 69 is an artifact of the dev environment; production PSI lab is 99.
- gitleaks: 29 findings, all classified as fixtures/public key — no live secret exposed in repo.
- No application code was changed for these tests.

---

## 6. Post-fix verification (same day)

After fixing the issues above:

| Check | Before | After |
|---|---:|---:|
| Lighthouse Accessibility | 88 | **100** |
| Lighthouse Best Practices | 92 | **100** |
| Lighthouse SEO | 100 | **100** |
| Failing audits | 5 | **0** |

Fixes applied:
- **CSP**: `script-src` now allows `https://www.googletagmanager.com`; `connect-src` allows `https://www.googletagmanager.com`, `https://www.google-analytics.com`, `https://region1.google-analytics.com` (GTM + GA4 beacons were blocked).
- **ARIA**: story step dots `role="tablist"` → `role="group"`; `aria-current` now `"step"`.
- **Target size**: 9 px dots → 24×24 px buttons.
- **Contrast**: `.aha-label` / `.aha-action-meta` `#8b8b93` → `#a8a8b0`.
- **Skip link** globally + `id="main-content"` landmarks.
- **Dashboard**: server-rendered H1 and panel headings H3 → H2 (no hierarchy skip).

Deployed and verified live: commit `92af71d`, deployment `autofix-54td4x5u7`.

