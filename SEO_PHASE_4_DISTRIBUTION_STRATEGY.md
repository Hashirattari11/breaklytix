# Breaklytix — Phase 4 Content Distribution Strategy

**Date:** 2026-12-04 · **Rule:** no spam, no mass-identical posts, no purchased backlinks, no cross-community copy-paste.

---

## 1. Principles

1. **One angle per article per channel.** Reframe for the audience; do not paste the same promotional blurb everywhere.
2. **Contribute first.** Answer related questions in communities without dropping links unless the link directly serves the discussion and local rules allow it.
3. **Own channels first.** Site blog → docs cross-links → newsletter → social. External communities only where the content is genuinely relevant.
4. **No fabricated social proof.** No fake testimonials, influencer mentions or manufactured engagement.

---

## 2. Per-article distribution angles

| Article | Unique angle | Primary channels | What to post (not identical) |
|---|---|---|---|
| `/blog/reading-api-changelogs` | "A 5-question triage sheet for changelog entries" | Dev.to, LinkedIn, relevant subreddits (rules permitting), GitHub Discussions in own repo | Share the five questions from the article as a standalone checklist; invite others' triage steps |
| `/blog/deprecation-vs-breaking-change` | "A one-screen decision table: act now vs plan migration" | LinkedIn, Dev.to, engineering newsletters | Post the comparison table as an image/text with the honest caveat about unannounced dates |
| `/blog/find-code-affected-by-api-change` | "The grep-first method before reaching for a tool" | Dev.to, Hashnode, Stack Overflow-style discussions (answer-only where allowed), GitHub Discussions | Share the three grep patterns and the 'no detected usage ≠ safe' rule |
| Planned: common integration failures | "Failure modes grouped by what changed, not by vendor" | Dev.to, newsletter | Short thread of documented failure categories |
| Planned: track provider changelogs | "A weekly 20-minute changelog habit" | LinkedIn, developer newsletters | Habit checklist; mention the 44-provider scope only as context |
| Planned: monitoring workflow | "From notice to verified fix: one end-to-end flow" | Newsletter, docs hub, community talk | Diagram-free step list; link the three seed articles as prerequisites |
| Planned: multi-repo dependencies | "Why a lockfile is not an API inventory" | LinkedIn, Dev.to | Concrete examples of endpoints/model IDs/env vars absent from manifests |

---

## 3. Channel-specific rules

| Channel | Rule |
|---|---|
| Dev.to / Hashnode | Publish adapted versions with a canonical link back to the site to avoid duplicate-content signals; disclose the product connection |
| Reddit / forums | Follow each community's self-promotion rules; answer the question first, link only when directly useful |
| GitHub Discussions | Use only in Breaklytix's own repo or where a maintainer invites resource sharing |
| LinkedIn | Lead with the developer problem, not the product; one CTA at the end |
| Newsletters | Pitch a genuine summary, not a link dump; avoid paid placements with no disclosure |
| Bing / Google | Submit sitemap via webmaster tools; request indexing for new articles — no ranking claims |

---

## 4. Distribution measurement

Track referral clicks per channel using UTM-tagged links in analytics (when configured). Do not invent reach/impression numbers. Compare against GSC organic clicks for the article URLs.

---

## 5. Explicitly prohibited

- Purchased backlinks or link exchanges.
- Mass-posting identical promotional text across communities.
- Fake accounts, fake upvotes or incentivised engagement.
- Scraping competitor articles and republishing them.
- Claiming a post "went viral" without data.
