# Breaklytix — 90-Day Editorial Calendar

**Date:** 2026-12-04 · **Start:** Week 1 of 2026-12 · **Cadence:** ~1 article/week, quality-gated (skip a week rather than publish filler).
**Status key:** ✅ implemented locally (reviewed seed article) · 📝 planned (not written) · 🔍 needs research before writing.

*Target keywords are intent labels — no search volume or difficulty is asserted.*

---

## Month 1 — Foundations (clusters A, B, C)

| Wk | Article | Target keyword | Secondary keywords | Intent | Audience | Cluster | Slug | Objective | Internal links | Product connection | Priority | Research needed |
|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | How to read an API changelog without missing impact ✅ | how to read API changelog | changelog triage, provider notice | Informational how-to | Developers | C | `/blog/reading-api-changelogs` | Turn an entry into a decision | `/docs/alerts`, `/api-change-monitoring`, related articles | Contextual CTA to API change monitoring | High | None (reviewed against docs) |
| 2 | API deprecation vs breaking change: when to act ✅ | deprecation vs breaking change | API versioning, migration timing | Informational comparison | Devs + leads | B | `/blog/deprecation-vs-breaking-change` | Decide urgency correctly | `/docs/code-breaks`, `/api-deprecation-monitoring` | CTA to deprecation monitoring | High | None (reviewed against docs) |
| 3 | How to find the code affected by an API change ✅ | find code affected by API change | call sites, affected files | Informational how-to | Developers | D | `/blog/find-code-affected-by-api-change` | Locate and verify call sites | `/docs/repository-scanner`, `/code-impact-analysis` | CTA to code impact analysis | High | None (reviewed against docs) |
| 4 | Common causes of API integration failures 📝🔍 | why API integrations break | schema change, auth change, version drift | Informational | Developers | A | `/blog/common-api-integration-failures` | Explain failure modes without invented stats | `/api-breaking-changes`, `/docs/breaking-api-changes` | One CTA to breaking-change page | Medium | Gather real categories from existing docs only |

## Month 2 — Depth (clusters B, C, E)

| Wk | Article | Target keyword | Secondary | Intent | Audience | Cluster | Slug | Objective | Internal links | Product connection | Priority | Research |
|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | What is API deprecation? 📝 | what is API deprecation | deprecated endpoint, sunset | Informational | Developers | B | `/blog/what-is-api-deprecation` | Plain-language definition + timeline | `/docs/code-breaks`, seed article #2 | CTA to deprecation monitoring | Medium | Confirm no overlap with landing FAQ |
| 6 | How to manage deprecated API endpoints 📝🔍 | manage deprecated endpoints | migration plan, deadline | Informational how-to | Tech leads | B | `/blog/manage-deprecated-endpoints` | Migration workflow | Seed #2, `/docs/alerts` | CTA to monitoring workflow | Medium | Verify documented alert/deadline behaviour |
| 7 | How to track API provider changelogs 📝 | track API provider changelogs | changelog monitoring, official sources | Informational how-to | Developers | C | `/blog/track-api-provider-changelogs` | Build a repeatable changelog habit | Seed #1, `/providers`, `/docs/providers` | CTA to providers + monitoring | High | Check provider count (44) and sources |
| 8 | Risks of depending on external APIs 📝🔍 | third-party API dependency risk | vendor changes, lockfile blind spot | Informational | Architects | C | `/blog/external-api-dependency-risks` | Explain documented failure modes | `/docs/repository-scanner`, `/third-party-api-monitoring` | Soft CTA only | Low | Avoid fear claims / invented data |

## Month 3 — Authority (clusters D, E)

| Wk | Article | Target keyword | Secondary | Intent | Audience | Cluster | Slug | Objective | Internal links | Product connection | Priority | Research |
|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | Managing API dependencies across repositories 📝🔍 | API dependencies across repos | multi-repo scanning, agency | Informational | Leads/agencies | D | `/blog/api-dependencies-across-repos` | Multi-repo inventory approach | `/docs/agency-mode`, seed #3 | CTA to code impact analysis | Medium | Verify agency/invite facts |
| 10 | Building an API change monitoring workflow 📝 | API change monitoring workflow | triage, alerts, verification | Informational how-to | Teams | E | `/blog/api-change-monitoring-workflow` | End-to-end workflow (hub article) | Seeds #1–3, `/docs/alerts`, `/docs/impact-overview` | CTA to homepage instant scan | High | Review all 3 seeds for consistency |
| 11 | API change management for engineering teams 📝🔍 | API change management | ownership, review gates | Informational | Managers | E | `/blog/api-change-management-teams` | Process, not tool pitch | Seed #10, `/docs/impact-overview`, `/pricing` | CTA to pricing | Medium | No invented team data |
| 12 | API compatibility testing: what it does and does not catch 📝🔍 | API compatibility testing | spec diff, runtime behaviour | Informational | Developers | E | `/blog/api-compatibility-testing` | Honest boundaries of testing | `/docs/breaking-api-changes`, `/docs/runtime-intelligence` | Soft CTA | Low | Distinguish from non-Breaklytix spec tools; no feature claim |

---

## Publishing rules

- Maximum one article per week; skip if fact review is incomplete.
- Every planned article passes the checklist in `SEO_PHASE_4_CONTENT_GUIDELINES.md` before it enters `lib/blog.ts`.
- Add a new category only when at least two reviewed articles belong to it.
- Re-check the topical map before writing to avoid cannibalizing a landing page or doc.
- Dates in `lib/blog.ts` must be the real publication/edit dates; no `new Date()`.

---

## Review checkpoint (end of 90 days)

Compare real GSC data (`SEO_PHASE_4_MEASUREMENT_PLAN.md`) against this calendar: which articles earned impressions/clicks, which converted to instant scans or sign-ups, and which topics should be expanded vs dropped. No ranking claims without data.
