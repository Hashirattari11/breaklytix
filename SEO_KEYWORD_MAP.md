# Breaklytix — Keyword Map & Content Strategy (Phase 1)

**Audit date:** 2026-12-04 · Evidence: live titles, descriptions, H1s, H2s and word counts of all 34 indexable URLs.
**Rule applied:** only capabilities that exist in the product are described. No invented features, no fabricated results.

---

## 1. Positioning and topic scope (supported claims only)

Supported positioning (from live content and docs):
- Monitors 44 third-party API provider changelogs.
- Detects breaking/deprecated API changes from official provider notices.
- Maps a change to repositories, files, lines and call sites via static analysis of connected GitHub repos.
- Offers a no-account instant repo scan, GitHub OAuth sign-in, daily monitoring, alerts, impact/fire-drill tooling, agency mode, CLI and Slack notifications.
- Pricing: Starter $500/10 APIs, Growth $2,000/50 APIs, Enterprise $10,000/unlimited; 10-day trial.

**Not supported and must not be claimed:** uptime/response-time monitoring as the primary product, guaranteed detection of every change, security-audit claims, invented customer counts, ratings or rankings.

---

## 2. Primary keyword map (all 34 indexable pages)

| URL | Search intent | Primary keyword | Secondary keywords | Current H1 | Words | Assessment |
|---|---|---|---|---|---:|---|
| `/` | Brand + commercial investigation | API change monitoring / Breaklytix | API breaking change detection, GitHub repo scanner, third-party API monitoring | Never let a broken API catch you off guard. | 1602 | Strong; brand headline, descriptive body |
| `/pricing` | Transactional | API monitoring pricing | Breaklytix plans, API change monitoring cost, free trial | Simple, transparent pricing | 336 | Clear; thin but sufficient for intent |
| `/providers` | Commercial investigation | monitored API providers | API changelog list, Stripe changelog, OpenAI changelog, AWS changelog | 44 API providers, monitored at the source | 1038 | Strong directory; generic repeated anchors |
| `/docs` | Informational navigation | API monitoring documentation | guides, quickstart, fire drill, impact engine | Breaklytix Documentation | 597 | Strong hub |
| `/api-change-monitoring` | Commercial | API change monitoring for codebases | detect API changes, changelog monitoring tool | API Change Monitoring | 493 | Good; overlaps docs piece (see §3) |
| `/api-breaking-changes` | Commercial | API breaking changes detection | breaking API change alert, detect breaking changes early | API Breaking Changes | 497 | Good; distinct from informational doc |
| `/api-deprecation-monitoring` | Commercial | API deprecation monitoring | deprecated API calls, deprecation alerts | API Deprecation Monitoring | 447 | Good |
| `/code-impact-analysis` | Commercial | code impact analysis for API changes | affected files, call sites, blast radius | Code Impact Analysis | 448 | Good; adjacent to `/docs/code-breaks` |
| `/third-party-api-monitoring` | Commercial | third-party API monitoring | API dependencies in code, SDK usage detection | Third-Party API Monitoring | 438 | Good; overlaps `/providers` slightly |
| `/about` | Brand/informational | about Breaklytix | how API change monitoring works | About Breaklytix | 475 | Good |
| `/security` | Trust/informational | Breaklytix security | encrypted credentials, scoped GitHub access | Security | 693 | Strong |
| `/contact` | Transactional/support | contact Breaklytix support | sales, bug report, security disclosure | Contact Support | 183 | Thin by intent; optional expansion |
| `/docs/overview` | Informational/brand | what is Breaklytix | API change monitoring platform | What is Breaklytix? | 859 | Brand term overlaps category term (see §3) |
| `/docs/quickstart` | Informational | Quickstart connect GitHub | first scan, 06:00 UTC pipeline | Quickstart | 851 | Strong |
| `/docs/breaking-api-changes` | Informational | what counts as a breaking API change | change categories, detection before production | What counts as a breaking API change? | 1279 | Strong; clearly informational |
| `/docs/sign-in` | Informational/support | GitHub OAuth sign in Breaklytix | repo scope, 30-day session, reconnect | Sign in and connect GitHub | 968 | Strong |
| `/docs/repository-scanner` | Informational | repository scanner | SDK detection, file limits, blind spots | Repository Scanner | 876 | Strong |
| `/docs/providers` | Informational | provider coverage and detection | changelog pipeline, classification, deduplication | Monitored providers and changelog pipeline | 958 | Strong; overlaps `/providers` by topic, not intent |
| `/docs/runtime-intelligence` | Informational | API health signals | health scores, incidents, rate-limit snapshots | Runtime Intelligence | 869 | Strong |
| `/docs/code-breaks` | Informational | code break detection | file-level findings, deprecations, auto-fix PRs | Code breaks, deprecations and auto-fix PRs | 1222 | Strong |
| `/docs/impact-overview` | Informational | blast radius analysis | fire drill, deploy-day checklist, verification status | Impact Engine, fire drills and deploy day | 1135 | Strong |
| `/docs/alerts` | Informational | alert lifecycle | email categories, 5/day cap, Slack notification-only | Alerts, notifications and email delivery | 1196 | Strong |
| `/docs/agency-mode` | Informational | agency mode for client repos | GitHub App, 7-day invites, revocation | Agency Mode: clients, invites and access | 1043 | Strong |
| `/docs/cli` | Informational | developer CLI | API key auth, local scan, Slack routing | Developer CLI and Slack integration | 976 | Strong |
| `/docs/settings` | Informational | account settings | API keys, theme, encryption model | Settings, theme, API keys and security | 936 | Strong |
| `/docs/billing` | Informational | plans trials and billing | $500/$2000/$10000, 10-day trial | Plans, trials and billing | 880 | Strong |
| `/docs/troubleshooting` | Informational/support | troubleshooting Breaklytix | sign-in errors, empty scans, email, invites | Troubleshooting and FAQ | 1378 | Strong |
| `/docs/api-change-monitoring` | Informational | what is API change monitoring | what a useful alert contains, method limits | What is API change monitoring? | 1228 | Good; intent differs from commercial landing |
| `/docs/github-api-change-impact` | Informational | how API changes affect GitHub repos | exposed call sites, SDK version limits | How API changes affect GitHub repositories | 1165 | Strong |
| `/docs/stripe-changelog-example` | Informational | reading Stripe API changelog | dated API versions, impact fields | Worked example: reading Stripe's changelog | 1096 | Strong; unique provider-specific asset |
| `/privacy` | Trust/legal | Breaklytix privacy policy | data stored, OAuth, scanning | Privacy Policy | 854 | Complete |
| `/terms` | Trust/legal | Breaklytix terms of service | accounts, acceptable use, liability | Terms of Service | 923 | Complete |
| `/acceptable-use` | Trust/legal | acceptable use policy | prohibited uses | Acceptable Use Policy | 476 | Complete |
| `/cookies` | Trust/legal | cookie policy | local/session storage, no tracking cookies | Cookie Policy | 442 | Complete |

---

## 3. Keyword cannibalization assessment

| Cluster | Competing URLs | Intent split | Verdict | Recommended action |
|---|---|---|---|---|
| "API change monitoring" | `/api-change-monitoring`, `/docs/api-change-monitoring`, `/docs/overview`, homepage | Commercial vs informational vs brand vs brand | **Acceptable but blurred** | Keep the commercial landing as the primary target; make `/docs/overview` H1/title purely brand-focused ("What is Breaklytix?") and keep doc anchor text "what is API change monitoring" — already partially done |
| "API breaking changes" | `/api-breaking-changes`, `/docs/breaking-api-changes` | Commercial vs informational | **Healthy split** | Preserve different H1s (already distinct); internal anchors should say "detect API breaking changes" (landing) vs "what counts as a breaking change" (doc) |
| "Code impact analysis" | `/code-impact-analysis`, `/docs/code-breaks`, `/docs/impact-overview` | Commercial vs informational vs how-to | **Adjacent, not duplicate** | Keep distinct anchors: "code impact analysis" vs "code break detection" vs "blast radius / fire drill" |
| "Third-party API monitoring" | `/third-party-api-monitoring`, `/providers`, `/docs/providers` | Commercial vs directory vs informational | **Healthy** | `/providers` should own "list of monitored API providers"; landing owns "third-party API monitoring for codebases" |
| "API deprecation monitoring" | `/api-deprecation-monitoring`, `/docs/code-breaks` | Commercial vs informational mention | **Healthy** | No change needed |

**Rule for Phase 2:** never merge these pages. Differentiate with intent-specific H1s, internal anchor text and first-paragraph framing, not by adding more repetitions of the head term.

---

## 4. Template overlap check (5 SEO landing pages)

Word-set Jaccard similarity (live text):

| Pair | Similarity |
|---|---:|
| `/api-change-monitoring` ↔ `/third-party-api-monitoring` | 0.439 |
| `/api-change-monitoring` ↔ `/api-breaking-changes` | 0.427 |
| `/api-breaking-changes` ↔ `/third-party-api-monitoring` | 0.424 |
| `/api-breaking-changes` ↔ `/code-impact-analysis` | 0.383 |

**Interpretation:** moderate overlap comes from shared header/footer/FAQ chrome and the shared `SeoLandingPage` component. Each page has a unique H1 and unique content H2s:

- `/api-change-monitoring`: "What is API change monitoring?" / "How Breaklytix monitors API changes" / "Why it matters"
- `/api-breaking-changes`: "What counts as an API breaking change" / "How Breaklytix surfaces breaking API changes" / "React before the change reaches production"
- `/api-deprecation-monitoring`: "What API deprecation monitoring covers" / "How Breaklytix handles deprecations" / "Plan migrations before the deadline"
- `/code-impact-analysis`: "What code impact analysis means" / "How Breaklytix performs code impact analysis" / "Reduce noise, focus on real impact"
- `/third-party-api-monitoring`: "What third-party API monitoring means" / "How Breaklytix monitors third-party APIs" / "See what your code depends on"

**Not duplicate content.** Phase 2 should deepen unique sections (examples, supported sub-topics) rather than create new near-identical pages.

---

## 5. Missing content topics / opportunities (P4, all grounded in existing product)

1. **Dedicated "GitHub repository scanner / instant scan" page** — the instant scan feature currently lives on the homepage and on noindexed `/scan/{id}` result pages. A distinct indexable page would target "scan GitHub repo for API dependencies" without duplicating existing pages.
2. **Provider-specific guides** following the existing `/docs/stripe-changelog-example` pattern (e.g., reading an OpenAI or AWS changelog entry) — grounded in the existing 44-provider monitor; do not claim detection of a specific real-world change.
3. **"How to map an API change to your code"** tutorial — grounded in documented file/line mapping and static analysis.
4. **"Breaking change categories explained"** already exists at `/docs/breaking-api-changes`; expand with examples only where the product actually classifies them.
5. **No blog/article section exists** — if added in P4, use genuine editorial pages only; then `Article` schema becomes appropriate. Do not add `Article` markup to product/legal pages.

---

## 6. Metadata quality check (all 34 pages)

| Check | Result |
|---|---|
| Title length | 46–55 characters; unique; no stuffing |
| Description length | 111–154 characters; unique; factual |
| H1 | Exactly one per page; no duplicate with title |
| H2 hierarchy | 5–16 per page; logical order |
| OG + Twitter tags | 100% present, with images (verified in prior audit cycle) |
| Image ALT | 100% of audited images have ALT |
| Anchor text | 2 icon-only empty anchors/page (low impact); `/providers` repeats "Official changelog ↗" ×72 — consider more descriptive per-provider anchors in P2 |

---

## 7. Internal linking recommendation (for Phase 2 implementation)

```
Homepage
 ├── /pricing (primary commercial)
 ├── /providers (directory)
 ├── /api-change-monitoring ─┬─ /api-breaking-changes
 │                           ├─ /api-deprecation-monitoring
 │                           ├─ /code-impact-analysis
 │                           └─ /third-party-api-monitoring
 ├── /docs (hub)
 │    ├── /docs/overview → /docs/quickstart → /docs/repository-scanner
 │    ├── /docs/breaking-api-changes → /docs/code-breaks → /docs/impact-overview
 │    └── /docs/providers → /docs/alerts → /docs/troubleshooting
 └── /about → /security → /contact
```

- Each SEO landing already links to sibling guides via "Related guides" and the footer "Guides" column — 13–19 incoming internal links/page.
- Docs pages have 18–23 outgoing internal links via sidebar and related guides.
- Add a contextual link from `/providers` to `/docs/providers` ("How coverage and detection work") and from `/docs/repository-scanner` to a future scanner page if created.
- Keep anchor text descriptive and intent-specific (see §3). Do not add links to private routes from public pages except the login CTA.
