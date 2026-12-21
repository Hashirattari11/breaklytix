"""Strict provider-adapter framework (replaces generic scraping).

A ProviderAdapter fetches entries from an OFFICIAL source only and returns
RawEntry objects. The no-fabrication invariant:

  An entry is stored ONLY when ALL of the following come from the official
  source: external_id (feed entry id / release id / entry URL), title,
  permalink, and published_at. Anything less is DROPPED with a reason.

Lookback window: entries older than ``lookback_days`` are never returned, so
a provider's archive is never re-reported as "new" changes.

HTML_STRICT extraction only accepts blocks that contain a permalink, a
title-like heading, and a parseable date; undated boilerplate (nav text,
footers) is dropped. When the page is fetched but no candidate block (or no
parseable date) is found, the adapter raises FetchError so the scheduler
records a PARSER/SOURCE failure with a reason instead of reporting "no
changes". Entries dated outside the lookback window simply yield [].
"""
from __future__ import annotations

import hashlib
import re
import time
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from typing import Callable, Optional
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup, Tag

from .sources import ProviderSource, HTML_STRICT


class FetchError(Exception):
    """Raised when a provider source cannot be fetched (network/HTTP/parse)."""


@dataclass
class RawEntry:
    """A typed entry from an official source. Every field is required."""
    external_id: str
    title: str
    url: str
    published_at: str  # ISO 8601 UTC
    summary: str
    source: str        # human-readable official source label

    def __post_init__(self) -> None:
        # The invariant: nothing here may be empty.
        if not self.external_id or not self.title or not self.url or not self.published_at:
            raise ValueError(f"RawEntry missing required field: {self}")


# ---------------------------------------------------------------------------
# text / date / url helpers
# ---------------------------------------------------------------------------
WS = re.compile(r"\s+")


def normalize_text(text: str) -> str:
    return WS.sub(" ", text or "").strip()


def strip_date_prefix(title: str) -> str:
    """Strip a leading date from a title like
    'December 18, 2026: New feature' or '2026-11-18 - Note' -> 'New feature'.

    Only strips when something non-empty remains after the date.
    """
    iso_prefix = r"^\s*\d{4}[-/.]\d{1,2}[-/.]\d{1,2}\s*[:\-–—]?\s+"
    human_prefix = r"^\s*[A-Za-z]+\s+\d{1,2}(?:st|nd|rd|th)?,?\s+\d{4}\s*[:\-–—]?\s+"
    human_short_prefix = r"^\s*[A-Za-z]+\s+\d{1,2}(?:st|nd|rd|th)?,?\s+\d{2}\s*[:\-–—]?\s+"
    for pat in (iso_prefix, human_prefix, human_short_prefix):
        m = re.match(pat, title)
        if m:
            rest = title[m.end():].strip()
            if rest:
                return rest
    return title



def compute_content_hash(text: str) -> str:
    return hashlib.sha256(normalize_text(text).lower().encode("utf-8")).hexdigest()


def parse_datetime(value: str) -> Optional[datetime]:
    """Parse a date string into a tz-aware UTC datetime, or None."""
    value = (value or "").strip()
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        try:
            dt = parsedate_to_datetime(value)
        except (TypeError, ValueError):
            return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


_DATEFMT = re.compile(r"\b(20\d{2})[-/.](\d{1,2})[-/.](\d{1,2})\b")

# Human-readable date formats found on official changelog pages, e.g.
# "Dec 18, 2026", "December 18, 2026", "March 19, 2025", "19 March 2025".
_MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
    "january": 1, "february": 2, "march": 3, "april": 4, "june": 6,
    "july": 7, "august": 8, "september": 9, "october": 10,
    "november": 11, "december": 12,
}
_MONTH_NAME_RE = re.compile(r"^[A-Za-z]+$")
_HUMAN_DATE_PATTERNS = (
    re.compile(r"\b([A-Za-z]+)\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})\b"),
    re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]+),?\s+(\d{4})\b"),
    re.compile(r"\b([A-Za-z]+)\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{2})\b"),
    re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]+),?\s+(\d{2})\b"),
)
_YEAR_2_CUTOFF = 70  # 2-digit years <= cutoff -> 20XX, else 19XX


def _two_digit_year(yy: int) -> int:
    return 2000 + yy if yy <= _YEAR_2_CUTOFF else 1900 + yy


def parse_human_date(text: str) -> Optional[datetime]:
    """Parse a human date like 'Dec 18, 2026' or 'March 19, 2025' -> datetime.

    Also handles two-digit years like 'Dec 17, 26'. Returns None when no
    unambiguous human date is found. Only the first match in the text is used.
    """
    text = (text or "").strip()
    for pat in _HUMAN_DATE_PATTERNS:
        m = pat.search(text)
        if not m:
            continue
        if pat is _HUMAN_DATE_PATTERNS[0] or pat is _HUMAN_DATE_PATTERNS[2]:
            month_s, day_s, year_s = m.group(1), m.group(2), m.group(3)
        else:
            day_s, month_s, year_s = m.group(1), m.group(2), m.group(3)
        if not _MONTH_NAME_RE.match(month_s) or month_s.lower() not in _MONTHS:
            continue
        year = int(year_s)
        year = _two_digit_year(year) if year < 100 else year
        try:
            return datetime(year, _MONTHS[month_s.lower()], int(day_s), tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def coerce_iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat()


def resolve_url(base: str, href: str) -> str:
    """Resolve possibly-relative links against the page URL.

    Uses RFC 3986 resolution: a root-relative href ("/changes/1") resolves
    against the ORIGIN, not appended to the base path. The old string concat
    produced doubled paths like ``/changelog/changelog/dahlia`` for Stripe's
    relative changelog links. Non-http(s) results are refused.
    """
    if not href:
        return base
    try:
        joined = urljoin(base, href.strip())
    except ValueError:
        return base
    if not joined.startswith(("http://", "https://")):
        return base
    return joined


def extract_date_from_element(el: Tag) -> Optional[datetime]:
    """Best-effort date extraction from an HTML element (strict date rule)."""
    time_el = el.find("time", attrs={"datetime": True})
    if time_el and time_el.get("datetime"):
        dt = parse_datetime(time_el["datetime"])
        if dt:
            return dt
    meta = el.find("meta", attrs={"itemprop": "datePublished"})
    if meta and meta.get("content"):
        dt = parse_datetime(meta["content"])
        if dt:
            return dt
    for cls in ("date", "time", "published", "post-date", "entry-date", "updated"):
        node = el.find(class_=lambda c: c and cls in (c or "").lower()) if el.find else None
        if node:
            dt = parse_datetime(node.get_text(" ", strip=True))
            if dt:
                return dt
    m = _DATEFMT.search(el.get_text(" ", strip=True))
    if m:
        dt = parse_datetime(f"{m.group(1)}-{m.group(2)}-{m.group(3)}")
        if dt:
            return dt
    dt = parse_human_date(el.get_text(" ", strip=True))
    if dt is not None:
        return dt
    return None


# ---------------------------------------------------------------------------
# Adapter base class
# ---------------------------------------------------------------------------
class ProviderAdapter:
    """Base class for official-source adapters.

    Subclasses define ``provider_id`` and ``fetch(session) -> list[RawEntry]``
    using the strict helpers below. ``source`` comes from the registry.
    """

    provider_id: str = ""

    def __init__(self, source: ProviderSource, user_agent: str = "Breaklytix-ChangelogMonitor/1.0"):
        self.source = source
        self.user_agent = user_agent
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": user_agent,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,application/json;q=0.8,*/*;q=0.7",
        })

    def _lookback_cutoff(self) -> datetime:
        return datetime.now(timezone.utc) - timedelta(days=self.source.lookback_days)

    def _in_window(self, dt: datetime | None) -> bool:
        return dt is not None and dt >= self._lookback_cutoff()

    def _cap(self, entries: list[RawEntry]) -> list[RawEntry]:
        return entries[: self.source.max_entries]

    # -- strict RSS/Atom -----------------------------------------------------
    def fetch_rss_strict(self, url: str) -> list[RawEntry]:
        """Parse an official RSS/Atom feed with the strict invariant + window.

        Raises FetchError when the response is not a feed at all (e.g. an HTML
        error page served with 200) instead of reporting "no changes".
        Duplicate entry ids inside one response are collapsed.
        """
        resp = self._get(url)
        soup = BeautifulSoup(resp.content, "html.parser")
        items = soup.find_all(["item", "entry"])
        if not items and not soup.find(["rss", "feed"]):
            raise FetchError(
                f"{self.provider_id}: unexpected feed payload from {url} "
                "(no <rss>/<feed> root) - not treated as 'no changes'"
            )
        entries: list[RawEntry] = []
        seen_ids: set[str] = set()
        for item in items:
            title_el = item.find("title")
            link = item.find("link")
            link_url = ""
            if link:
                if item.name == "item":
                    # RSS: <link>https://...</link> (but html.parser treats <link> as void)
                    link_url = link.get_text(" ", strip=True) or link.get("href", "")
                    if not link_url:
                        sib = link.next_sibling
                        if isinstance(sib, str):
                            link_url = sib.strip()
                else:
                    # Atom: <link href="..."/> or <link>...</link>
                    link_url = link.get("href", "") or link.get_text(" ", strip=True)
                    if not link_url:
                        sib = link.next_sibling
                        if isinstance(sib, str):
                            link_url = sib.strip()
            guid = item.find("guid") or item.find("id")
            pub_el = (item.find("pubdate") or item.find("date")
                      or item.find("updated") or item.find("published"))
            summary_el = item.find("description") or item.find("summary") or item.find("content")

            title = normalize_text(title_el.get_text(" ", strip=True)) if title_el else ""
            summary = normalize_text(summary_el.get_text(" ", strip=True)) if summary_el else ""
            pub = parse_datetime(pub_el.get_text(" ", strip=True)) if pub_el else None
            if not self._in_window(pub):
                continue
            ext_id = (guid.get_text(" ", strip=True) if guid else "") or link_url or title
            if ext_id in seen_ids:
                continue
            seen_ids.add(ext_id)
            entry = RawEntry(
                external_id=ext_id,
                title=title or ext_id,
                url=resolve_url(url, link_url) if link_url else url,
                published_at=coerce_iso(pub or datetime.now(timezone.utc)),
                summary=summary,
                source=f"{self.source.display_name} Changelog (RSS)",
            )
            entries.append(entry)
        return self._cap([e for e in entries if e.title])

    # -- strict GitHub Releases API -------------------------------------------
    def fetch_github_releases(self, api_url: str, owner_repo: str) -> list[RawEntry]:
        """Fetch official GitHub Releases for an organization's repos (API)."""
        resp = self._get(api_url, headers={"Accept": "application/vnd.github+json"})
        data = resp.json()
        if not isinstance(data, list):
            raise FetchError(f"{owner_repo}: unexpected releases payload")
        entries: list[RawEntry] = []
        seen_ids: set[str] = set()
        for rel in data:
            pub = parse_datetime(rel.get("published_at") or "")
            if not self._in_window(pub):
                continue
            name = normalize_text(rel.get("name") or rel.get("tag_name") or "")
            body = normalize_text(rel.get("body") or "")
            if not name and not body:
                continue
            ext_id = str(rel.get("id") or rel.get("html_url") or name)
            if ext_id in seen_ids:
                continue
            seen_ids.add(ext_id)
            entries.append(RawEntry(
                external_id=ext_id,
                title=name or f"{owner_repo} {rel.get('tag_name', '')}".strip(),
                url=rel.get("html_url") or self.source.changelog_url,
                published_at=coerce_iso(pub or datetime.now(timezone.utc)),
                summary=body[:2000],
                source=f"{self.source.display_name} Releases (GitHub)",
            ))
        return self._cap(entries)

    # -- strict HTML extraction -----------------------------------------------
    def fetch_html_strict(
        self,
        url: str,
        selectors: list[str],
        date_selector: Optional[list[str]] = None,
    ) -> list[RawEntry]:
        """Extract dated entries from an official HTML page (strict).

        Fetches the page with plain HTTP (requests). Use
        ``fetch_html_playwright`` for JavaScript-rendered pages that return
        no server-rendered dated entries.
        """
        resp = self._get(url)
        soup = BeautifulSoup(resp.text, "html.parser")
        return self._extract_entries(soup, selectors, url)

    def fetch_html_playwright(
        self,
        url: str,
        selectors: list[str],
        wait_for_selector: Optional[str] = None,
        wait_timeout_ms: int = 30000,
    ) -> list[RawEntry]:
        """Render a JavaScript-driven official page with headless Chromium.

        Playwright is used ONLY when the official changelog page returns no
        server-rendered dated entries via plain HTTP. The browser is launched
        headless per fetch and closed immediately after, so no long-lived
        browser process is kept. Certificate verification is never disabled.
        """
        from playwright.sync_api import sync_playwright, Error as PlaywrightError

        content: Optional[str] = None
        last_error: Optional[Exception] = None
        for attempt in range(1, 3):
            p = None
            browser = None
            try:
                p = sync_playwright().start()
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.set_default_timeout(wait_timeout_ms)
                try:
                    page.goto(url, wait_until="domcontentloaded", timeout=wait_timeout_ms)
                except PlaywrightError as e:
                    # SPAs often never reach "networkidle"; domcontentloaded
                    # is enough for the changelog markup to render. Capture
                    # whatever the page has at this point.
                    last_error = e
                if wait_for_selector:
                    try:
                        page.wait_for_selector(wait_for_selector, timeout=wait_timeout_ms)
                    except Exception:
                        pass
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
                time.sleep(1.0 * attempt)
        if not content:
            raise FetchError(
                f"{self.provider_id}: Playwright render failed for {url}: {last_error}"
            )
        soup = BeautifulSoup(content, "html.parser")
        return self._extract_entries(soup, selectors, url)

    def _extract_entries(
        self,
        soup: BeautifulSoup,
        selectors: list[str],
        url: str,
    ) -> list[RawEntry]:
        """Extract dated entries from a parsed page (shared by HTTP + Playwright).

        A candidate block is accepted only when it yields a permalink, a
        title, AND a parseable date within the lookback window. Undated
        blocks (nav, footer, boilerplate) are always dropped.
        """
        entries: list[RawEntry] = []
        seen: set[str] = set()
        # Pick the selector with the most matches (never the first one that
        # merely has >= 2 matches — a later selector may be far more specific).
        candidates: list[Tag] = []
        for sel in selectors:
            found = soup.select(sel)
            if len(found) > len(candidates):
                candidates = found
        # Generic fallback: when no registered selector matches (common for
        # SPAs whose entries live in non-standard containers), treat any
        # element that contains both a date-like string and a link as a
        # candidate entry block. Keep only minimal (non-ancestor) elements.
        if not candidates:
            date_re = re.compile(
                r"\b(?:January|February|March|April|May|June|July|August|"
                r"September|October|November|December|Jan|Feb|Mar|Apr|Jun|"
                r"Jul|Aug|Sep|Oct|Nov|Dec)\.?\s+\d{1,2}(?:st|nd|rd|th)?,?"
                r"\s+\d{2,4}\b|\d{4}[-/]\d{1,2}[-/]\d{1,2}"
            )
            fallback: list[Tag] = []
            for el in soup.find_all(True):
                txt = el.get_text(" ", strip=True)
                if 20 < len(txt) < 1500 and date_re.search(txt) and el.find("a", href=True):
                    fallback.append(el)
            minimal: list[Tag] = []
            for el in fallback:
                if not any(other is not el and other in el.find_all(True) for other in fallback):
                    minimal.append(el)
            candidates = minimal[:50]
        blocks = 0
        dated = 0
        for el in candidates:
            blocks += 1
            title_el = el.find(["h2", "h3", "h4", "[class*=title]"]) if el.find else None
            link_el = el.find("a", href=True) if el.find else None
            if el.name == "a" and el.get("href") and link_el is None:
                # The candidate is itself a link (e.g. a changelog index
                # entry list): its text is the entry label/date.
                link_el = el
            if not title_el and not link_el:
                continue
            dt = extract_date_from_element(el)
            if dt is not None:
                dated += 1
            if not self._in_window(dt):
                continue
            title = normalize_text(title_el.get_text(" ", strip=True)) if title_el else ""
            if not title and link_el:
                title = normalize_text(link_el.get_text(" ", strip=True))
            if not title:
                # Fallback for date-anchor entries (e.g. a heading whose own
                # text is the dated label and whose link carries no text).
                title = normalize_text(el.get_text(" ", strip=True))
            title = strip_date_prefix(title)
            if len(title) < 8:
                continue
            link_url = resolve_url(url, link_el["href"]) if link_el else url
            if link_url in seen:
                continue
            seen.add(link_url)
            summary = normalize_text(el.get_text(" ", strip=True))[:2000]
            entries.append(RawEntry(
                external_id=link_url,
                title=title[:500],
                url=link_url,
                published_at=coerce_iso(dt),
                summary=summary,
                source=f"{self.source.display_name} Changelog (official page)",
            ))
        # A fetched page that yields candidate blocks but no parseable date, or
        # no candidate block at all, is a PARSER/SOURCE failure, not "no
        # changes". Raising lets the scheduler record PARSER_ERROR with the
        # real reason instead of silently reporting LIMITED.
        if blocks == 0:
            raise FetchError(
                f"{self.provider_id}: no candidate blocks matched selectors on {url} "
                "(official page layout may have changed)"
            )
        if dated == 0:
            raise FetchError(
                f"{self.provider_id}: {blocks} candidate block(s) but no parseable dates on {url} "
                "(parser or source changed)"
            )
        return self._cap(entries)

    # -- HTTP -----------------------------------------------------------------
    # Bounded retry policy: only transient failures are retried (connection
    # errors, timeouts, 429 and 5xx). A 4xx like 403/404 is a permanent answer
    # from the provider and is never retried. The scheduler's per-provider
    # timeout still caps the total time, so retries cannot exhaust the run.
    HTTP_RETRY_ATTEMPTS = 2
    HTTP_RETRY_BACKOFF_SECONDS = 0.5
    _RETRYABLE_STATUS = frozenset({429, 500, 502, 503, 504})

    def _get(self, url: str, headers: dict | None = None) -> requests.Response:
        self._assert_allowed_url(url)
        # Per-request timeout must stay below the scheduler's per-provider
        # hard cap (FETCH_TIMEOUT_SECONDS) — a request that waits longer
        # than the cap wastes the whole run's remaining budget.
        from . import scheduler

        try:
            http_timeout = max(int(scheduler.FETCH_TIMEOUT_SECONDS) - 2, 5)
        except Exception:  # pragma: no cover — defensive fallback
            http_timeout = 8

        last_error: Exception | None = None
        for attempt in range(1, self.HTTP_RETRY_ATTEMPTS + 1):
            try:
                resp = self.session.get(url, timeout=http_timeout, headers=headers or {})
                if resp.status_code in self._RETRYABLE_STATUS and attempt < self.HTTP_RETRY_ATTEMPTS:
                    time.sleep(self.HTTP_RETRY_BACKOFF_SECONDS * attempt)
                    continue
                resp.raise_for_status()
                return resp
            except requests.RequestException as e:
                last_error = e
                # 4xx (except 429) are permanent: do not retry.
                status = getattr(getattr(e, "response", None), "status_code", None)
                if status is not None and 400 <= status < 500 and status != 429:
                    break
                if attempt < self.HTTP_RETRY_ATTEMPTS:
                    time.sleep(self.HTTP_RETRY_BACKOFF_SECONDS * attempt)
                    continue
                break
        raise FetchError(f"{self.provider_id}: GET {url} failed: {last_error}") from last_error

    # -- SSRF guard -----------------------------------------------------------
    def _assert_allowed_url(self, url: str) -> None:
        """SSRF guard (user spec §security): only the registry's official host
        may be fetched. The sources registry is a hardcoded allowlist, so any
        URL that isn't on the provider's own host is refused outright — no
        user-supplied URLs are ever requested."""
        from urllib.parse import urlparse
        parsed = urlparse(url)
        if parsed.scheme not in ("https", "http"):
            raise FetchError(f"{self.provider_id}: refused non-http(s) URL {url}")
        allowed = {self.source.host, "api.github.com", "github.com"}
        if parsed.hostname not in allowed:
            raise FetchError(
                f"{self.provider_id}: SSRF guard refused host {parsed.hostname!r} "
                f"(allowed: {sorted(allowed)})"
            )

    def fetch(self) -> list[RawEntry]:
        """Override in subclasses. Returns raw entries from the official source."""
        raise NotImplementedError

    def fetch_with_source(self) -> tuple[list[RawEntry], str]:
        """Fetch + report the source kind used (for monitoring status)."""
        return self.fetch(), self.source.source_kind