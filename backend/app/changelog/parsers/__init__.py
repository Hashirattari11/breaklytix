"""Provider adapter registry — ALL 44 providers (strict official sources).

FETCHERS maps provider_id -> ProviderAdapter class built from
changelog/sources.py via the AdapterFactory. There is no generic fallback:
each provider's adapter uses only its own official source.

A small number of official changelog pages need provider-specific fetching
logic (JavaScript rendering with non-standard markup). Those are wired in
below without changing the 44-provider count.
"""
from __future__ import annotations

from ..adapters import AdapterFactory
from ..sources import ALL_PROVIDER_IDS
from ..googleai import GoogleAIAdapter

FETCHERS: dict[str, type] = AdapterFactory.all(list(ALL_PROVIDER_IDS))

# Google AI's changelog is a JS-rendered Microsoft Docs page whose date
# headings carry no <a href>, so the generic strict HTML extractor cannot
# build a permalink. Use the dedicated adapter instead.
FETCHERS["googleai"] = GoogleAIAdapter

__all__ = ["FETCHERS"]