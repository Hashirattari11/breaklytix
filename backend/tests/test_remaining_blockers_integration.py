"""Integration tests for remaining blocker providers resolved in this cycle.

Uses saved official fixtures (no live network). Proves real extraction,
normalization, and dedupe through each adapter.
"""

import os
import unittest

from app.changelog.base import ProviderAdapter
from app.changelog.sources import ProviderSource, RSS, HTML_STRICT

FIXTURE_DIR = os.path.join(os.path.dirname(__file__), "fixtures")


def fixture(name: str) -> str:
    with open(os.path.join(FIXTURE_DIR, name), encoding="utf-8") as f:
        return f.read()


class FakeResponse:
    def __init__(self, text: str, status_code: int = 200):
        self.text = text
        self.content = text.encode("utf-8")
        self.status_code = status_code


def make_rss_source(pid, name, feed_url, changelog_url=None):
    return ProviderSource(
        provider_id=pid, display_name=name, category="other", source_kind=RSS,
        changelog_url=changelog_url or feed_url, feed_url=feed_url,
        lookback_days=7300, max_entries=200,
    )


class TestAnthropicIntegration(unittest.TestCase):
    def test_real_entries_from_fixture(self):
        from app.changelog.anthropic import AnthropicAdapter
        feed = fixture("anthropic_feed.xml")
        src = make_rss_source("anthropic", "Anthropic", "https://platform.claude.com/docs/en/release-notes/feed.xml")
        adapter = AnthropicAdapter(source=src)
        adapter._get = lambda url, headers=None: FakeResponse(feed)
        entries = adapter.fetch()
        self.assertGreater(len(entries), 10)
        titles = [e.title for e in entries[:5]]
        # Should have meaningful titles, not generic duplicates
        self.assertTrue(any("Claude" in t or "Opus" in t or "Sonnet" in t or len(t) > 10 for t in titles))
        urls = [e.url for e in entries[:10]]
        self.assertTrue(any("#" in u for u in urls))
        for e in entries[:10]:
            self.assertTrue(e.external_id)
            self.assertTrue(e.title)
            self.assertTrue(e.url.startswith("https://"))
            self.assertTrue(e.published_at)

    def test_dedupe(self):
        from app.changelog.anthropic import AnthropicAdapter
        feed = fixture("anthropic_feed.xml")
        src = make_rss_source("anthropic", "Anthropic", "https://platform.claude.com/docs/en/release-notes/feed.xml")
        a = AnthropicAdapter(source=src); a._get = lambda url, headers=None: FakeResponse(feed)
        b = AnthropicAdapter(source=src); b._get = lambda url, headers=None: FakeResponse(feed)
        self.assertEqual([e.external_id for e in a.fetch()], [e.external_id for e in b.fetch()])


class TestPostmarkIntegration(unittest.TestCase):
    def test_real_entries_from_fixture(self):
        feed = fixture("postmark_atom.xml")
        src = make_rss_source("postmark", "Postmark", "https://postmarkapp.com/updates/feed.atom", "https://postmarkapp.com/updates")
        adapter = ProviderAdapter.__new__(ProviderAdapter)
        adapter.source = src; adapter.provider_id = "postmark"; adapter.user_agent = "test"
        adapter._get = lambda url, headers=None: FakeResponse(feed)
        entries = adapter.fetch_rss_strict(src.feed_url)
        self.assertGreater(len(entries), 0)
        for e in entries:
            self.assertTrue(e.title)
            self.assertTrue(e.url.startswith("https://"))
            self.assertTrue(e.published_at)
            self.assertNotEqual(e.url, src.feed_url)


class TestTwitterXIntegration(unittest.TestCase):
    def test_real_entries_from_fixture(self):
        feed = fixture("twitter_changelog.rss")
        src = make_rss_source("twitter", "X", "https://docs.x.com/changelog/rss.xml", "https://docs.x.com/changelog")
        adapter = ProviderAdapter.__new__(ProviderAdapter)
        adapter.source = src; adapter.provider_id = "twitter"; adapter.user_agent = "test"
        adapter._get = lambda url, headers=None: FakeResponse(feed)
        entries = adapter.fetch_rss_strict(src.feed_url)
        self.assertGreater(len(entries), 0)
        for e in entries:
            self.assertTrue(e.title)
            self.assertIn("docs.x.com/changelog", e.url)
            self.assertNotEqual(e.url, src.feed_url)


class TestNotionIntegration(unittest.TestCase):
    def test_real_entries_from_fixture(self):
        from app.changelog.notion import NotionChangelogAdapter
        md = fixture("notion_changelog.md")
        src = ProviderSource(provider_id="notion", display_name="Notion", category="other",
            source_kind=HTML_STRICT, changelog_url="https://developers.notion.com/page/changelog",
            lookback_days=7300, max_entries=200)
        adapter = NotionChangelogAdapter(source=src)
        adapter._get = lambda url, headers=None: FakeResponse(md)
        entries = adapter.fetch()
        self.assertGreater(len(entries), 10)
        for e in entries[:10]:
            self.assertTrue(e.title)
            self.assertTrue(e.url.startswith("https://developers.notion.com/page/changelog"))
            self.assertTrue(e.published_at)
            self.assertTrue(e.external_id)

    def test_dedupe(self):
        from app.changelog.notion import NotionChangelogAdapter
        md = fixture("notion_changelog.md")
        src = ProviderSource(provider_id="notion", display_name="Notion", category="other",
            source_kind=HTML_STRICT, changelog_url="https://developers.notion.com/page/changelog",
            lookback_days=7300, max_entries=200)
        a = NotionChangelogAdapter(source=src); a._get = lambda url, headers=None: FakeResponse(md)
        b = NotionChangelogAdapter(source=src); b._get = lambda url, headers=None: FakeResponse(md)
        self.assertEqual([e.external_id for e in a.fetch()], [e.external_id for e in b.fetch()])


class TestMixpanelIntegration(unittest.TestCase):
    def test_real_entries_from_fixture(self):
        from app.changelog.mixpanel import MixpanelAdapter
        md = fixture("mixpanel_changelog.md")
        src = ProviderSource(provider_id="mixpanel", display_name="Mixpanel", category="analytics",
            source_kind=HTML_STRICT, changelog_url="https://docs.mixpanel.com/changelogs",
            lookback_days=7300, max_entries=200)
        adapter = MixpanelAdapter(source=src)
        adapter._get = lambda url, headers=None: FakeResponse(md)
        entries = adapter.fetch()
        self.assertGreater(len(entries), 10)
        for e in entries[:10]:
            self.assertTrue(e.title)
            self.assertTrue(e.url.startswith("https://docs.mixpanel.com/changelogs"))
            self.assertTrue(e.published_at)


class TestIntercomIntegration(unittest.TestCase):
    def test_real_entries_from_fixture(self):
        from app.changelog.intercom import IntercomAdapter
        md = fixture("intercom_unversioned.md")
        src = ProviderSource(provider_id="intercom", display_name="Intercom", category="communication",
            source_kind=HTML_STRICT, changelog_url="https://developers.intercom.com/docs/build-an-integration/learn-more/rest-apis/unversioned-changes",
            lookback_days=7300, max_entries=200)
        adapter = IntercomAdapter(source=src)
        adapter._get = lambda url, headers=None: FakeResponse(md)
        entries = adapter.fetch()
        self.assertGreater(len(entries), 0)
        for e in entries[:10]:
            self.assertTrue(e.title)
            self.assertTrue("intercom.com" in e.url)
            self.assertTrue(e.published_at)
            # no leading emoji garbage
            self.assertFalse(e.title.startswith("?"))


class TestMongoDBIntegration(unittest.TestCase):
    def test_real_entries_from_fixture(self):
        from app.changelog.mongodb import MongoDBAdapter
        md = fixture("mongodb_atlas_changelog.md")
        src = ProviderSource(provider_id="mongodb", display_name="MongoDB", category="database",
            source_kind=HTML_STRICT, changelog_url="https://www.mongodb.com/docs/atlas/release-notes/changelog/",
            lookback_days=7300, max_entries=200)
        adapter = MongoDBAdapter(source=src)
        adapter._get = lambda url, headers=None: FakeResponse(md)
        entries = adapter.fetch()
        self.assertGreater(len(entries), 10)
        for e in entries[:10]:
            self.assertTrue(e.title)
            self.assertIn("mongodb.com", e.url)
            self.assertTrue(e.published_at)
            # markdown links should be cleaned
            self.assertNotIn("](", e.title)


if __name__ == "__main__":
    unittest.main()
