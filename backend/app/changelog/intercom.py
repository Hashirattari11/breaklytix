"""Intercom API unversioned changes adapter.

Official source (machine-readable markdown):
https://developers.intercom.com/docs/build-an-integration/learn-more/rest-apis/unversioned-changes.md

Contains month-dated API change sections (including breaking changes).
"""

from __future__ import annotations

import re
from typing import Optional

from .base import (
    FetchError, ProviderAdapter, RawEntry, coerce_iso, normalize_text,
    parse_datetime, parse_human_date,
)


class IntercomAdapter(ProviderAdapter):
    provider_id = "intercom"
    CHANGELOG_URL = "https://developers.intercom.com/docs/build-an-integration/learn-more/rest-apis/unversioned-changes"
    MARKDOWN_URL = "https://developers.intercom.com/docs/build-an-integration/learn-more/rest-apis/unversioned-changes.md"

    def __init__(self, source: Optional[object] = None,
                 user_agent: str = "Breaklytix-ChangelogMonitor/1.0"):
        if source is None:
            from .sources import ProviderSource, HTML_STRICT
            source = ProviderSource(
                provider_id="intercom", display_name="Intercom", category="customer_support",
                source_kind=HTML_STRICT, changelog_url=self.CHANGELOG_URL,
                lookback_days=365, max_entries=100,
            )
        super().__init__(source=source, user_agent=user_agent)

    def _parse_month(self, s: str):
        s = s.replace(",", "").strip()
        # "December 2026" or "Dec 2026"
        m = re.match(r"([A-Za-z]+)\s+(\d{4})$", s)
        if m:
            return parse_human_date(f"{m.group(1)} 1 {m.group(2)}") or parse_datetime(f"{m.group(2)}-01-01")
        return parse_datetime(s) or parse_human_date(s)

    def fetch(self) -> list[RawEntry]:
        resp = self._get(self.MARKDOWN_URL)
        text = resp.text or ""
        if not text.strip():
            raise FetchError("intercom: empty changelog markdown")
        # Month sections: ## December 2026
        date_re = re.compile(r"^##\s+((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4})\s*$", re.MULTILINE)
        matches = list(date_re.finditer(text))
        if not matches:
            raise FetchError("intercom: no dated sections found")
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
            # split by ### subheadings
            sub_re = re.compile(r"^###\s+(.+)$", re.MULTILINE)
            subs = list(sub_re.finditer(block))
            if not subs:
                subs_data = [(f"Intercom API changes {month}", block)]
            else:
                subs_data = []
                for j, sm in enumerate(subs):
                    st = sm.group(1).strip()
                    ss = sm.end()
                    se = subs[j+1].start() if j+1 < len(subs) else len(block)
                    subs_data.append((st, block[ss:se].strip()))
            for title, body in subs_data:
                summary_lines = [ln.strip() for ln in body.splitlines() if ln.strip() and not ln.strip().startswith('#') and not ln.strip().startswith('**Affected endpoints:**')]
                summary = normalize_text(" ".join(summary_lines))[:500]
                title = re.sub(r'\[([^\]]+)\]\([^\)]*\)', r'\1', title)
                title = normalize_text(title)[:200]
                title = re.sub(r'^[\W_]+(?=[A-Za-z0-9])', '', title).strip()
                ext_id = f"intercom-{month.lower().replace(' ','-')}-{abs(hash(title))%(10**8)}"
                if ext_id in seen:
                    continue
                seen.add(ext_id)
                entries.append(RawEntry(
                    external_id=ext_id,
                    title=title,
                    url=self.CHANGELOG_URL,
                    published_at=coerce_iso(pub),
                    summary=summary,
                    source="Intercom API Unversioned Changes",
                ))
        return self._cap(entries)
