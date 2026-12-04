# Breaklytix — Phase 3 Keyword Mapping (Evidence-Based)

**Date:** 2026-12-04
**Evidence sources:** Phase 1 `SEO_KEYWORD_MAP.md` (live titles/descriptions/H1s of all 34 URLs), SEMrush Dec 4 page CSV (titles, descriptions, crawl depth, ILR), and public SERP observation for the two head-topic queries (see §5).
**Data policy:** No keyword tool data was supplied. **Search volume and keyword difficulty are recorded as "not available" everywhere.** Competition is described qualitatively from observed search results, not as a numeric score.

---

## 1. Rules applied

- One primary search intent per important page.
- Commercial landing pages own "detect / monitor / for your codebase" language; documentation owns "what is / how to / why" language.
- No invented product capabilities: all angles map to features verified in Phase 3 Task 12 (44-provider monitoring, repo scanning, file/line mapping, alerts, reviewable PRs).
- No new pages created in Phase 3.

---

## 2. Primary keyword map (public, indexable pages)

| Page | Intent | Primary keyword | Secondary keywords | Volume / difficulty | Competition (qualitative) | Content angle |
|---|---|---|---|---|---|---|
| `/` | Brand + commercial investigation | API change monitoring | breaking change detection, GitHub repo scanner, code impact analysis | Not available | High — SERP mixes changelog monitors, OpenAPI-diff CLIs and code-impact tools | Product explanation + instant scan CTA; "know before production" |
| `/pricing` | Transactional | API monitoring pricing | Breaklytix plans, API change monitoring cost, free trial | Not available | Moderate — few competitors publish transparent per-API pricing | Clear plan limits and trial terms |
| `/providers` | Commercial investigation | monitored API providers | API changelog list, Stripe changelog, OpenAI changelog, AWS changelog | Not available | Moderate — directory-style pages | Full provider list + official sources + coverage explainer link |
| `/docs` | Informational navigation | API monitoring documentation | quickstart, fire drill, impact engine | Not available | Low | Hub linking to all guides |
| `/api-change-monitoring` | Commercial | API change monitoring for your codebase | detect API changes, changelog monitoring tool | Not available | High | What the alert contains: source, change, file/line, confidence |
| `/api-breaking-changes` | Commercial | API breaking changes detection | breaking API change alert, detect before production | Not available | High | Six categories of breaking change + early detection |
| `/api-deprecation-monitoring` | Commercial | API deprecation monitoring | deprecated API calls, deprecation alerts | Not available | Moderate | Deprecation vs removal; migration window |
| `/code-impact-analysis` | Commercial | code impact analysis for API changes | affected files, call sites, blast radius | Not available | Moderate | Where the usage map comes from; file/line precision |
| `/third-party-api-monitoring` | Commercial | third-party API monitoring | API dependencies in code, SDK usage detection | Not available | High | From changelog to your code; inventory of dependencies |
| `/about` | Brand/informational | about Breaklytix | how API change monitoring works | Not available | Low | Company/product story |
| `/security` | Trust/informational | Breaklytix security | encrypted credentials, scoped GitHub access | Not available | Low | Data handling and access model |
| `/contact` | Support/transactional | contact Breaklytix support | sales, bug report, security disclosure | Not available | Low | Clear routes + what to include in a report |
| `/privacy`, `/terms`, `/acceptable-use`, `/cookies` | Legal/trust | brand + policy name | data stored, terms, prohibited use, cookies | Not available | Low | Complete, accurate policy text |

### Documentation guides (informational intent — one primary intent each)

| Guide | Primary keyword | Secondary / long-tail | Volume / difficulty |
|---|---|---|---|
| `/docs/overview` | what is Breaklytix | API change monitoring platform | Not available |
| `/docs/quickstart` | connect GitHub in 5 minutes | first scan, 06:00 UTC monitoring | Not available |
| `/docs/breaking-api-changes` | what counts as a breaking API change | six change categories, detect before production | Not available |
| `/docs/sign-in` | GitHub OAuth sign in Breaklytix | repo scope, 30-day sessions, reconnect | Not available |
| `/docs/repository-scanner` | repository scanner | SDK detection, file limits, blind spots | Not available |
| `/docs/providers` | provider coverage and detection | changelog pipeline, classification, deduplication | Not available |
| `/docs/runtime-intelligence` | API health signals | health scores, incidents, rate-limit snapshots | Not available |
| `/docs/code-breaks` | code break detection | file-level findings, deprecations, auto-fix PRs | Not available |
| `/docs/impact-overview` | blast radius analysis | fire drill, deploy-day checklist | Not available |
| `/docs/alerts` | alert lifecycle | email categories, 5/day cap, Slack notification-only | Not available |
| `/docs/agency-mode` | agency mode for client repos | GitHub App, 7-day invites, revocation | Not available |
| `/docs/cli` | developer CLI | API key auth, local scan, Slack routing | Not available |
| `/docs/settings` | account settings | API keys, theme, encryption | Not available |
| `/docs/billing` | plans, trials and billing | $500/$2,000/$10,000, 10-day trial | Not available |
| `/docs/troubleshooting` | troubleshooting Breaklytix | sign-in errors, empty scans, email, invites | Not available |
| `/docs/api-change-monitoring` | what is API change monitoring | what a useful alert contains, method limits | Not available |
| `/docs/github-api-change-impact` | how API changes affect GitHub repos | exposed call sites, SDK version limits | Not available |
| `/docs/stripe-changelog-example` | reading Stripe API changelog | dated versions, impact fields | Not available |

---

## 3. Long-tail opportunities (existing content supports these angles)

| Long-tail query | Target URL | Intent | Evidence in existing content |
|---|---|---|---|
| "how to detect breaking API changes before production" | `/api-breaking-changes` | Commercial | New section + existing "React before the change reaches production" |
| "what does an API change alert include" | `/api-change-monitoring` | Commercial/informational | New "What a useful API change alert contains" section |
| "how to know which files use a deprecated API" | `/api-deprecation-monitoring` | Commercial | New deprecation-vs-removal section + file/line claims |
| "map provider changelog to code line" | `/code-impact-analysis` | Commercial | New "Where the usage map comes from" section |
| "list of monitored API providers and changelogs" | `/providers` | Commercial investigation | 44-provider directory + official source links |
| "third-party API dependencies in a GitHub repo" | `/third-party-api-monitoring` | Commercial | Inventory section + instant scan CTA |
| "how often are provider changelogs checked" | `/docs/providers`, FAQ on landing pages | Informational | Daily fetch documented |
| "GitHub OAuth repo scope Breaklytix" | `/docs/sign-in` | Informational | Doc covers scope, encryption, 30-day sessions |
| "can I scan a public repo without signing up" | `/` + FAQ on 5 landing pages | Commercial | Instant scan exists and is no-account |

---

## 4. Cannibalization assignments (one primary intent per page)

| Cluster | Commercial owner | Informational owner | Rule |
|---|---|---|---|
| API change monitoring | `/api-change-monitoring` | `/docs/api-change-monitoring` | Landing owns "monitor/detect for your codebase"; guide owns "what is" |
| API breaking changes | `/api-breaking-changes` | `/docs/breaking-api-changes` | Landing owns "detect before production"; guide owns "what counts as" |
| Code impact | `/code-impact-analysis` | `/docs/code-breaks`, `/docs/impact-overview` | Landing owns "code impact analysis"; guides own "code break detection" / "blast radius" |
| Third-party monitoring | `/third-party-api-monitoring` | `/providers`, `/docs/providers` | Landing owns "for your code"; directory owns "list of providers"; guide owns "how coverage works" |
| Deprecations | `/api-deprecation-monitoring` | `/docs/code-breaks` | Landing owns "deprecation monitoring"; guide owns "detection in code" |

No page was merged or deleted; intent differentiation is via H1, title, first paragraph and internal anchor text.

---

## 5. Competition observation (qualitative, not scored)

Public SERP observation for "API change monitoring / detect breaking API changes GitHub repository" showed a mix of:
- **OpenAPI/spec-diff tools** (e.g. oasdiff, Breakra) — compare two specs, CI-oriented.
- **Changelog-monitoring tools** (e.g. APIDelta, Harbyn, APIWatch) — read changelogs, classify, alert.
- **Code-impact / PR tools** (e.g. Upseam, FixApi, APISynQ, mendapi, apiwatch) — find affected call sites and open PRs.

Implication for Breaklytix: differentiate on **official provider changelog monitoring (44 providers) + detected code usage + file/line alerts + no-account instant scan**, which is what the current pages describe. No numeric competition or difficulty score is claimed.

---

## 6. Phase 4 content opportunities (grounded, not created in Phase 3)

1. Dedicated indexable "GitHub repository scanner" page — feature exists on the homepage; no duplicate of current pages.
2. Provider-specific guides following `/docs/stripe-changelog-example` pattern (grounded in the 44-provider monitor).
3. Blog/articles only if genuinely editorial; `Article` schema only then.
4. Expand `/contact` trust signals only with factual support information.

**No search volume or keyword difficulty figures are asserted anywhere in this document.**
