# Breaklytix — Provider Research Matrix

**Date:** 2026-12-21 · **Mode:** read-only research.

---

## ⚠️ Blocker: the 100-provider expansion plan was not supplied

The task references "the proposed 100 additional providers from the expansion plan", but no such document exists in this workspace. I searched:

| Location | Result |
|---|---|
| `D:\autofix` (all files, incl. untracked docs) | No expansion plan; no file matching `*EXPANSION*` |
| `D:\autofix` markdown content for "100 providers" / "provider expansion" | 0 matches |
| `C:\Users\Zs\Downloads` (files matching provider/expansion/breaklytix) | Only SEMrush/Sage reports and the Features & User Acquisition PDF (already implemented) |
| `C:\Users\Zs\AppData\Local\Temp\opencode\uploads` | Only `image.png` (GSC screenshot) |

I will not invent 100 provider names, changelog URLs or SDK package names. **Send the expansion plan (or paste the provider list) and this matrix can be filled.** Everything below is ready for that input.

---

## 1. Matrix template (per proposed provider)

| Field | Rule |
|---|---|
| Provider name / id | Must match the frontend registry naming convention (lowercase id). |
| Official API documentation | Only the provider's own domain; no third-party mirrors. |
| Official changelog / release source | Verified URL + how it was verified (fetched and parsed?). |
| Source format | `RSS` / `JSON` / `GITHUB_RELEASES` / `HTML_STRICT` / `NONE`. |
| Official SDKs | Package name per ecosystem, verified in the provider's docs **and** in the registry (npm/PyPI/RubyGems/Packagist/Go proxy). |
| Breaking-change detectability | Whether the changelog exposes structured change data, or only prose. Honest `unknown` allowed. |
| Implementation complexity | Low (feed) / Medium (strict HTML or JSON) / High (no stable source or auth needed). |
| Overlap with existing providers | Duplicate id, same company family, or API superset of an existing provider. |

## 2. Feasibility tiers grounded in the current architecture

| Tier | Source format | What already exists | Effort per provider |
|---|---|---|---|
| A | RSS / GitHub releases | `fetch_rss_strict`, `fetch_github_releases`, adapter factory | Low |
| B | JSON API | `_get` + `resp.json()` in a small adapter; no generic fallback allowed | Medium |
| C | HTML_STRICT | `fetch_html_strict` with per-provider selectors + guards; failure detection | Medium–High |
| D | No reliable public source | Marked `NONE`; produces no events | Not implementable honestly |

## 3. Existing reference set (44 providers)

Their verified source formats are in `PROVIDER_EXPANSION_BASELINE.md` §3. Overlap checks must compare against all 44 ids before adding anything.

## 4. Quality rules for filling this matrix

1. Never add a provider without a fetched-and-parsed official source.
2. Never add an SDK package that is not confirmed in both the provider docs and a package registry.
3. Mark unverifiable rows `requires manual verification`, not "supported".
4. No near-duplicate provider pages or aliases of the same API.

**Status:** blocked on the expansion plan. No provider was added or invented.
