"""Mixpanel changelog adapter.

Official source: https://docs.mixpanel.com/changelogs
Machine-readable markdown mirror: https://docs.mixpanel.com/changelogs.md

Pattern:
    **2026-12-18**
    ## Heading
    Body...
"""

from __future__ import annotations

import re
from typing import Optional

from .base import (
    FetchError, ProviderAdapter, RawEntry, coerce_iso, normalize_text,
    parse_datetime, parse_human_date,
)


class MixpanelAdapter(ProviderAdapter):
    provider_id = "mixpanel"
    CHANGELOG_URL = "https://docs.mixpanel.com/changelogs"
    MARKDOWN_URL = "https://docs.mixpanel.com/changelogs.md"

    def __init__(self, source: Optional[object] = None,
                 user_agent: str = "Breaklytix-ChangelogMonitor/1.0"):
        if source is None:
            from .sources import ProviderSource, HTML_STRICT
            source = ProviderSource(
                provider_id="mixpanel", display_name="Mixpanel", category="analytics",
                source_kind=HTML_STRICT, changelog_url=self.CHANGELOG_URL,
                lookback_days=365, max_entries=100,
            )
        super().__init__(source=source, user_agent=user_agent)

    def fetch(self) -> list[RawEntry]:
        resp = self._get(self.MARKDOWN_URL)
        text = resp.text or ""
        if not text.strip():
            raise FetchError("mixpanel: empty changelog markdown")

        date_re = re.compile(
            r"^\*\*(\d{4}-\d{2}-\d{2})\*\*\s*$",
            re.MULTILINE,
        )
        matches = list(date_re.finditer(text))
        if not matches:
            # also try human dates
            date_re = re.compile(
                r"^\*\*((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4})\*\*\s*$",
                re.MULTILINE,
            )
            matches = list(date_re.finditer(text))
        if not matches:
            raise FetchError("mixpanel: no dated sections found in changelog markdown")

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

            headings = re.findall(r"^##\s+(.+)$", block, re.MULTILINE)
            if not headings:
                headings = re.findall(r"^###\s+(.+)$", block, re.MULTILINE)
            title = normalize_text(headings[0]) if headings else f"Mixpanel update {date_str}"
            summary_lines = []
            for line in block.splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if line.startswith("![") or line.startswith("---") or line.startswith("<"):
                    continue
                summary_lines.append(line)
                if len(" ".join(summary_lines)) > 300:
                    break
            summary = normalize_text(" ".join(summary_lines))[:500]

            slug = date_str.lower().replace(" ", "-")
            ext_id = f"mixpanel-{slug}-{abs(hash(title)) % (10**8)}"
            if ext_id in seen:
                continue
            seen.add(ext_id)
            entries.append(RawEntry(
                external_id=ext_id,
                title=title,
                url=self.CHANGELOG_URL,
                published_at=coerce_iso(pub),
                summary=summary,
                source="Mixpanel Changelog",
            ))
        return self._cap(entries)
