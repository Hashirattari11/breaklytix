"""Square changelog adapter (standalone audit provider).

Official source: the Square changelog index at
https://developer.squareup.com/docs/changelog/connect
Each changelog entry on that page is a link to a dated changelog page
(e.g. /docs/changelog/connect-logs/2026-11-18).

This adapter is intentionally NOT registered in the 44-provider monitoring
registry (backend/app/changelog/sources.py) - the task forbids adding new
providers to that registry. It exists so the Square audit can be proven
end-to-end from a saved official fixture (backend/tests/fixtures/
square_changelog.html) without touching registry counts.

No-fabrication rule: entries are derived only from the official index page
(each entry's permalink is the official link href; the label/date is the
link text). SDK packages for Square (`square` on npm, `squareup` on PyPI)
are verified separately.
"""

from __future__ import annotations

from .base import ProviderAdapter
from .sources import HTML_STRICT, ProviderSource

SQUARE_CHANGELOG_URL = "https://developer.squareup.com/docs/changelog/connect"

# The index lists each dated changelog as an anchor with this test id.
SQUARE_ENTRY_SELECTOR = 'a[data-testid="changelog-entry-link"]'


def square_source(lookback_days: int = 7300, max_entries: int = 200) -> ProviderSource:
    """Build a Square ProviderSource (standalone; not in PROVIDER_SOURCES)."""
    return ProviderSource(
        provider_id="square",
        display_name="Square",
        category="payment",
        source_kind=HTML_STRICT,
        changelog_url=SQUARE_CHANGELOG_URL,
        lookback_days=lookback_days,
        max_entries=max_entries,
    )


class SquareAdapter(ProviderAdapter):
    """Fetches entries from the official Square changelog index."""

    provider_id = "square"

    def __init__(self, source: ProviderSource | None = None,
                 user_agent: str = "Breaklytix-ChangelogMonitor/1.0"):
        if source is None:
            source = square_source()
        super().__init__(source=source, user_agent=user_agent)

    def fetch(self) -> list:
        return self.fetch_html_strict(SQUARE_CHANGELOG_URL, [SQUARE_ENTRY_SELECTOR])
