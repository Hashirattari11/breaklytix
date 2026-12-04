# Breaklytix — Phase 3 Metadata Before/After Report

**Date:** 2026-12-04 · **Scope:** all 34 indexable public pages, rendered HTML (local production build).
Rendered titles include the root template suffix `· Breaklytix` unless a page uses an absolute title.
Length limits used: title 30–70 chars, description 80–165 chars. **0 duplicates** after changes.

---

## 1. Pages with metadata changes

| URL | Old title | New title | Old description | New description |
|---|---|---|---|---|
| `/` | Breaklytix — Know What API Changes Will Break Your Code | **API Change Monitoring & Code Impact \| Breaklytix** | Breaklytix monitors third-party API provider changelogs, detects breaking changes, and maps their impact to the exact files in your GitHub repositories. | **API change monitoring that tracks 44 provider changelogs, detects breaking changes and maps them to the exact files in your GitHub repositories.** |
| `/api-breaking-changes` | API Breaking Changes: Detect Them Early · Breaklytix | **API Breaking Changes: Detect Them Before Production · Breaklytix** | Breaklytix detects API breaking changes published by your providers and maps each one to the exact files that call the endpoint. | **Detect API breaking changes from official provider changelogs and see the exact files and lines in your code that need review.** |
| `/api-change-monitoring` | API Change Monitoring for Your Codebase · Breaklytix | unchanged | Breaklytix monitors API changelogs and maps every change to the files and lines that use the affected endpoint. | **API change monitoring that tracks 44 provider changelogs and maps breaking changes to the exact files in your GitHub repositories.** |
| `/api-deprecation-monitoring` | API Deprecation Monitoring for Your Stack · Breaklytix | unchanged | Track API deprecations across providers you use. Breaklytix monitors changelogs and alerts when deprecated calls are still in your code. | **Track API deprecations across 44 providers and see which deprecated calls are still in your code before the provider removes them.** |
| `/code-impact-analysis` | Code Impact Analysis for API Changes · Breaklytix | unchanged | Breaklytix maps each provider change to the repositories, files and lines that use the affected endpoint, so you know exactly what to fix and where. | **Map every provider change to the repositories, files and lines that call the affected endpoint, so you know exactly what to fix.** |
| `/third-party-api-monitoring` | Third-Party API Monitoring for Your Code · Breaklytix | unchanged | Breaklytix monitors third-party APIs your repos depend on, scanning code for usage and alerting on breaking changes. | **Monitor the third-party APIs your repositories depend on: detect API usage in code and alert on breaking changes from provider changelogs.** |

### Metadata consistency fixes (no visible text change)

| URL | Problem before | Fix after |
|---|---|---|
| `/` | `og:title` carried the old brand headline while meta title differed; `og:description` used the generic `SITE_DESCRIPTION` | OG title/description now reuse the same constants as meta tags |
| `/api-change-monitoring` | JSON-LD `WebPage.description` differed from meta description | Both read from `SEO_DESCRIPTION` |
| `/api-breaking-changes` | Metadata title "Detect Them Early", JSON-LD name "Detect Them Before Production", prop title a third variant | Single `SEO_TITLE` constant; JSON-LD name appends `· Breaklytix` to match rendered `<title>` |
| `/api-deprecation-monitoring` | JSON-LD description differed from meta description | Single `SEO_DESCRIPTION` constant |
| `/code-impact-analysis` | Prop description differed from meta description (worded differently) | Single `SEO_DESCRIPTION` constant |
| `/third-party-api-monitoring` | JSON-LD name "for Your Repositories" vs meta "for Your Code" | Single `SEO_TITLE` constant |

---

## 2. Pages whose metadata was intentionally left unchanged

Evidence: each title is unique and 46–59 chars; each description is unique and 111–154 chars; primary keyword or clear brand purpose present. Changing them would be churn without user benefit.

| URL | Title (unchanged) | Description length | Reason no change |
|---|---|---:|---|
| `/pricing` | API Monitoring Pricing & Plans · Breaklytix | 153 | Transactional keyword + unique plan description |
| `/providers` | Monitored API Providers and Changelogs · Breaklytix | 148 | Clear directory intent, provider examples present |
| `/docs` | API Monitoring Documentation and Guides · Breaklytix | 151 | Hub intent clear |
| `/about` | About Breaklytix and How It Works · Breaklytix | 147 | Brand intent |
| `/contact` | Contact Breaklytix Support and Sales · Breaklytix | 149 | Support/brand intent; content expanded instead |
| `/security` | Security, Encryption & Data Protection · Breaklytix | 153 | Trust intent clear |
| `/privacy` | Privacy Policy: What Data Breaklytix Stores · Breaklytix | 154 | Legal intent clear |
| `/terms` | Terms of Service for Breaklytix Accounts · Breaklytix | 153 | Legal intent clear |
| `/acceptable-use` | Acceptable Use and Platform Rules · Breaklytix | 155 | Legal intent clear |
| `/cookies` | Cookie Policy & Browser Storage · Breaklytix | 151 | Legal intent clear |
| `/docs/overview` | What Is Breaklytix? API Change Monitoring · Breaklytix | 150 | Brand + category intent (intentional overlap with docs guide) |
| `/docs/quickstart` | Quickstart: Connect GitHub in 5 Minutes · Breaklytix | 151 | Task-oriented long-tail |
| `/docs/breaking-api-changes` | What Counts as a Breaking API Change? · Breaklytix | 154 | Informational intent distinct from commercial landing |
| `/docs/sign-in` | Sign In with GitHub OAuth, No Passwords · Breaklytix | 154 | Support intent |
| `/docs/repository-scanner` | Repository Scanner: Find APIs in Your Code · Breaklytix | 154 | Product-doc intent |
| `/docs/providers` | How Provider Coverage and Detection Work · Breaklytix | 154 | Process-doc intent, distinct from `/providers` directory |
| `/docs/runtime-intelligence` | Runtime Intelligence: API Health Signals · Breaklytix | 154 | Feature-doc intent |
| `/docs/code-breaks` | Code Break Detection: Which Files Are Affected · Breaklytix | 154 | Distinct from `/code-impact-analysis` |
| `/docs/impact-overview` | Impact Engine: Blast Radius Before It Ships · Breaklytix | 154 | Distinct from `/code-impact-analysis` |
| `/docs/alerts` | Alert Lifecycle, Email and Slack Delivery · Breaklytix | 154 | Process-doc intent |
| `/docs/agency-mode` | Agency Mode for Client Repositories · Breaklytix | 154 | Feature-doc intent |
| `/docs/cli` | Developer CLI and Slack Integration · Breaklytix | 151 | Developer query intent |
| `/docs/settings` | Settings, Theme, API Keys and Security · Breaklytix | 155 | Support intent |
| `/docs/billing` | Plans, Trials and Billing Explained · Breaklytix | 154 | Billing-doc intent |
| `/docs/troubleshooting` | Troubleshooting Common Breaklytix Issues · Breaklytix | 154 | Support intent |
| `/docs/api-change-monitoring` | What Is API Change Monitoring? A Guide · Breaklytix | 153 | Informational intent distinct from commercial landing |
| `/docs/github-api-change-impact` | How API Changes Affect Your GitHub Repositories · Breaklytix | 154 | Informational intent |
| `/docs/stripe-changelog-example` | Reading Stripe's API Changelog: Example · Breaklytix | 152 | Provider-specific example |

---

## 3. Post-change validation

| Check | Result |
|---|---|
| Duplicate titles (34 pages) | 0 |
| Duplicate descriptions (34 pages) | 0 |
| Titles outside 30–70 chars | 0 |
| Descriptions outside 80–165 chars | 0 |
| H1 exactly one per page | 34/34 |
| JSON-LD `WebPage.name` vs rendered `<title>` | matching on all pages that expose a name |
| OG title vs meta title | matching on homepage and all 5 SEO pages |
| Canonical HTTPS + self-referencing | 34/34 |
