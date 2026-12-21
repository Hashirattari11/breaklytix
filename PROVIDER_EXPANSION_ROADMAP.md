# Breaklytix — Provider Expansion Roadmap

**Date:** 2026-12-21 · **Mode:** planning only (Phase 1). No application source code changed.
**Basis:** verified evidence in `PROVIDER_RESEARCH_MATRIX.md` and `PROVIDER_PHASE1_RESEARCH_REPORT.md`.

---

## 1. Integration order

1. **Batch 1 (first 20 below)** — providers with a verified changelog and (mostly) verified SDKs. Proves the expanded pipeline at scale.
2. **Batch 2** — the remaining 26 providers with a verified changelog but unverified SDK.
3. **Batch 3** — providers with verified SDKs but an unverified changelog (e.g. Square).
4. **Batch 4+** — the 55 LOW-confidence providers, only after their changelog source is manually verified.
5. **Excluded** unless re-scoped: Zoom Phone (overlap).

## 2. First 20 recommended providers

| # | Provider | Verified source | Verified SDK |
|---|---|---|---|
| 1 | Cloudflare | developers.cloudflare.com/changelog | npm/pip `cloudflare` |
| 2 | GitLab | about.gitlab.com/releases | npm `@gitbeaker/rest`, pip `python-gitlab` |
| 3 | Okta | developer.okta.com/docs/release-notes | npm `@okta/okta-sdk-nodejs`, pip `okta` |
| 4 | WorkOS | workos.com/changelog | npm `@workos-inc/node`, pip `workos` |
| 5 | LaunchDarkly | launchdarkly.com/docs/home/releases | npm/pip LaunchDarkly server SDKs |
| 6 | Adyen | docs.adyen.com/release-notes | npm `@adyen/api-library`, pip `Adyen` |
| 7 | Paddle | developer.paddle.com/changelog | npm `@paddle/paddle-node-sdk` |
| 8 | HubSpot | developers.hubspot.com/changelog | npm `@hubspot/api-client`, pip `hubspot-api-client` |
| 9 | Sanity | sanity.io/changelog | npm `@sanity/client` |
| 10 | Snowflake | docs.snowflake.com/en/release-notes | npm `snowflake-sdk`, pip `snowflake-connector-python` |
| 11 | New Relic | docs.newrelic.com/docs/release-notes | npm/pip `newrelic` |
| 12 | Amazon Bedrock | AWS Bedrock doc history | npm `@aws-sdk/client-bedrock-runtime`, pip `boto3` |
| 13 | Google Vertex AI | cloud.google.com/vertex-ai/docs/release-notes | npm `@google-cloud/vertexai`, pip `google-cloud-aiplatform` |
| 14 | PagerDuty | developer.pagerduty.com/changelog | npm `@pagerduty/pdjs` |
| 15 | Twitch | dev.twitch.tv/docs/change-log | npm `@twurple/api` |
| 16 | Confluent | docs.confluent.io release notes | pip `confluent-kafka` |
| 17 | Razorpay | razorpay.com/docs/api/changelog | npm/pip `razorpay` |
| 18 | Google Cloud | cloud.google.com/release-notes | SDK not verified in this pass |
| 19 | Microsoft Azure | azure.microsoft.com/updates | SDK not verified in this pass |
| 20 | Linear | linear.app/changelog (product changelog caveat) | npm `@linear/sdk` |

## 3. Batch sizes

| Batch | Size | Gate |
|---|---:|---|
| 1 | 20 | Full backend suite green; every new source fetched once; parser fixture per HTML source |
| 2 | ≤ 10 | Same gates + no PARSER_ERROR after one day |
| 3+ | ≤ 10 | Same gates + monitor health matrix |

## 4. Dependencies

- Source registry entry (`changelog/sources.py`) **and** frontend registry entry with the same id.
- Detection signatures (`signatures.py`).
- SDK mapping only when registry-verified (`health/dependencies.py`).
- Parser fixtures and registry-consistency tests.
- No new infrastructure: `AdapterFactory` already builds adapters from the registry.

## 5. Risks

| Risk | Mitigation |
|---|---|
| HTML changelog layout changes | Strict parser raises `PARSER_ERROR`; fixture tests; health matrix |
| Provider blocks automated access | Official host allow-list; honest `ACCESS_BLOCKED`; never circumvent |
| Unverified SDK names | Only registry-verified names; otherwise "manual verification needed" |
| Wrong latest-major version | Add only when provider-level major is defensible |
| Duplicate/alias provider | Overlap column checked against all 44 existing ids |
| Excessive requests | Daily cadence, bounded workers, timeouts, transient-only retries |
| Thin pages | No provider page without verified data |

## 6. Quality gates (every batch)

1. 44 + N providers appear in all four registries (test enforced).
2. Every source is HTTPS on the provider's own host.
3. Every HTML source has fixtures: valid, no-date, no-block, out-of-window, duplicate.
4. Every feed source has fixtures: valid, malformed root, duplicate entries.
5. `MONITORED_APIS` count equals the source count; no planned leftovers for configured providers.
6. SDK mappings only with registry-verified names.
7. Full backend suite green; frontend `tsc` clean; `next build` exit 0.
8. Deploy only with authorization; then verify authenticated health counts.

## 7. Next step

Start Batch 1 with the 20 providers above. Each one needs: source fetch check, adapter entry, frontend registry entry, signature review, optional SDK mapping, and a parser fixture before merge.
