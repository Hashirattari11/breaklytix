"""Google AI (Gemini) changelog adapter (standalone audit provider).

Official source: https://ai.google.dev/gemini-api/docs/changelog

The page is a JavaScript-rendered Microsoft Docs-style changelog. Each
release is an ``<h2 id="MM-DD-YYYY">`` date heading followed by a
``<ul>`` of change bullets with links. There are no server-rendered dated
entries, so the page is rendered with headless Chromium (Playwright).

This adapter is intentionally NOT registered in the 44-provider monitoring
registry - it is wired into ``FETCHERS`` directly so the scheduler can use
it without changing provider counts.

No-fabrication rule: every entry's title, date, URL and summary come from
the rendered official page.
"""

from __future__ import annotations

from typing import Optional

from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

from .base import (
    ProviderAdapter,
    RawEntry,
    FetchError,
    normalize_text,
    parse_human_date,
)


class GoogleAIAdapter(ProviderAdapter):
    """Fetches entries from the rendered Google AI changelog."""

    provider_id = "googleai"

    CHANGELOG_URL = "https://ai.google.dev/gemini-api/docs/changelog"

    def __init__(self, source: Optional[object] = None,
                 user_agent: str = "Breaklytix-ChangelogMonitor/1.0"):
        if source is None:
            from .sources import ProviderSource, HTML_STRICT
            source = ProviderSource(
                provider_id="googleai", display_name="Google AI", category="ai",
                source_kind=HTML_STRICT, changelog_url=self.CHANGELOG_URL,
                lookback_days=7300, max_entries=200,
            )
        super().__init__(source=source, user_agent=user_agent)
        self._source = source

    def _render(self) -> str:
        """Render the changelog page with headless Chromium and return HTML."""
        from playwright.sync_api import Error as PlaywrightError

        content: Optional[str] = None
        last_error: Optional[Exception] = None
        for attempt in range(1, 3):
            p = None
            browser = None
            try:
                p = sync_playwright().start()
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.set_default_timeout(30000)
                try:
                    page.goto(self.CHANGELOG_URL, wait_until="domcontentloaded",
                              timeout=30000)
                except PlaywrightError as e:
                    last_error = e
                # Scroll to trigger lazy-loading of further changelog items.
                for _ in range(6):
                    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    page.wait_for_timeout(1500)
                content = page.content()
                if content:
                    break
            except Exception as e:
                last_error = e
            finally:
                if browser is not None:
                    try:
                        browser.close()
                    except Exception:
                        pass
                if p is not None:
                    try:
                        p.stop()
                    except Exception:
                        pass
            if attempt < 2 and not content:
                import time
                time.sleep(1.0 * attempt)
        if not content:
            raise FetchError(
                "googleai: Playwright render failed for %s: %s"
                % (self.CHANGELOG_URL, last_error)
            )
        return content

    def fetch(self) -> list:
        html = self._render()
        soup = BeautifulSoup(html, "html.parser")
        entries: list = []
        seen: set = set()
        import re
        date_re = re.compile(
            r"\b(?:January|February|March|April|May|June|July|August|"
            r"September|October|November|December)\s+\d{1,2},\s*\d{4}\b"
        )
        # Each release is an h2 date heading (e.g. id="12-18-2026")
        # followed by a <ul> of change bullets.
        for h2 in soup.find_all("h2"):
            title_text = normalize_text(h2.get_text(" ", strip=True))
            # h2 text is like "December 18, 2026 link" (the trailing "link"
            # comes from a copy-link icon; drop it).
            title_text = title_text.replace(" link", "").strip()
            m = date_re.search(title_text)
            if not m:
                continue
            dt = parse_human_date(m.group(0))
            if dt is None:
                continue
            section_id = h2.get("id") or ""
            url = self.CHANGELOG_URL + "#" + section_id if section_id else self.CHANGELOG_URL
            if url in seen:
                continue
            seen.add(url)
            # Summary: the <ul> (or first content block) following the heading.
            summary_parts = []
            for sib in h2.next_siblings:
                if not hasattr(sib, "get_text"):
                    continue
                if sib.name == "h2":
                    break
                t = normalize_text(sib.get_text(" ", strip=True))
                if t:
                    summary_parts.append(t)
                    if len(summary_parts) >= 1:
                        break
            summary = normalize_text(" ".join(summary_parts))[:2000]
            title = title_text
            if len(title) < 8:
                continue
            entries.append(RawEntry(
                external_id=url,
                title=title,
                url=url,
                published_at=dt.isoformat(),
                summary=summary,
                source="Google AI Changelog (official page)",
            ))
        if not entries:
            raise FetchError(
                "googleai: no dated entries found on %s" % self.CHANGELOG_URL
            )
        return entries[:200]
