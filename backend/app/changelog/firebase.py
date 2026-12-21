"""Firebase changelog adapter (standalone audit provider).

Official source: https://firebase.google.com/support/releases

Firebase structures its changelog as date headings (``<h2 id="december_18_2026">December 18, 2026</h2>``)
each followed by changelog items. There is no per-item permalink, so each
date section is one entry using the section anchor as permalink.

This adapter is intentionally NOT registered in the 44-provider monitoring
registry.
"""

from __future__ import annotations

from bs4 import BeautifulSoup, Tag

from .base import ProviderAdapter, RawEntry, normalize_text, parse_human_date

FIREBASE_CHANGELOG_URL = "https://firebase.google.com/support/releases"


def firebase_source() -> object:
    from .sources import ProviderSource, HTML_STRICT
    return ProviderSource(
        provider_id="firebase",
        display_name="Firebase",
        category="cloud",
        source_kind=HTML_STRICT,
        changelog_url=FIREBASE_CHANGELOG_URL,
        lookback_days=7300,
        max_entries=200,
    )


class FirebaseAdapter(ProviderAdapter):
    provider_id = "firebase"

    def __init__(self, source: object | None = None,
                 user_agent: str = "Breaklytix-ChangelogMonitor/1.0"):
        if source is None:
            source = firebase_source()  # type: ignore[arg-type]
        super().__init__(source=source, user_agent=user_agent)

    def fetch(self) -> list[RawEntry]:
        resp = self._get(FIREBASE_CHANGELOG_URL)
        soup = BeautifulSoup(resp.text, "html.parser")
        entries: list[RawEntry] = []
        seen: set[str] = set()
        cutoff = self._lookback_cutoff()
        for h2 in soup.find_all("h2"):
            date_text = normalize_text(h2.get_text(" ", strip=True))
            dt = parse_human_date(date_text)
            if dt is None or dt < cutoff:
                continue
            # Build title: date + first content line under the section.
            content = []
            for sib in h2.next_siblings:
                if not isinstance(sib, Tag):
                    continue
                if sib.name == "h2":
                    break
                txt = normalize_text(sib.get_text(" ", strip=True))
                if txt and len(txt) > 3:
                    content.append(txt)
                    if len(content) >= 1:
                        break
            title = date_text + (" - " + content[0][:60] if content else "")
            if len(title) < 8:
                continue
            section_id = h2.get("id") or date_text.replace(" ", "_")
            url = FIREBASE_CHANGELOG_URL + "#" + section_id
            if url in seen:
                continue
            seen.add(url)
            summary = normalize_text(" ".join(content))[:2000]
            entries.append(RawEntry(
                external_id=url,
                title=title,
                url=url,
                published_at=dt.isoformat(),
                summary=summary,
                source="Firebase Changelog (official page)",
            ))
        return entries[: self.source.max_entries]
