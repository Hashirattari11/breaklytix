"""Provider reliability regression tests.

Covers:
- all 44 providers are consistently registered (frontend TS registry, backend
  source registry, signatures, adapters),
- coverage counters derive from one source of truth,
- strict HTML/RSS/GitHub-release parsers: valid, malformed, empty, changed
  layout, duplicates, out-of-window entries,
- scheduler outcome classification never turns a fetch failure into "no changes",
- monitoring health states,
- SDK mapping shape and version verdicts.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from app.changelog import scheduler
from app.changelog.base import FetchError, ProviderAdapter, RawEntry
from app.changelog.parsers import FETCHERS
from app.changelog.sources import (
    ALL_PROVIDER_IDS,
    PROVIDER_SOURCES,
    PROVIDER_SOURCES_BY_ID,
    SOURCE_KINDS,
    STATUS_ACCESS_BLOCKED,
    STATUS_ACTIVE,
    STATUS_ERROR,
    STATUS_LIMITED,
    STATUS_NOT_VERIFIED,
    STATUS_PARSER_ERROR,
    STATUS_RATE_LIMITED,
    STATUS_SOURCE_NOT_FOUND,
    STATUS_TEMPORARILY_UNAVAILABLE,
    STATUS_TIMED_OUT,
)
from app.health.dependencies import (
    LATEST_MAJOR,
    PROVIDER_PACKAGES,
    check_dependencies,
    parse_manifests,
)
from app.signatures import API_SIGNATURES, MONITORED_APIS, PLANNED_APIS, status_for_api

REGISTRY_TS = Path(__file__).resolve().parents[2] / "frontend" / "lib" / "providers" / "registry.ts"


# ---------------------------------------------------------------------------
# Phase 2 - coverage consistency (one source of truth)
# ---------------------------------------------------------------------------
def test_exactly_44_providers():
    assert len(PROVIDER_SOURCES) == 44
    assert len(ALL_PROVIDER_IDS) == 44
    assert len(set(ALL_PROVIDER_IDS)) == 44


def test_monitored_apis_derived_from_sources():
    source_ids = {s.provider_id for s in PROVIDER_SOURCES}
    assert MONITORED_APIS == source_ids
    assert len(MONITORED_APIS) == 44


def test_planned_is_empty_because_every_signature_provider_has_a_source():
    assert PLANNED_APIS == set()


def test_signatures_cover_exactly_the_sources():
    assert set(API_SIGNATURES) == {s.provider_id for s in PROVIDER_SOURCES}


def test_every_provider_status_is_monitored():
    for pid in ALL_PROVIDER_IDS:
        assert status_for_api(pid) == "monitored"


def test_frontend_registry_matches_backend_registry():
    """The TS registry is the UI's source of truth; ids must match exactly."""
    ids = re.findall(r'^\s+id: "([a-z0-9]+)",', REGISTRY_TS.read_text(encoding="utf-8"), re.M)
    assert len(ids) == 44
    assert set(ids) == {s.provider_id for s in PROVIDER_SOURCES}


def test_every_source_is_complete_and_https():
    for s in PROVIDER_SOURCES:
        assert s.source_kind in SOURCE_KINDS
        assert s.changelog_url.startswith("https://")
        assert s.display_name
        if s.source_kind in ("RSS", "GITHUB_RELEASES"):
            assert s.feed_url and s.feed_url.startswith("https://")


def test_all_44_adapters_exist_and_match_provider():
    assert len(FETCHERS) == 44
    for pid, cls in FETCHERS.items():
        assert cls.provider_id == pid
        assert pid in PROVIDER_SOURCES_BY_ID


# ---------------------------------------------------------------------------
# Phase 3 - parser reliability (strict, no silent "no changes")
# ---------------------------------------------------------------------------
class FakeResponse:
    def __init__(self, text="", json_data=None):
        self.text = text
        self.content = text.encode("utf-8")
        self._json = json_data

    def json(self):
        if self._json is None:
            raise ValueError("no json")
        return self._json

    def raise_for_status(self):
        return None


def _adapter(pid: str) -> ProviderAdapter:
    return FETCHERS[pid](source=PROVIDER_SOURCES_BY_ID[pid])


def _patch_get(monkeypatch, adapter, response):
    monkeypatch.setattr(adapter, "_get", lambda url, headers=None: response)


RECENT = "2026-12-15"

HTML_OK = f"""
<html><body>
  <article><h2>Payment API field renamed</h2><a href="/changes/1">read</a><time datetime="{RECENT}">Dec 15</time></article>
  <article><h2>Checkout session update</h2><a href="/changes/2">read</a><time datetime="{RECENT}">Dec 15</time></article>
</body></html>
"""

HTML_NO_DATE = """
<html><body>
  <article><h2>Something changed</h2><a href="/changes/1">read</a></article>
  <article><h2>Something else changed</h2><a href="/changes/2">read</a></article>
</body></html>
"""

HTML_NO_BLOCKS = "<html><body><nav>menu</nav><p>plain page</p></body></html>"

HTML_OLD = """
<html><body>
  <article><h2>Old change</h2><a href="/changes/old">read</a><time datetime="2024-01-01">2024</time></article>
</body></html>
"""

HTML_DUPLICATE = f"""
<html><body>
  <article><h2>Same entry</h2><a href="/changes/1">read</a><time datetime="{RECENT}">Dec 15</time></article>
  <article><h2>Same entry again</h2><a href="/changes/1">read</a><time datetime="{RECENT}">Dec 15</time></article>
</body></html>
"""


def test_html_valid_page_parses(monkeypatch):
    a = _adapter("stripe")
    _patch_get(monkeypatch, a, FakeResponse(HTML_OK))
    entries = a.fetch_html_strict("https://docs.stripe.com/changelog", ["article"])
    assert len(entries) == 2
    assert all(isinstance(e, RawEntry) for e in entries)
    assert entries[0].url.startswith("https://docs.stripe.com/changes/1")


def test_html_blocks_without_dates_is_parser_error(monkeypatch):
    a = _adapter("stripe")
    _patch_get(monkeypatch, a, FakeResponse(HTML_NO_DATE))
    with pytest.raises(FetchError) as exc:
        a.fetch_html_strict("https://docs.stripe.com/changelog", ["article"])
    assert "no parseable dates" in str(exc.value)


def test_html_no_candidate_blocks_is_parser_error(monkeypatch):
    a = _adapter("stripe")
    _patch_get(monkeypatch, a, FakeResponse(HTML_NO_BLOCKS))
    with pytest.raises(FetchError) as exc:
        a.fetch_html_strict("https://docs.stripe.com/changelog", ["article"])
    assert "no candidate blocks" in str(exc.value)


def test_html_entries_outside_window_is_not_an_error(monkeypatch):
    a = _adapter("stripe")
    _patch_get(monkeypatch, a, FakeResponse(HTML_OLD))
    assert a.fetch_html_strict("https://docs.stripe.com/changelog", ["article"]) == []


def test_html_duplicate_links_are_deduped(monkeypatch):
    a = _adapter("stripe")
    _patch_get(monkeypatch, a, FakeResponse(HTML_DUPLICATE))
    assert len(a.fetch_html_strict("https://docs.stripe.com/changelog", ["article"])) == 1


RSS_OK = f"""<?xml version="1.0"?>
<rss version="2.0"><channel>
  <item><title>API update one</title><link>https://shopify.dev/changelog/1</link><guid>1</guid><pubDate>Tue, 15 Dec 2026 10:00:00 GMT</pubDate></item>
  <item><title>API update two</title><link>https://shopify.dev/changelog/2</link><guid>2</guid><pubDate>Tue, 15 Dec 2026 11:00:00 GMT</pubDate></item>
</channel></rss>"""

RSS_DUPLICATE = f"""<?xml version="1.0"?>
<rss version="2.0"><channel>
  <item><title>API update one</title><link>https://shopify.dev/changelog/1</link><guid>1</guid><pubDate>Tue, 15 Dec 2026 10:00:00 GMT</pubDate></item>
  <item><title>API update one (copy)</title><link>https://shopify.dev/changelog/1</link><guid>1</guid><pubDate>Tue, 15 Dec 2026 10:00:00 GMT</pubDate></item>
</channel></rss>"""


def test_rss_valid_feed(monkeypatch):
    a = _adapter("shopify")
    _patch_get(monkeypatch, a, FakeResponse(RSS_OK))
    assert len(a.fetch_rss_strict("https://shopify.dev/changelog/feed.xml")) == 2


def test_rss_non_feed_payload_is_error(monkeypatch):
    a = _adapter("shopify")
    _patch_get(monkeypatch, a, FakeResponse("<html><body>Not a feed</body></html>"))
    with pytest.raises(FetchError) as exc:
        a.fetch_rss_strict("https://shopify.dev/changelog/feed.xml")
    assert "unexpected feed payload" in str(exc.value)


def test_rss_duplicate_guids_are_deduped(monkeypatch):
    a = _adapter("shopify")
    _patch_get(monkeypatch, a, FakeResponse(RSS_DUPLICATE))
    assert len(a.fetch_rss_strict("https://shopify.dev/changelog/feed.xml")) == 1


def test_releases_bad_payload_is_error(monkeypatch):
    a = _adapter("redis")
    _patch_get(monkeypatch, a, FakeResponse(json_data={"message": "not a list"}))
    with pytest.raises(FetchError):
        a.fetch_github_releases("https://api.github.com/repos/redis/redis/releases", "redis/redis")


def test_releases_duplicate_ids_are_deduped(monkeypatch):
    a = _adapter("redis")
    payload = [
        {"id": 1, "name": "v1", "published_at": "2026-12-15T10:00:00Z", "html_url": "https://github.com/redis/redis/releases/1", "body": "x"},
        {"id": 1, "name": "v1 copy", "published_at": "2026-12-15T10:00:00Z", "html_url": "https://github.com/redis/redis/releases/1", "body": "x"},
    ]
    _patch_get(monkeypatch, a, FakeResponse(json_data=payload))
    assert len(a.fetch_github_releases("https://api.github.com/repos/redis/redis/releases", "redis/redis")) == 1


def test_raw_entry_invariant_rejects_incomplete():
    with pytest.raises(ValueError):
        RawEntry(external_id="1", title="", url="https://x", published_at="2026-12-15", summary="", source="s")


# ---------------------------------------------------------------------------
# Phase 4 - truthful outcomes and health states
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "error,expected",
    [
        ("timed out after 10s", STATUS_TIMED_OUT),
        ("404 not found", STATUS_SOURCE_NOT_FOUND),
        ("403 forbidden", STATUS_ACCESS_BLOCKED),
        ("401 unauthorized", STATUS_ACCESS_BLOCKED),
        ("429 too many requests", STATUS_RATE_LIMITED),
        ("parser error: no parseable dates", STATUS_PARSER_ERROR),
        ("503 service unavailable", STATUS_TEMPORARILY_UNAVAILABLE),
        ("boom", STATUS_ERROR),
    ],
)
def test_fetch_failures_are_never_no_changes(error, expected):
    outcome = scheduler._truthful_outcome("stripe", [], error)
    assert outcome == expected
    assert outcome != STATUS_LIMITED


def test_successful_outcomes():
    assert scheduler._truthful_outcome("stripe", [object()], None) == STATUS_ACTIVE
    assert scheduler._truthful_outcome("stripe", [], None) == STATUS_LIMITED


def test_health_mapping_is_honest():
    from app.changelog.router import _health_of
    assert _health_of(STATUS_ACTIVE) == "healthy"
    assert _health_of(STATUS_LIMITED) == "delayed"
    assert _health_of(STATUS_RATE_LIMITED) == "delayed"
    assert _health_of(STATUS_PARSER_ERROR) == "parsing_failed"
    assert _health_of(STATUS_TIMED_OUT) == "fetch_failed"
    assert _health_of(STATUS_ERROR) == "fetch_failed"
    assert _health_of(STATUS_NOT_VERIFIED) == "not_verified"
    assert _health_of("SOMETHING_UNKNOWN") == "not_verified"


def test_latest_events_failsoft_without_migration(monkeypatch):
    from app.changelog import router as changelog_router

    class BadDb:
        def rpc(self, *a, **k):
            raise RuntimeError("function does not exist")

    monkeypatch.setattr(changelog_router, "db", lambda: BadDb())
    assert changelog_router._latest_events() == ({}, False)


# ---------------------------------------------------------------------------
# Phase 5 - SDK mapping
# ---------------------------------------------------------------------------
def test_sdk_mapping_shape():
    assert len(PROVIDER_PACKAGES) == 15
    for provider, eco_map in PROVIDER_PACKAGES.items():
        assert eco_map, provider
        for eco, pkg in eco_map.items():
            assert eco in {"npm", "pip", "gem", "composer", "gomod"}
            assert pkg
            # Slashes are only legitimate for scoped npm names and
            # composer/go module paths.
            if "/" in pkg:
                assert eco in {"npm", "composer", "gomod"}, (provider, eco, pkg)


def test_latest_major_only_for_mapped_providers():
    assert set(LATEST_MAJOR) <= set(PROVIDER_PACKAGES)
    for provider, major in LATEST_MAJOR.items():
        assert isinstance(major, int) and major > 0, provider


def test_version_verdicts():
    manifests = {"package.json": '{"dependencies": {"stripe": "^17.5.0"}}'}
    stripe = [i for i in check_dependencies(manifests) if i.provider == "stripe"][0]
    assert stripe.status == "outdated" and stripe.latest == 18
    manifests = {"package.json": '{"dependencies": {"stripe": "18.2.0"}}'}
    assert [i for i in check_dependencies(manifests) if i.provider == "stripe"][0].status == "current"
    manifests = {"package.json": '{"dependencies": {"openai": "5.0.0"}}'}
    oai = [i for i in check_dependencies(manifests) if i.provider == "openai"][0]
    assert oai.status == "unknown_latest" and oai.latest is None


def test_manifest_formats_parsed():
    parsed = parse_manifests({
        "package.json": '{"dependencies": {"stripe": "18.0.0"}}',
        "requirements.txt": "openai==5.0.0\n",
        "go.mod": "module x\nrequire github.com/stripe/stripe-go/v72 v72.20.0\n",
    })
    assert {"npm", "pip", "gomod"} <= set(parsed)


# ---------------------------------------------------------------------------
# Controlled HTTP retries
# ---------------------------------------------------------------------------
def _fake_session(statuses):
    import requests as _requests

    calls = {"n": 0}

    class Session:
        def get(self, url, timeout=None, headers=None):
            calls["n"] += 1
            code = statuses[min(calls["n"], len(statuses)) - 1]
            resp = type("R", (), {"status_code": code})()

            def raise_for_status(_self=resp):
                if _self.status_code >= 400:
                    err = _requests.HTTPError(f"{_self.status_code}")
                    err.response = _self
                    raise err
            resp.raise_for_status = raise_for_status
            return resp

    return Session(), calls


def test_get_retries_transient_then_succeeds(monkeypatch):
    a = _adapter("stripe")
    session, calls = _fake_session([500, 200])
    a.session = session
    monkeypatch.setattr("app.changelog.base.time.sleep", lambda _s: None)
    resp = a._get("https://docs.stripe.com/changelog")
    assert resp.status_code == 200
    assert calls["n"] == 2


def test_get_does_not_retry_404(monkeypatch):
    a = _adapter("stripe")
    session, calls = _fake_session([404, 200])
    a.session = session
    monkeypatch.setattr("app.changelog.base.time.sleep", lambda _s: None)
    with pytest.raises(FetchError):
        a._get("https://docs.stripe.com/changelog")
    assert calls["n"] == 1


def test_get_retries_are_bounded(monkeypatch):
    a = _adapter("stripe")
    session, calls = _fake_session([500, 500, 200])
    a.session = session
    monkeypatch.setattr("app.changelog.base.time.sleep", lambda _s: None)
    with pytest.raises(FetchError):
        a._get("https://docs.stripe.com/changelog")
    assert calls["n"] == a.HTTP_RETRY_ATTEMPTS


def test_ssrf_guard_rejects_foreign_host_without_network():
    a = _adapter("stripe")
    with pytest.raises(FetchError):
        a._get("https://evil.example.com/steal")
