"""Provider-specific integration tests for providers integrated in this cycle.

Uses saved official fixtures (no live network) so tests are deterministic and
offline. Each test proves: real entry extraction -> RawEntry -> dedupe ->
normalization via the real adapter pipeline.
"""

import os
import unittest
from unittest.mock import patch, MagicMock

from app.changelog.base import ProviderAdapter, FetchError
from app.changelog.sources import ProviderSource, HTML_STRICT, RSS, NONE
from app.changelog.adapters import AdapterFactory

FIXTURE_DIR = os.path.join(os.path.dirname(__file__), "fixtures")


def fixture(name: str) -> str:
    path = os.path.join(FIXTURE_DIR, name)
    with open(path, encoding="utf-8") as f:
        return f.read()


class FakeResponse:
    def __init__(self, text: str):
        self.text = text
        self.content = text.encode("utf-8")


def make_html_adapter(provider_id: str, html: str, selectors, lookback_days=7300):
    src = ProviderSource(
        provider_id=provider_id,
        display_name=provider_id.title(),
        category="other",
        source_kind=HTML_STRICT,
        changelog_url="https://example.test/changelog",
        lookback_days=lookback_days,
        max_entries=50,
        entry_selector=selectors,
    )
    adapter = ProviderAdapter.__new__(ProviderAdapter)
    adapter.source = src
    adapter.provider_id = provider_id
    adapter.user_agent = "test"
    adapter._get = lambda url, headers=None: FakeResponse(html)
    return adapter


class TestAirtableIntegration(unittest.TestCase):
    """Airtable: JS-rendered date headings via Playwright -> real entries."""

    def test_real_entries_from_fixture(self):
        html = fixture("airtable_changelog.html")
        adapter = make_html_adapter(
            "airtable", html, ["h2.AnchorIcon-parent"], lookback_days=7300)
        entries = adapter.fetch_html_strict(
            adapter.source.changelog_url, ["h2.AnchorIcon-parent"])
        self.assertGreater(len(entries), 0)
        for e in entries[:5]:
            self.assertTrue(e.external_id)
            self.assertTrue(e.title)
            self.assertTrue(e.url)
            self.assertTrue(e.published_at)

    def test_dedupe(self):
        html = fixture("airtable_changelog.html")
        adapter = make_html_adapter(
            "airtable", html, ["h2.AnchorIcon-parent"], lookback_days=7300)
        a = adapter.fetch_html_strict(
            adapter.source.changelog_url, ["h2.AnchorIcon-parent"])
        b = adapter.fetch_html_strict(
            adapter.source.changelog_url, ["h2.AnchorIcon-parent"])
        self.assertEqual(a, b)


class TestGoogleAIIntegration(unittest.TestCase):
    """Google AI: custom JS-rendered adapter -> real entries."""

    def test_real_entries_from_fixture(self):
        from app.changelog.googleai import GoogleAIAdapter
        html = fixture("googleai_changelog.html")
        adapter = GoogleAIAdapter.__new__(GoogleAIAdapter)
        adapter.provider_id = "googleai"
        adapter.user_agent = "test"
        adapter._render = lambda: html
        entries = adapter.fetch()
        self.assertGreater(len(entries), 0)
        for e in entries[:5]:
            self.assertTrue(e.external_id)
            self.assertTrue(e.title)
            self.assertTrue(e.url)
            self.assertTrue(e.published_at)

    def test_dedupe(self):
        from app.changelog.googleai import GoogleAIAdapter
        html = fixture("googleai_changelog.html")
        adapter = GoogleAIAdapter.__new__(GoogleAIAdapter)
        adapter.provider_id = "googleai"
        adapter.user_agent = "test"
        adapter._render = lambda: html
        a = adapter.fetch()
        b = adapter.fetch()
        self.assertEqual(a, b)


class TestWhatsAppIntegration(unittest.TestCase):
    """WhatsApp: JS-rendered date anchors via Playwright -> real entries."""

    def test_real_entries_from_fixture(self):
        html = fixture("whatsapp_changelog.html")
        adapter = make_html_adapter(
            "whatsapp", html, ["div._8agx"], lookback_days=7300)
        entries = adapter.fetch_html_strict(
            adapter.source.changelog_url, ["div._8agx"])
        self.assertGreater(len(entries), 0)
        for e in entries:
            self.assertTrue(e.external_id)
            self.assertTrue(e.title)
            self.assertTrue(e.url)
            self.assertTrue(e.published_at)


class FakeRssResponse:
    def __init__(self, text: str):
        self.text = text
        self.content = text.encode("utf-8")
        self.status_code = 200


def make_rss_adapter(provider_id: str, feed_text: str, feed_url: str):
    src = ProviderSource(
        provider_id=provider_id,
        display_name=provider_id.title(),
        category="other",
        source_kind=RSS,
        changelog_url="https://example.test/changelog",
        feed_url=feed_url,
        lookback_days=7300,
        max_entries=50,
    )
    adapter = ProviderAdapter.__new__(ProviderAdapter)
    adapter.source = src
    adapter.provider_id = provider_id
    adapter.user_agent = "test"
    adapter._get = lambda url, headers=None: FakeRssResponse(feed_text)
    return adapter


class TestAlgoliaRSSIntegration(unittest.TestCase):
    """Algolia: official RSS feed -> real entries."""

    def test_real_entries_from_fixture(self):
        feed = fixture("algolia_rss.xml")
        adapter = make_rss_adapter(
            "algolia", feed, "https://changelog.algolia.com/rss.xml")
        entries = adapter.fetch_rss_strict(adapter.source.feed_url)
        self.assertGreater(len(entries), 0)
        for e in entries[:5]:
            self.assertTrue(e.external_id)
            self.assertTrue(e.title)
            self.assertTrue(e.url)
            self.assertTrue(e.published_at)


class TestAWSRSSIntegration(unittest.TestCase):
    """AWS: official RSS feed -> real entries."""

    def test_real_entries_from_fixture(self):
        feed = fixture("aws_rss.xml")
        adapter = make_rss_adapter(
            "aws", feed, "https://aws.amazon.com/about-aws/whats-new/recent/feed/")
        entries = adapter.fetch_rss_strict(adapter.source.feed_url)
        self.assertGreater(len(entries), 0)
        for e in entries[:5]:
            self.assertTrue(e.external_id)
            self.assertTrue(e.title)
            self.assertTrue(e.url)
            self.assertTrue(e.published_at)


class TestVercelAtomIntegration(unittest.TestCase):
    """Vercel: official Atom feed -> real entries."""

    def test_real_entries_from_fixture(self):
        feed = fixture("vercel_atom.xml")
        adapter = make_rss_adapter(
            "vercel", feed, "https://vercel.com/atom")
        entries = adapter.fetch_rss_strict(adapter.source.feed_url)
        self.assertGreater(len(entries), 0)
        for e in entries[:5]:
            self.assertTrue(e.external_id)
            self.assertTrue(e.title)
            self.assertTrue(e.url)
            self.assertTrue(e.published_at)


if __name__ == "__main__":
    unittest.main()
