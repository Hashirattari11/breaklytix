"""Notion developer changelog adapter.

Official source: https://developers.notion.com/page/changelog
Machine-readable markdown mirror: https://developers.notion.com/page/changelog.md

The markdown contains dated sections like:
    **December 15, 2026**
    ### Heading
    Body...
"""

from __future__ import annotations

import re
from typing import Optional

from .base import (
    FetchError, ProviderAdapter, RawEntry, coerce_iso, normalize_text,
    parse_datetime, parse_human_date,
)


class NotionChangelogAdapter(ProviderAdapter):
    provider_id = "notion"
    CHANGELOG_URL = "https://developers.notion.com/page/changelog"
    MARKDOWN_URL = "https://developers.notion.com/page/changelog.md"

    def __init__(self, source: Optional[object] = None,
                 user_agent: str = "Breaklytix-ChangelogMonitor/1.0"):
        if source is None:
            from .sources import ProviderSource, HTML_STRICT
            source = ProviderSource(
                provider_id="notion", display_name="Notion", category="productivity",
                source_kind=HTML_STRICT, changelog_url=self.CHANGELOG_URL,
                lookback_days=7300, max_entries=200,
            )
        super().__init__(source=source, user_agent=user_agent)

    def fetch(self) -> list[RawEntry]:
        resp = self._get(self.MARKDOWN_URL)
        text = resp.text or ""
        if not text.strip():
            raise FetchError("notion: empty changelog markdown")

        # Split by date lines like **December 15, 2026**
        date_re = re.compile(
            r"^\*\*((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4})\*\*\s*$",
            re.MULTILINE,
        )
        matches = list(date_re.finditer(text))
        if not matches:
            raise FetchError("notion: no dated sections found in changelog markdown")

        entries: list[RawEntry] = []
        seen: set[str] = set()
        for i, m in enumerate(matches):
            date_str = m.group(1).replace(",", "")
            pub = parse_datetime(date_str) or parse_human_date(date_str)
            if not self._in_window(pub):
                continue
            start = m.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            block = text[start:end].strip()
            if not block:
                continue

            # Extract headings and body
            headings = re.findall(r"^###\s+(.+)$", block, re.MULTILINE)
            title = normalize_text(headings[0]) if headings else f"Notion developer update {date_str}"
            # Summary: first non-heading, non-empty paragraph
            summary_lines = []
            for line in block.splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                # skip image/md artifacts
                if line.startswith("![") or line.startswith("---"):
                    continue
                summary_lines.append(line)
                if len(" ".join(summary_lines)) > 300:
                    break
            summary = normalize_text(" ".join(summary_lines))[:500]

            # Build stable anchor from date
            slug = date_str.lower().replace(" ", "-").replace(",", "")
            url = f"{self.CHANGELOG_URL}#{slug}"
            ext_id = f"notion-{slug}-{abs(hash(title)) % (10**8)}"
            if ext_id in seen:
                continue
            seen.add(ext_id)
            entries.append(RawEntry(
                external_id=ext_id,
                title=title,
                url=url,
                published_at=coerce_iso(pub),
                summary=summary,
                source="Notion Developer Changelog",
            ))
        return self._cap(entries)
