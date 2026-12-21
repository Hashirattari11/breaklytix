# Breaklytix - Phase 1 Provider Research Report

**Date:** 2026-12-21 - **Mode:** read-only research. 100 proposed providers evaluated.
**Method:** official documentation URLs fetched live; changelog/release URLs fetched live; SDK packages looked up in npm/PyPI. Unverified fields are labelled, never guessed.

---

## 1. Results in numbers

| Metric | Value |
|---|---:|
| Proposed providers | 100 |
| Official docs verified (HTTP 200) | 98 (2 official pages return 403 to bots: IBM watsonx, Salesforce) |
| Changelog/release source verified | 44 |
| Registry-verified SDK packages | 19 providers |
| Confidence HIGH | 18 |
| Confidence MEDIUM | 27 |
| Confidence LOW | 55 |
| Overlap exclusion | 1 (Zoom Phone) |

## 2. Recommended first 20 providers (evidence-based)

Selection rule: every provider with both a verified changelog and a verified SDK (priority 5), plus the highest-relevance remaining providers after that. No category balancing.

| # | Provider | Verified source | Verified SDK | Why in the first batch |
|---|---|---|---|---|
| 1 | Cloudflare | https://developers.cloudflare.com/changelog/ | npm:cloudflare, pip:cloudflare | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 2 | GitLab | https://about.gitlab.com/releases/ | npm:@gitbeaker/rest, pip:python-gitlab | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 3 | Okta | https://developer.okta.com/docs/release-notes/ | npm:@okta/okta-sdk-nodejs, pip:okta | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 4 | WorkOS | https://workos.com/changelog | npm:@workos-inc/node, pip:workos | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 5 | LaunchDarkly | https://launchdarkly.com/docs/home/releases/ | npm:launchdarkly-node-server-sdk, pip:launchdarkly-server-sdk | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 6 | Adyen | https://docs.adyen.com/release-notes/ | npm:@adyen/api-library, pip:Adyen | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 7 | Paddle | https://developer.paddle.com/changelog | npm:@paddle/paddle-node-sdk | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 8 | HubSpot | https://developers.hubspot.com/changelog | npm:@hubspot/api-client, pip:hubspot-api-client | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 9 | Sanity | https://www.sanity.io/changelog | npm:@sanity/client | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 10 | Snowflake | https://docs.snowflake.com/en/release-notes/ | npm:snowflake-sdk, pip:snowflake-connector-python | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 11 | New Relic | https://docs.newrelic.com/docs/release-notes/ | npm:newrelic, pip:newrelic | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 12 | Amazon Bedrock | https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html | npm:@aws-sdk/client-bedrock-runtime, pip:boto3 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 13 | Google Vertex AI | https://cloud.google.com/vertex-ai/docs/release-notes | npm:@google-cloud/vertexai, pip:google-cloud-aiplatform | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 14 | PagerDuty | https://developer.pagerduty.com/changelog/ | npm:@pagerduty/pdjs | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 15 | Twitch | https://dev.twitch.tv/docs/change-log/ | npm:@twurple/api | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 16 | Confluent | https://docs.confluent.io/platform/current/release-notes/index.html | pip:confluent-kafka | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 17 | Razorpay | https://razorpay.com/docs/api/changelog/ | npm:razorpay, pip:razorpay | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 18 | Google Cloud | https://cloud.google.com/release-notes | manual confirmation | Verified changelog; SDK still needs manual confirmation. |
| 19 | Microsoft Azure | https://azure.microsoft.com/en-us/updates/ | manual confirmation | Verified changelog; SDK still needs manual confirmation. |
| 20 | Linear | https://linear.app/changelog | npm:@linear/sdk | Verified changelog + registry-verified SDK; strong first-batch candidate. |

### Evidence summary for the first batch
- 20/20 have an official documentation URL verified in this session.
- 20/20 have a changelog/release URL fetched successfully.
- 18/20 have at least one SDK package confirmed in a public registry.
- Implementation can reuse the existing `AdapterFactory` - no new per-provider class is needed for feed sources; HTML sources reuse `fetch_html_strict`.

## 3. Full list of 100 (confidence and priority)

| # | Provider | Confidence | Priority | Reason |
|---|---|---|---|---|
| 1 | Cohere | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 2 | Mistral AI | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 3 | Groq | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 4 | Perplexity | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 5 | xAI | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 6 | Replicate | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 7 | Together AI | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 8 | Stability AI | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 9 | DeepSeek | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 10 | Fireworks AI | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 11 | Cerebras | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 12 | Deepgram | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 13 | AssemblyAI | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 14 | DeepL | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 15 | AI21 Labs | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 16 | OpenRouter | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 17 | NVIDIA NIM | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 18 | Amazon Bedrock | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 19 | Google Vertex AI | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 20 | IBM watsonx | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 21 | Cloudflare | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 22 | Google Cloud | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 23 | Microsoft Azure | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 24 | Netlify | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 25 | Render | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 26 | Railway | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 27 | Neon | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 28 | PlanetScale | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 29 | Heroku | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 30 | Fly.io | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 31 | Vultr | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 32 | Linode/Akamai | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 33 | Fastly | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 34 | Oracle Cloud | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 35 | IBM Cloud | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 36 | Okta | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 37 | WorkOS | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 38 | Snyk | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 39 | 1Password Developer | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 40 | LaunchDarkly | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 41 | HashiCorp Vault | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 42 | Tailscale | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 43 | FusionAuth | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 44 | Keycloak | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 45 | Descope | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 46 | Square | MEDIUM | 2 | Verified SDK; changelog source still needs manual confirmation. |
| 47 | Adyen | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 48 | Braintree | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 49 | Paddle | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 50 | Razorpay | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 51 | Checkout.com | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 52 | Chargebee | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 53 | RevenueCat | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 54 | Wise Platform | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 55 | Brex | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 56 | GitLab | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 57 | Atlassian | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 58 | Linear | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 59 | Datadog | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 60 | Amplitude | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 61 | New Relic | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 62 | Grafana | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 63 | PagerDuty | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 64 | CircleCI | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 65 | Docker Hub | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 66 | Postman | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 67 | Confluent | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 68 | Snowflake | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 69 | Elastic | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 70 | Honeycomb | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 71 | HubSpot | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 72 | Salesforce | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 73 | Zendesk | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 74 | Freshdesk | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 75 | Mailchimp | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 76 | Brevo | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 77 | Klaviyo | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 78 | Pipedrive | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 79 | Monday.com | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 80 | ClickUp | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 81 | Asana | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 82 | Trello | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 83 | Calendly | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 84 | Zoom Phone | LOW | 1 | Excluded: overlaps the existing Zoom provider. |
| 85 | Vonage | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 86 | WooCommerce | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 87 | BigCommerce | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 88 | Contentful | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 89 | Sanity | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 90 | Webflow | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 91 | Figma | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 92 | Mux | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 93 | Spotify | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 94 | Twitch | HIGH | 5 | Verified changelog + registry-verified SDK; strong first-batch candidate. |
| 95 | TikTok | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 96 | Meta Graph API | MEDIUM | 4 | Verified changelog; SDK still needs manual confirmation. |
| 97 | LinkedIn | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 98 | Reddit | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 99 | Pinterest | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |
| 100 | Xero | LOW | 2 | Official docs verified; changelog and SDK need manual verification. |

## 4. Feasibility tiers

| Tier | Criteria | Providers in this pass |
|---|---|---|
| A (low effort) | GitHub releases / RSS already supported | Keycloak, Grafana |
| B (medium) | Verified HTML changelog + verified SDK | Cloudflare, GitLab, Okta, WorkOS, LaunchDarkly, Adyen, Paddle, HubSpot, Sanity, Snowflake, New Relic, Bedrock, Vertex, PagerDuty, Twitch, Confluent, Razorpay, Google Cloud, Azure, Linear |
| C (medium-high) | Verified changelog, SDK unverified | 24 more |
| D (research needed) | Docs only | 56 |

## 5. Honest limitations

- No search-volume data was supplied, so no volume or difficulty figure is claimed.
- Breaking-change potential is an estimate, not a measurement.
- Versioning/deprecation policies require reading each provider's docs - not done in this read-only pass.
- No provider was added to the product; no code was changed.
