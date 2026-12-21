# Breaklytix Provider Inventory

**Date:** 2026-12-21 · **Method:** cross-referenced `frontend/lib/providers/registry.ts`, `backend/app/changelog/sources.py`, `backend/app/signatures.py`, `backend/app/health/dependencies.py`.

## Exact number: 44 supported API providers

All 44 are real integrations: each has code-detection signatures, a frontend registry entry, and an official changelog source. **0 are documentation-only** and **0 have no monitoring source.**

## Capability summary

| Capability | Fully covered | Partial | Not covered |
|---|---:|---:|---:|
| Provider integration (detection in code) | 44 | 0 | 0 |
| Changelog monitoring source configured | 44 | 0 | 0 |
| - machine-readable feed (RSS/JSON/GitHub releases) | 4 | - | - |
| - strict HTML parsing (limited) | 40 | - | - |
| API breaking-change detection (code signature + event matching) | 44 | 0 | 0 |
| SDK package mapping | 12 | - | 32 |
| - known latest major (version-mismatch verdicts) | 3 | - | 41 |

## Implementation tiers

- **Fully implemented (all four capabilities with a version verdict): 3** - Stripe, SendGrid, Supabase.
- **Partially implemented (integration + changelog + breaking detection + SDK package, latest unknown): 9** - Anthropic, OpenAI, Firebase, Vercel, Resend, Slack, Twilio, GitHub, Shopify.
- **Partially implemented (integration + changelog + breaking detection, no SDK mapping): 32**.
- **Planned / not implemented: 0** - there is no provider in the registry without an integration or a source.
- **Documentation-only: 0.**

> Note on a stale internal flag: `signatures.MONITORED_APIS` still lists 12 providers and labels the other 32 "planned". That contradicts the current registry (44 frontend entries marked supported, 44 backend changelog sources). The flag is only used for coverage counters (`monitored_api_count`, admin panels), not for scanning or matching, but those counters under-report. Recommend aligning it with `PROVIDER_SOURCES`.

## Per-provider detail

| # | Provider | Category | Integration | Changelog monitoring | Breaking-change detection | SDK / version mapping |
|---|---|---|---|---|---|---|
| 1 | Anthropic (`anthropic`) | ai | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Package only (npm:@anthropic-ai/sdk, pip:anthropic); latest major unknown |
| 2 | ElevenLabs (`elevenlabs`) | ai | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 3 | Google AI / Gemini (`googleai`) | ai | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 4 | Hugging Face (`huggingface`) | ai | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 5 | OpenAI (`openai`) | ai | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Package only (npm:openai, pip:openai); latest major unknown |
| 6 | Intercom (`intercom`) | analytics | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 7 | Mixpanel (`mixpanel`) | analytics | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 8 | PostHog (`posthog`) | analytics | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 9 | Segment (`segment`) | analytics | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 10 | AWS (`aws`) | cloud | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 11 | Cloudinary (`cloudinary`) | cloud | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 12 | DigitalOcean (`digitalocean`) | cloud | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 13 | Firebase (`firebase`) | cloud | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Package only (npm:firebase, pip:firebase-admin); latest major unknown |
| 14 | Vercel (`vercel`) | cloud | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Package only (npm:vercel, pip:vercel); latest major unknown |
| 15 | Discord (`discord`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 16 | Mailgun (`mailgun`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 17 | Postmark (`postmark`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 18 | Pusher (`pusher`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 19 | Resend (`resend`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Package only (npm:resend, pip:resend); latest major unknown |
| 20 | SendGrid (`sendgrid`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Yes (npm:@sendgrid/mail, pip:sendgrid); known major v8 |
| 21 | Slack (`slack`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Package only (npm:@slack/web-api, pip:slack-sdk); latest major unknown |
| 22 | Telegram (`telegram`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 23 | Twilio (`twilio`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Package only (gem:twilio-ruby, npm:twilio, pip:twilio); latest major unknown |
| 24 | Twitter (X) (`twitter`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 25 | WhatsApp (`whatsapp`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 26 | Zoom (`zoom`) | communication | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 27 | Airtable (`airtable`) | database | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 28 | MongoDB (`mongodb`) | database | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 29 | Redis (`redis`) | database | Yes - detection | Yes - GITHUB_RELEASES feed | Yes - detect + match | Not mapped |
| 30 | Supabase (`supabase`) | database | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Yes (npm:@supabase/supabase-js, pip:supabase); known major v2 |
| 31 | Algolia (`algolia`) | devtools | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 32 | Auth0 (`auth0`) | devtools | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 33 | Clerk (`clerk`) | devtools | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 34 | GitHub (`github`) | devtools | Yes - detection | Yes - RSS feed | Yes - detect + match | Package only (npm:@octokit/rest, pip:PyGithub); latest major unknown |
| 35 | Sentry (`sentry`) | devtools | Yes - detection | Yes - GITHUB_RELEASES feed | Yes - detect + match | Not mapped |
| 36 | YouTube (`youtube`) | media | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 37 | Mapbox (`mapbox`) | other | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 38 | Notion (`notion`) | other | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 39 | OpenWeather (`openweather`) | other | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 40 | SerpApi (`serpapi`) | other | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 41 | PayPal (`paypal`) | payment | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 42 | Plaid (`plaid`) | payment | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Not mapped |
| 43 | Shopify (`shopify`) | payment | Yes - detection | Yes - RSS feed | Yes - detect + match | Package only (gem:shopify_api, npm:@shopify/shopify-api, pip:shopifyapi); latest major unknown |
| 44 | Stripe (`stripe`) | payment | Yes - detection | Limited - strict HTML parse | Yes - detect + match | Yes (composer:stripe/stripe-php, gem:stripe, gomod:github.com/stripe/stripe-go, npm:stripe, pip:stripe); known major v18 |

## Notes

- **Integration** means detection signatures exist in both the frontend registry and the backend `API_SIGNATURES`; the scanner can identify usage in repositories.
- **Changelog monitoring** means an official source is configured in `PROVIDER_SOURCES`. HTML_STRICT sources are parsed with per-provider strict selectors and are honestly labelled "limited" (they can break when a provider redesigns its page); feed-based sources are more robust.
- **Breaking-change detection** combines code-side signatures with the event-to-detection matching engine. It reports "may affect" risks with confidence, never a guaranteed break.
- **SDK/version mapping** comes from `PROVIDER_PACKAGES`; a version verdict is only produced when `LATEST_MAJOR` has a curated value. Everything else is reported as "latest known version unknown" rather than guessed.
- No provider was counted from documentation alone.
