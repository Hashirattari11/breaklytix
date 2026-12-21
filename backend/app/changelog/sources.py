"""Provider source registry — ALL 44 monitored providers with official sources.

Purpose: single source of truth for provider monitoring. Every provider has:
  * an official changelog/release-notes URL,
  * a source kind describing HOW we monitor it:
      - RSS              -> official RSS/Atom feed (machine-readable)
      - JSON             -> official JSON API/endpoint
      - GITHUB_RELEASES  -> official GitHub Releases API (owner/repo)
      - HTML_STRICT      -> official HTML page, parsed with STRICT per-provider
                            selectors + date parsing + lookback window. Never
                            generic text-div scraping.
      - NONE             -> no reliable official source -> marked
                            SOURCE_UNAVAILABLE, produces NO events.

No-fabrication rule: an entry is only stored when ALL of the following come
from the official source: external_id (feed entry id / release id / URL),
title, permalink, and published date. Anything less is dropped with a reason.

Provider ids MUST match the frontend registry (frontend/lib/providers/registry.ts).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

# ---------------------------------------------------------------------------
# Source kinds (how we obtain changes for a provider)
# ---------------------------------------------------------------------------
RSS = "RSS"
JSON = "JSON"
GITHUB_RELEASES = "GITHUB_RELEASES"
HTML_STRICT = "HTML_STRICT"
NONE = "NONE"

SOURCE_KINDS = (RSS, JSON, GITHUB_RELEASES, HTML_STRICT, NONE)

# Runtime monitoring status values (mirrors provider_monitoring_status.status)
STATUS_ACTIVE = "ACTIVE"
STATUS_LIMITED = "LIMITED"
STATUS_SOURCE_UNAVAILABLE = "SOURCE_UNAVAILABLE"
STATUS_ERROR = "ERROR"
# Truthful outcome statuses — the scheduler classifies the ACTUAL fetch result
# (what the monitor really observed), never an optimistic default.
STATUS_TIMED_OUT = "TIMED_OUT"
STATUS_SOURCE_NOT_FOUND = "SOURCE_NOT_FOUND"
STATUS_ACCESS_BLOCKED = "ACCESS_BLOCKED"
STATUS_RATE_LIMITED = "RATE_LIMITED"
STATUS_PARSER_ERROR = "PARSER_ERROR"
STATUS_TEMPORARILY_UNAVAILABLE = "TEMPORARILY_UNAVAILABLE"
# A provider whose source is configured but which has NEVER been fetched.
# Configuration alone is not evidence of health.
STATUS_NOT_VERIFIED = "NOT_VERIFIED"
MONITORING_STATUSES = (
    STATUS_ACTIVE, STATUS_LIMITED, STATUS_SOURCE_UNAVAILABLE, STATUS_ERROR,
    STATUS_TIMED_OUT, STATUS_SOURCE_NOT_FOUND, STATUS_ACCESS_BLOCKED,
    STATUS_RATE_LIMITED, STATUS_PARSER_ERROR, STATUS_TEMPORARILY_UNAVAILABLE,
    STATUS_NOT_VERIFIED,
)


@dataclass(frozen=True)
class ProviderSource:
    provider_id: str
    display_name: str
    category: str
    source_kind: str                      # RSS | JSON | GITHUB_RELEASES | HTML_STRICT | NONE
    changelog_url: str                    # official human changelog/release-notes page
    feed_url: Optional[str] = None        # machine-readable feed/API URL (RSS/JSON/GITHUB_RELEASES)
    lookback_days: int = 60               # never report entries older than this
    max_entries: int = 50                 # per-provider cap per fetch
    polling: str = "daily"                # cadence hint
    # HTML_STRICT only: container selector relative to the entry document.
    # Each adapter still defines its own strict extraction; these are hints.
    entry_selector: Optional[str] = None
    # When True, the official page is JavaScript-rendered and must be fetched
    # with headless Chromium (Playwright) instead of plain HTTP.
    use_playwright: bool = False
    notes: str = ""

    @property
    def default_status(self) -> str:
        """The status a healthy fetch implies for this source kind."""
        if self.source_kind == NONE:
            return STATUS_SOURCE_UNAVAILABLE
        if self.source_kind in (RSS, JSON, GITHUB_RELEASES):
            return STATUS_ACTIVE
        return STATUS_LIMITED

    @property
    def host(self) -> str:
        """Official host for this provider's sources (SSRF allowlist)."""
        from urllib.parse import urlparse
        parsed = urlparse(self.changelog_url)
        return parsed.hostname or ""


# ---------------------------------------------------------------------------
# The 44-provider registry (ids align with frontend/lib/providers/registry.ts)
# ---------------------------------------------------------------------------
PROVIDER_SOURCES: tuple[ProviderSource, ...] = (
    # -- payment -------------------------------------------------------------
    ProviderSource("stripe", "Stripe", "payment", HTML_STRICT,
                   "https://docs.stripe.com/changelog",
                   entry_selector="article"),
    ProviderSource("shopify", "Shopify", "payment", RSS,
                   "https://shopify.dev/changelog",
                   feed_url="https://shopify.dev/changelog/feed.xml",
                   entry_selector="article"),
    ProviderSource("paypal", "PayPal", "payment", HTML_STRICT,
                   "https://developer.paypal.com/api/rest/",
                   entry_selector="article, .release-note"),
    ProviderSource("plaid", "Plaid", "payment", HTML_STRICT,
                   "https://plaid.com/docs/changelog/",
                   entry_selector="article, .changelog-entry"),
    # -- communication --------------------------------------------------------
    ProviderSource("twilio", "Twilio", "communication", HTML_STRICT,
                   "https://www.twilio.com/en-us/changelog",
                   entry_selector="article, .changelog-entry"),
    ProviderSource("sendgrid", "SendGrid", "communication", HTML_STRICT,
                   "https://www.twilio.com/docs/sendgrid",
                   entry_selector="article, .changelog-entry"),
    ProviderSource("resend", "Resend", "communication", HTML_STRICT,
                   "https://resend.com/changelog",
                   entry_selector="article, [class*=changelog-item]"),
    ProviderSource("slack", "Slack", "communication", HTML_STRICT,
                   "https://api.slack.com/changelog",
                   entry_selector="article, .changelog-entry"),
    ProviderSource("discord", "Discord", "communication", HTML_STRICT,
                   "https://discord.com/developers/docs/change-log",
                   entry_selector="article, .change-log-entry, div.update"),
    ProviderSource("telegram", "Telegram", "communication", HTML_STRICT,
                   "https://core.telegram.org/bots/api",
                   entry_selector=".recent-changes, .dev_page_block"),
    ProviderSource("whatsapp", "WhatsApp", "communication", HTML_STRICT,
                   "https://developers.facebook.com/docs/whatsapp/changelog",
                   entry_selector="div._8agx",
                   use_playwright=True),
    ProviderSource("twitter", "Twitter (X)", "communication", RSS,
                   "https://docs.x.com/changelog",
                   feed_url="https://docs.x.com/changelog/rss.xml",
                   lookback_days=365, max_entries=40,
                   notes="Official X developer docs changelog RSS."),
    ProviderSource("zoom", "Zoom", "communication", HTML_STRICT,
                   "https://developers.zoom.us/changelog",
                   entry_selector="article, .changelog-entry"),
    ProviderSource("pusher", "Pusher", "communication", HTML_STRICT,
                   "https://pusher.com/docs/",
                   entry_selector="article, .changelog-entry",
                   use_playwright=True),
    ProviderSource("postmark", "Postmark", "communication", RSS,
                   "https://postmarkapp.com/updates",
                   feed_url="https://postmarkapp.com/updates/feed.atom",
                   lookback_days=365, max_entries=40,
                   notes="Official Postmark updates Atom feed (service/product updates)."),
    ProviderSource("mailgun", "Mailgun", "communication", HTML_STRICT,
                   "https://www.mailgun.com/blog/",
                   entry_selector="article, .changelog-entry"),
    # -- cloud ---------------------------------------------------------------
    ProviderSource("aws", "AWS", "cloud", RSS,
                   "https://aws.amazon.com/releasenotes/",
                   feed_url="https://aws.amazon.com/about-aws/whats-new/recent/feed/"),
    ProviderSource("vercel", "Vercel", "cloud", RSS,
                   "https://vercel.com/changelog",
                   feed_url="https://vercel.com/atom"),
    ProviderSource("cloudinary", "Cloudinary", "cloud", HTML_STRICT,
                   "https://cloudinary.com/documentation/",
                   entry_selector="article, .changelog-entry",
                   use_playwright=True),
    ProviderSource("firebase", "Firebase", "cloud", HTML_STRICT,
                   "https://firebase.google.com/support/releases",
                   entry_selector="main .devsite-article-body tr, article"),
    ProviderSource("digitalocean", "DigitalOcean", "cloud", HTML_STRICT,
                   "https://docs.digitalocean.com/release-notes/",
                   entry_selector="article, .release-note"),
    # -- ai ------------------------------------------------------------------
    ProviderSource("openai", "OpenAI", "ai", HTML_STRICT,
                   "https://platform.openai.com/docs/changelog",
                   entry_selector="article, .changelog-entry"),
    ProviderSource("anthropic", "Anthropic", "ai", RSS,
                   "https://platform.claude.com/docs/en/release-notes/overview",
                   feed_url="https://platform.claude.com/docs/en/release-notes/feed.xml",
                   lookback_days=90, max_entries=40,
                   notes="Official Claude Platform release notes RSS feed."),
    ProviderSource("googleai", "Google AI / Gemini", "ai", HTML_STRICT,
                   "https://ai.google.dev/gemini-api/docs/changelog",
                   entry_selector="article, .changelog-entry",
                   use_playwright=True),
    ProviderSource("huggingface", "Hugging Face", "ai", HTML_STRICT,
                   "https://huggingface.co/changelog",
                   entry_selector="article, .changelog-entry"),
    ProviderSource("elevenlabs", "ElevenLabs", "ai", HTML_STRICT,
                   "https://elevenlabs.io/docs/changelog",
                   entry_selector="article, .changelog-entry"),
    # -- analytics ------------------------------------------------------------
    ProviderSource("posthog", "PostHog", "analytics", HTML_STRICT,
                   "https://posthog.com/changelog",
                   entry_selector="article, .changelog-entry"),
    ProviderSource("mixpanel", "Mixpanel", "analytics", HTML_STRICT,
                   "https://docs.mixpanel.com/changelogs",
                   lookback_days=365, max_entries=100,
                   notes="Official Mixpanel changelog markdown mirror parsed by adapter."),
    ProviderSource("segment", "Segment", "analytics", HTML_STRICT,
                   "https://segment.com/changelog",
                   entry_selector="article, .changelog-entry, div.accordion-v2__item"),
    ProviderSource("intercom", "Intercom", "analytics", HTML_STRICT,
                   "https://developers.intercom.com/docs/build-an-integration/learn-more/rest-apis/unversioned-changes",
                   lookback_days=365, max_entries=100,
                   notes="Official Intercom API unversioned changes markdown (dated monthly)."),
    # -- devtools --------------------------------------------------------------
    ProviderSource("github", "GitHub", "devtools", RSS,
                   "https://github.blog/changelog/",
                   feed_url="https://github.blog/changelog/feed/",
                   entry_selector="article"),
    ProviderSource("sentry", "Sentry", "devtools", GITHUB_RELEASES,
                   "https://develop.sentry.dev/changelog/",
                   feed_url="https://api.github.com/repos/getsentry/sentry/releases",
                   entry_selector=None),
    ProviderSource("auth0", "Auth0", "devtools", HTML_STRICT,
                   "https://auth0.com/changelog",
                   entry_selector="article, .changelog-entry"),
    ProviderSource("clerk", "Clerk", "devtools", HTML_STRICT,
                   "https://clerk.com/changelog",
                   entry_selector="article, .changelog-entry"),
    ProviderSource("algolia", "Algolia", "devtools", RSS,
                   "https://changelog.algolia.com/",
                   feed_url="https://changelog.algolia.com/rss.xml"),
    ProviderSource("mapbox", "Mapbox", "other", HTML_STRICT,
                   "https://docs.mapbox.com/",
                   entry_selector="article, .changelog-entry"),
    # -- database --------------------------------------------------------------
    ProviderSource("supabase", "Supabase", "database", HTML_STRICT,
                   "https://supabase.com/changelog",
                   entry_selector="article, [class*=changelog], div.border-default.timeline-row-content"),
    ProviderSource("mongodb", "MongoDB", "database", HTML_STRICT,
                   "https://www.mongodb.com/docs/atlas/release-notes/changelog/",
                   lookback_days=365, max_entries=100,
                   notes="Official MongoDB Atlas changelog markdown (dated monthly)."),
    ProviderSource("redis", "Redis", "database", GITHUB_RELEASES,
                   "https://github.com/redis/redis/releases",
                   feed_url="https://api.github.com/repos/redis/redis/releases",
                   entry_selector=None),
    ProviderSource("airtable", "Airtable", "database", HTML_STRICT,
                   "https://airtable.com/developers/web/api/changelog",
                   entry_selector="h2.AnchorIcon-parent",
                   use_playwright=True),
    # -- media ----------------------------------------------------------------
    ProviderSource("youtube", "YouTube", "media", HTML_STRICT,
                   "https://developers.google.com/youtube/v3/revision_history",
                   entry_selector=".devsite-article-body, article"),
    # -- other -----------------------------------------------------------------
    ProviderSource("notion", "Notion", "other", HTML_STRICT,
                   "https://developers.notion.com/page/changelog",
                   lookback_days=365, max_entries=50,
                   notes="Official Notion developer changelog (markdown mirror parsed by adapter)."),
    ProviderSource("openweather", "OpenWeather", "other", HTML_STRICT,
                   "https://openweathermap.org/faq",
                   entry_selector="article, .changelog-entry",
                   use_playwright=True),
    ProviderSource("serpapi", "SerpApi", "other", HTML_STRICT,
                   "https://serpapi.com/blog/",
                   entry_selector="article, .changelog-entry"),
)

PROVIDER_SOURCES_BY_ID: dict[str, ProviderSource] = {p.provider_id: p for p in PROVIDER_SOURCES}

ALL_PROVIDER_IDS: tuple[str, ...] = tuple(p.provider_id for p in PROVIDER_SOURCES)


def get_provider_source(provider_id: str) -> Optional[ProviderSource]:
    """Return the source config for a provider id, or None if unknown."""
    return PROVIDER_SOURCES_BY_ID.get(provider_id)


def monitored_provider_ids() -> list[str]:
    """Providers that have any monitoring source configured (all 44)."""
    return list(ALL_PROVIDER_IDS)


def source_kind_counts() -> dict[str, int]:
    """How many providers per source kind (for the monitoring matrix UI)."""
    counts: dict[str, int] = {}
    for p in PROVIDER_SOURCES:
        counts[p.source_kind] = counts.get(p.source_kind, 0) + 1
    return counts