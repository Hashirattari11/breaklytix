# Breaklytix — Phase 4 Topical Authority Map

**Date:** 2026-12-04
**Rule:** each topic has one owner. Existing landing pages keep commercial intent; docs keep reference intent; blog articles take the educational "how / why / when" intent. No duplicate pages.

---

## Hub

`/` (brand + product) → `/blog` (educational hub) → 5 category hubs → articles.

## Cluster A — API Breaking Changes

| Topic | Intent | Owner | Status | Notes |
|---|---|---|---|---|
| What Are API Breaking Changes? | Informational | `/docs/breaking-api-changes` | **Exists** | Keep as the "what counts as" reference |
| How to Detect Breaking API Changes | Commercial | `/api-breaking-changes` | **Exists** | Landing page owns "detect" intent |
| A practical triage workflow for changelog entries | Informational how-to | `/blog/reading-api-changelogs` | **Published locally** | Seed article; avoids "detect" commercial phrase in title |
| Common Causes of API Integration Failures | Informational | Planned article | Idea | Must be provider-agnostic, no invented stats |
| How to Prepare for API Version Changes | Informational | Planned article | Idea | Overlaps deprecation cluster — assign to B if written |
| How to Prevent Unexpected API Breaking Changes | Informational/commercial | Covered by `/api-breaking-changes` + blog | **Do not create duplicate** | Use existing pages |

## Cluster B — API Deprecation Monitoring

| Topic | Intent | Owner | Status | Notes |
|---|---|---|---|---|
| What Is API Deprecation? | Informational | Planned article | Idea | Distinct from short FAQ on landing |
| How to Monitor API Deprecation Notices | Commercial | `/api-deprecation-monitoring` | **Exists** | Landing owns "monitor" |
| API Deprecation vs API Breaking Changes | Informational comparison | `/blog/deprecation-vs-breaking-change` | **Published locally** | Seed article |
| How to Manage Deprecated API Endpoints | Informational how-to | Planned article | Idea | Must avoid repeating the comparison article |
| API Migration Planning for Developers | Informational | Planned article | Idea | Grounded in documented file/line workflow |

## Cluster C — Third-Party API Monitoring

| Topic | Intent | Owner | Status | Notes |
|---|---|---|---|---|
| What Is Third-Party API Monitoring? | Commercial + informational split | `/third-party-api-monitoring` (commercial) + `/docs/api-change-monitoring` (informational) | **Exists** | Do not add a "what is" article |
| How to Monitor External API Dependencies | Commercial | `/third-party-api-monitoring` | **Exists** | Landing owns it |
| How to Track API Provider Changelogs | Informational how-to | `/blog/reading-api-changelogs` | **Published locally** | Seed article |
| Managing Changes in External API Providers | Informational | Planned article | Idea | Needs a unique angle: multi-provider cadence |
| Risks of Depending on External APIs | Informational | Planned article | Idea | No fear-based claims; stick to documented failure modes |

## Cluster D — Code Impact Analysis

| Topic | Intent | Owner | Status | Notes |
|---|---|---|---|---|
| What Is Code Impact Analysis? | Commercial | `/code-impact-analysis` | **Exists** | Landing owns "what it means" commercially |
| How API Changes Affect Application Code | Informational | `/docs/github-api-change-impact` | **Exists** | Doc owns it |
| How to Identify Affected Files After API Changes | Informational how-to | `/blog/find-code-affected-by-api-change` | **Published locally** | Seed article |
| Managing API Dependencies Across Repositories | Informational | Planned article | Idea | Tie to agency mode + multi-repo docs |
| Reducing Unexpected Code Compatibility Issues | Informational | Planned article | Idea | Must not duplicate the triage article |

## Cluster E — API Change Management

| Topic | Intent | Owner | Status | Notes |
|---|---|---|---|---|
| API Versioning Best Practices | Informational | Planned article | Idea | Generic editorial; needs genuine developer value, no product claims |
| API Compatibility Testing | Informational | Planned article | Idea | Distinguish from spec-diff tools (not a Breaklytix feature claim) |
| API Change Management for Engineering Teams | Informational/commercial | Planned article | Idea | Connects to `/docs/alerts`, `/docs/impact-overview` |
| Building an API Change Monitoring Workflow | Informational how-to | Planned article | Idea | Strong internal-link hub candidate |
| Managing API Changes Across Multiple Projects | Informational | Planned article | Idea | Unique agency/multi-repo angle |

---

## Category ↔ cluster mapping in blog architecture

| Category slug | Label | Cluster |
|---|---|---|
| `monitoring` | API monitoring | C (+ A triage article) |
| `deprecations` | API deprecation | B |
| `code-impact` | Code impact | D |

Cluster E has no published articles yet; a category will be added only when at least two reviewed articles exist (avoids empty thin category pages).

---

## Cannibalization guardrails

1. Never use "detect" in a blog title for a topic owned by a commercial landing page.
2. Blog how-tos use "how to / workflow / when to act"; docs use "what is / how it works / settings"; landing pages use "for your codebase / monitoring / analysis".
3. Before writing a planned article, check the live sitemap and this map; if an existing page already satisfies the intent, improve that page instead.
4. No provider-specific thin pages unless data can be verified and maintained (see programmatic SEO analysis).
