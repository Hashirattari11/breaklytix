# Breaklytix — Provider Expansion Roadmap

**Date:** 2026-12-21 · **Mode:** planning only (Phase 0). No implementation.

> This roadmap is deliberately provider-agnostic: the 100-provider expansion plan was not supplied, so batches cannot be named yet. It defines HOW to integrate them safely, based on the verified current architecture.

---

## 1. Recommended integration order

1. **Batch 0 (pilot): 3–5 providers, feed-based only** (RSS / GitHub releases / simple JSON). Lowest risk, proves the pipeline end-to-end.
2. **Batch 1: 5–10 providers with stable JSON or RSS sources.** Add SDK mappings only where verified.
3. **Batch 2+: HTML_STRICT providers in small groups (3–5)** with per-provider selectors and fixtures.
4. Providers with no reliable official source stay `NONE` and are never added just to grow the count.

## 2. Batch sizes

| Batch | Size | Gate |
|---|---:|---|
| Pilot | 3–5 | All 44 existing tests still pass; each new source fetched and parsed once manually |
| Regular | 5–10 | Parser fixtures for every new HTML source; coverage test count grows by the batch size |
| Max per deploy | 10 | Keeps a failed source attributable to one provider |

## 3. Dependencies

- Source registry entry (`changelog/sources.py`) **and** frontend registry entry with the same id.
- Detection signatures (`signatures.py`) and, only if verified, an SDK mapping (`health/dependencies.py`).
- Adapter generated automatically by `AdapterFactory` (no per-provider class needed).
- Tests: registry consistency, parser fixture, SDK shape, coverage counts.
- For dashboard counts: nothing extra (derived from sources).

## 4. Risks

| Risk | Mitigation |
|---|---|
| HTML page structure changes silently | Strict parser now raises `FetchError`; add fixture per provider; monitor `PARSER_ERROR` |
| Provider blocks automated access | Official host allow-list, honest `ACCESS_BLOCKED`, no circumvention |
| Wrong SDK package name | Verify in provider docs **and** package registry; never guess |
| Wrong latest-major version | Only add when a single provider-level major is defensible; otherwise "unknown" |
| Duplicate/alias provider | Overlap check against all existing ids and company families |
| Rate limits / excessive requests | Daily cadence, bounded workers, timeouts, no retries on 4xx |
| Thin/duplicate pages | Never create provider pages without verified data |

## 5. Quality gates (every batch)

1. 44 + N providers appear in all four registries (test enforced).
2. Every source is HTTPS on the provider's own host.
3. Every HTML source has a parser fixture: valid, no-date, no-block, out-of-window, duplicate.
4. Every feed source has fixtures: valid, malformed root, duplicate entries.
5. `MONITORED_APIS` count equals the source count; no `PLANNED` leftovers for configured providers.
6. SDK mappings only with registry-verified names.
7. Full backend suite green, frontend `tsc` clean, `next build` exit 0.
8. Deploy only with authorization; verify authenticated health counts afterwards.

## 6. What is needed to continue

Provide the 100-provider expansion plan (names or a document). Phase 1 can then fill `PROVIDER_RESEARCH_MATRIX.md` and name the first batch.
