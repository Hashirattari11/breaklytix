# Breaklytix — Phase 4 Content Quality & Accuracy Guidelines

**Date:** 2026-12-04 · Applies to every article entering `frontend/lib/blog.ts`.

---

## 1. Quality standard (no arbitrary word counts)

Every article must:
1. Address a real developer problem found in existing docs or observed SERP discussion.
2. State one clear search intent and one primary keyword in the calendar.
3. Give actionable steps, not a generic overview.
4. Use accurate technical terms; define them once when needed.
5. Include a worked example or concrete list where helpful (the changelog article lists the questions to write down; the code-impact article shows grep examples).
6. Use `h2`/`h3` that describe their actual section.
7. Avoid repeated paragraphs, keyword stuffing and filler transitions.
8. Be genuinely useful without mentioning Breaklytix — product appears once in a contextual CTA.
9. Be factually reviewed against code/docs before it is added to the registry.
10. Have a length appropriate to the topic — the three seed articles are ~539–623 words, not padded to hit a number.

---

## 2. Technical accuracy checklist (Task 6)

Before writing about a capability, verify it in the codebase or documentation:

| Claim | Verified source |
|---|---|
| 44 providers monitored | `frontend/lib/providers/registry.ts` (44 entries) |
| Official provider changelogs fetched daily | `/docs/providers`, `/docs/alerts` |
| GitHub repo scanning with file/line output | `/docs/repository-scanner`, `/docs/code-breaks` |
| Breaking/deprecation classification and matching | `/api-breaking-changes`, `/api-deprecation-monitoring`, `/docs/providers` |
| Alerts in dashboard + email | `/docs/alerts` (5/day cap; Slack notification-only) |
| Mechanical fixes as reviewable PRs | `backend/app/routers/fixes.py`, `app/engine/fixer/pr.py`, `AUTO_CREATE_PR` |
| Instant public repo scan without account | `components/InstantScanBox.tsx`, `/scan/[id]` |
| Agency invites / scoped access | `/docs/agency-mode` |

**Never** describe planned functionality as existing; never claim guaranteed detection, auto-merge, uptime monitoring or a security-audit capability. **Never** fabricate customers, screenshots, statistics or testimonials.

---

## 3. E-E-A-T implementation (Task 11)

| Signal | How it is handled |
|---|---|
| Authorship | `Breaklytix Engineering` (organization author) — honest, no invented human credentials |
| Experience | Articles describe methods grounded in the product's own documented workflows |
| Expertise | Technical terms used precisely; references link to official provider docs and internal docs |
| Authoritativeness | Article JSON-LD names Organization as author/publisher and links to the canonical site |
| Trust | Transparent capability boundaries ("static analysis cannot see runtime-only behaviour"), real dates, no fake reviews |

Editorial review is recorded in `SEO_PHASE_4_VERIFICATION.md`; not delegated to an automated publisher.

---

## 4. Article structure template

```
H1  = one clear educational title (commercial intent stays on landing pages)
intro paragraph = the problem + what the reader will be able to do
H2  = first concrete step
H2/H3 = additional steps, each with a short actionable paragraph or list
callout = an honest limitation or caution
H2  = "Product connection" (one contextual CTA, not sales copy)
Related articles = 2 links with descriptive titles
```

---

## 5. Avoid list

- No "In today's fast-paced world" openers.
- No invented numbers ("teams save 40 hours" style claims).
- No provider-specific "X just broke Y" stories without an official source.
- No repeated headings across articles (each H2 describes unique content).
- No keyword stuffing in title, ALT, slug or body.
- No doorway pages or near-duplicate provider pages.
- No copying competitor articles — SERP observation is for topic validation only.

---

## 6. Pre-publication gate

An article may enter the registry only when:
1. The topical map confirms no existing page owns the intent.
2. Fact check against code/docs is complete.
3. Metadata (title ≤70, description 80–165), canonical, dates and schema are set in the registry.
4. Internal links and one product CTA are in place.
5. It is reviewed by a human owner, then deployed only with explicit authorization.

The three seed articles passed steps 1–4 locally; step 5 (owner review + deploy) remains.
