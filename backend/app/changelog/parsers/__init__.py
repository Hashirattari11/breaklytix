"""Provider adapter registry — ALL 44 providers (strict official sources).

FETCHERS maps provider_id -> ProviderAdapter class built from
changelog/sources.py via the AdapterFactory. There is no generic fallback:
each provider's adapter uses only its own official source.

A small number of official changelog pages need provider-specific fetching
logic (JavaScript rendering with non-standard markup, or feed title
normalization). Those are wired in below without changing the 44-provider count.
"""
from __future__ import annotations

from ..adapters import AdapterFactory
from ..sources import ALL_PROVIDER_IDS
from ..googleai import GoogleAIAdapter
from ..anthropic import AnthropicAdapter
from ..notion import NotionChangelogAdapter
from ..mixpanel import MixpanelAdapter
from ..intercom import IntercomAdapter
from ..mongodb import MongoDBAdapter

FETCHERS: dict[str, type] = AdapterFactory.all(list(ALL_PROVIDER_IDS))

# Google AI's changelog is a JS-rendered Microsoft Docs page whose date
# headings carry no <a href>, so the generic strict HTML extractor cannot
# build a permalink. Use the dedicated adapter instead.
FETCHERS["googleai"] = GoogleAIAdapter

# Anthropic release notes RSS has per-item anchors but generic titles; derive
# meaningful titles from the item anchor/description.
FETCHERS["anthropic"] = AnthropicAdapter

# Notion developer changelog is published as a markdown mirror; parse it
# directly (machine-readable, no JS rendering needed).
FETCHERS["notion"] = NotionChangelogAdapter

# Mixpanel changelog has a machine-readable markdown mirror with dated sections.
FETCHERS["mixpanel"] = MixpanelAdapter

# Intercom API unversioned changes are published as dated markdown.
FETCHERS["intercom"] = IntercomAdapter

# MongoDB Atlas changelog is published as dated markdown.
FETCHERS["mongodb"] = MongoDBAdapter

__all__ = ["FETCHERS"]