"""Anthropic (Claude Platform) release notes adapter.

Official machine-readable source:
https://platform.claude.com/docs/en/release-notes/feed.xml

The feed contains per-item anchors (unique link + guid) but generic titles.
We derive a meaningful title from the URL fragment / description.
"""

from __future__ import annotations

import re
from html import unescape
from typing import Optional

from bs4 import BeautifulSoup

from .base import FetchError, ProviderAdapter, RawEntry, coerce_iso, normalize_text, parse_datetime


class AnthropicAdapter(ProviderAdapter):
    provider_id = "anthropic"
    FEED_URL = "https://platform.claude.com/docs/en/release-notes/feed.xml"
    CHANGELOG_URL = "https://platform.claude.com/docs/en/release-notes/overview"

    def __init__(self, source: Optional[object] = None,
                 user_agent: str = "Breaklytix-ChangelogMonitor/1.0"):
        if source is None:
            from .sources import ProviderSource, RSS
            source = ProviderSource(
                provider_id="anthropic", display_name="Anthropic", category="ai",
                source_kind=RSS, changelog_url=self.CHANGELOG_URL,
                feed_url=self.FEED_URL, lookback_days=7300, max_entries=200,
            )
        super().__init__(source=source, user_agent=user_agent)

    @staticmethod
    def _title_from_link(link: str, description: str) -> str:
        # Try first <strong> or <a> text from description
        desc = unescape(description or "")
        m = re.search(r"<strong[^>]*>(.*?)</strong>", desc, re.I | re.S)
        if m:
            t = normalize_text(re.sub(r"<[^>]+>", " ", m.group(1)))
            if t and len(t) > 3:
                return t[:160]
        m = re.search(r"<li[^>]*>(.*?)</li>", desc, re.I | re.S)
        if m:
            t = normalize_text(re.sub(r"<[^>]+>", " ", m.group(1)))
            if t and len(t) > 3:
                return t[:160]
        # Fallback: humanize URL fragment
        frag = link.rsplit("#", 1)[-1] if "#" in link else ""
        frag = frag.replace("-", " ").replace("_", " ").strip()
        if frag:
            return frag[:1].upper() + frag[1:]
        return "Anthropic platform update"

    def fetch(self) -> list[RawEntry]:
        # Use RSS parsing but post-process titles
        resp = self._get(self.FEED_URL)
        soup = BeautifulSoup(resp.content, "html.parser")
        items = soup.find_all(["item", "entry"])
        if not items and not soup.find(["rss", "feed"]):
            raise FetchError("anthropic: unexpected feed payload")
        entries: list[RawEntry] = []
        seen: set[str] = set()
        for item in items:
            title_el = item.find("title")
            link = item.find("link")
            link_url = ""
            if link:
                link_url = link.get_text(" ", strip=True) or link.get("href", "")
                if not link_url:
                    sib = link.next_sibling
                    if isinstance(sib, str):
                        link_url = sib.strip()
            guid = item.find("guid") or item.find("id")
            pub_el = (item.find("pubdate") or item.find("date")
                      or item.find("updated") or item.find("published"))
            summary_el = item.find("description") or item.find("summary") or item.find("content")
            raw_title = normalize_text(title_el.get_text(" ", strip=True)) if title_el else ""
            summary = normalize_text(summary_el.get_text(" ", strip=True)) if summary_el else ""
            pub = parse_datetime(pub_el.get_text(" ", strip=True)) if pub_el else None
            if not self._in_window(pub):
                continue
            ext_id = (guid.get_text(" ", strip=True) if guid else "") or link_url or raw_title
            if ext_id in seen:
                continue
            seen.add(ext_id)
            title = self._title_from_link(link_url, str(summary_el) if summary_el else summary)
            if not title:
                title = raw_title or ext_id
            entries.append(RawEntry(
                external_id=ext_id,
                title=title,
                url=link_url or self.CHANGELOG_URL,
                published_at=coerce_iso(pub),
                summary=summary[:1000],
                source="Anthropic Release Notes (RSS)",
            ))
        return self._cap(entries)
