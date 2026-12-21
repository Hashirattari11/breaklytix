"""MongoDB Atlas changelog adapter.

Official source (machine-readable markdown):
https://www.mongodb.com/docs/atlas/release-notes/changelog.md

Month-dated Atlas release notes/changelog entries.
"""

from __future__ import annotations

import re
from typing import Optional

from .base import (
    FetchError, ProviderAdapter, RawEntry, coerce_iso, normalize_text,
    parse_datetime, parse_human_date,
)


class MongoDBAdapter(ProviderAdapter):
    provider_id = "mongodb"
    CHANGELOG_URL = "https://www.mongodb.com/docs/atlas/release-notes/changelog/"
    MARKDOWN_URL = "https://www.mongodb.com/docs/atlas/release-notes/changelog.md"

    def __init__(self, source: Optional[object] = None,
                 user_agent: str = "Breaklytix-ChangelogMonitor/1.0"):
        if source is None:
            from .sources import ProviderSource, HTML_STRICT
            source = ProviderSource(
                provider_id="mongodb", display_name="MongoDB", category="database",
                source_kind=HTML_STRICT, changelog_url=self.CHANGELOG_URL,
                lookback_days=365, max_entries=100,
            )
        super().__init__(source=source, user_agent=user_agent)

    def _parse_month(self, s: str):
        s = s.replace(",", "").strip()
        m = re.match(r"([A-Za-z]+)\s+(\d{4})$", s)
        if m:
            return parse_human_date(f"{m.group(1)} 1 {m.group(2)}") or parse_datetime(f"{m.group(2)}-01-01")
        return parse_datetime(s) or parse_human_date(s)

    def fetch(self) -> list[RawEntry]:
        resp = self._get(self.MARKDOWN_URL)
        text = resp.text or ""
        if not text.strip():
            raise FetchError("mongodb: empty changelog markdown")
        # Month sections: ### December 2026
        date_re = re.compile(r"^###\s+((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4})\s*$", re.MULTILINE)
        matches = list(date_re.finditer(text))
        if not matches:
            raise FetchError("mongodb: no dated sections found")
        entries: list[RawEntry] = []
        seen: set[str] = set()
        for i, m in enumerate(matches):
            month = m.group(1).strip()
            pub = self._parse_month(month)
            if not self._in_window(pub):
                continue
            start = m.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            block = text[start:end].strip()
            # split bullet items into entries? or one entry per month
            # Prefer one entry per bullet-ish top-level item for granularity.
            items = re.split(r"\n(?=- )", block)
            made = 0
            for item in items:
                item = item.strip()
                if not item:
                    continue
                # take first line as title basis
                lines = [ln.strip() for ln in item.splitlines() if ln.strip()]
                if not lines:
                    continue
                first = re.sub(r"^[-*]\s+", "", lines[0])
                title = re.sub(r'\[([^\]]+)\]\([^\)]*\)', r'\1', first)
                title = normalize_text(title)[:180]
                title = re.sub(r'^[\W_]+(?=[A-Za-z0-9])', '', title).strip()
                summary = normalize_text(" ".join(re.sub(r"^[-*]\s+", "", ln) for ln in lines))[:500]
                if not title:
                    continue
                ext_id = f"mongodb-{month.lower().replace(' ','-')}-{abs(hash(title))%(10**8)}"
                if ext_id in seen:
                    continue
                seen.add(ext_id)
                entries.append(RawEntry(
                    external_id=ext_id,
                    title=title,
                    url=self.CHANGELOG_URL,
                    published_at=coerce_iso(pub),
                    summary=summary,
                    source="MongoDB Atlas Changelog",
                ))
                made += 1
            if made == 0 and block:
                title = f"MongoDB Atlas updates {month}"
                ext_id = f"mongodb-{month.lower().replace(' ','-')}"
                if ext_id not in seen:
                    seen.add(ext_id)
                    entries.append(RawEntry(
                        external_id=ext_id, title=title, url=self.CHANGELOG_URL,
                        published_at=coerce_iso(pub), summary=normalize_text(block)[:500],
                        source="MongoDB Atlas Changelog",
                    ))
        return self._cap(entries)
