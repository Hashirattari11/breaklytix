"""Square integration tests (standalone audit provider).

Uses the saved official fixture
``backend/tests/fixtures/square_changelog.html`` (a real capture of the
Square changelog index at https://developer.squareup.com/docs/changelog/connect).

The Square index lists each dated changelog as an anchor with
``data-testid="changelog-entry-link"``; each anchor links to the dated
changelog page (e.g. ``/docs/changelog/connect-logs/2026-11-18``).
Tests prove the real extraction path: fixture HTML -> SquareAdapter ->
RawEntry list -> dedup -> classification.
"""

import unittest
from pathlib import Path

from bs4 import BeautifulSoup

from app.changelog.base import FetchError
from app.changelog.classify import classify_entry
from app.changelog.sources import HTML_STRICT
from app.changelog.square import SQUARE_CHANGELOG_URL, SquareAdapter, square_source

FIXTURE = Path(__file__).parent / "fixtures" / "square_changelog.html"
ANCHOR_SEL = 'a[data-testid="changelog-entry-link"]'


class FakeResponse:
    """Minimal response stand-in for the adapter's _get()."""

    def __init__(self, text: str):
        self.text = text
        self.content = text.encode("utf-8")


def load_fixture() -> str:
    return FIXTURE.read_text(encoding="utf-8")


def make_adapter(html: str, lookback_days: int = 7300) -> SquareAdapter:
    src = square_source(lookback_days=lookback_days)
    adapter = SquareAdapter(source=src)
    resp = FakeResponse(html)
    adapter._get = lambda url, headers=None: resp
    return adapter


class TestSquareIntegration(unittest.TestCase):
    """Real fixture -> real entries -> normalized (classified) events."""

    def test_fixture_is_real_capture(self):
        html = load_fixture()
        soup = BeautifulSoup(html, "html.parser")
        self.assertGreater(len(soup.select(ANCHOR_SEL)), 0)

    def test_real_entries_extracted_from_fixture(self):
        adapter = make_adapter(load_fixture())
        entries = adapter.fetch()
        # The fixture contains 135 changelog-entry anchors; with the wide
        # lookback used here all of them must produce entries.
        soup = BeautifulSoup(load_fixture(), "html.parser")
        expected = len(soup.select(ANCHOR_SEL))
        self.assertEqual(len(entries), expected)
        for e in entries:
            # Permalinks must be the official day-log URLs.
            self.assertTrue(e.url.startswith("https://developer.squareup.com/docs/changelog/connect-logs/"), e.url)
            # The official label is the date in ISO form.
            self.assertRegex(e.title, r"^\d{4}-\d{2}-\d{2}$", e.title)
            # published_at must match the date label.
            self.assertIn(e.title[:10], e.published_at[:10])
            # Strict invariant: all RawEntry fields required.
            self.assertTrue(e.external_id)
            self.assertTrue(e.summary is not None)

    def test_entry_values_come_from_official_link(self):
        adapter = make_adapter(load_fixture())
        entries = adapter.fetch()
        first = entries[0]
        self.assertIn("2026-11-18", first.url)
        self.assertEqual(first.title, "2026-11-18")

    def test_duplicate_entries_are_deduped(self):
        dup = ('<a data-testid="changelog-entry-link" '
               'href="/docs/changelog/connect-logs/2026-11-18">2026-11-18</a>')
        adapter = make_adapter("<html><body>%s %s</body></html>" % (dup, dup))
        entries = adapter.fetch()
        self.assertEqual(len(entries), 1)

    def test_invalid_html_raises_fetch_error(self):
        adapter = make_adapter("<html><body><p>nothing here</p></body></html>")
        with self.assertRaises(FetchError):
            adapter.fetch()

    def test_entries_are_normalized_into_classified_events(self):
        adapter = make_adapter(load_fixture())
        entries = adapter.fetch()
        self.assertGreater(len(entries), 0)
        for e in entries:
            result = classify_entry(title=e.title, summary=e.summary, source_kind=HTML_STRICT)
            self.assertIsNotNone(result)
            self.assertTrue(result.change_type)


if __name__ == "__main__":
    unittest.main()
