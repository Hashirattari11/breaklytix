"""Tests for the public API changelog hub."""
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.changelog.sources import PROVIDER_SOURCES
from app.routers import changelog_public as cp


@pytest.fixture()
def client():
    app = FastAPI()
    app.include_router(cp.router)
    return TestClient(app)


class _FailDb:
    def table(self, *a, **k):
        raise RuntimeError("db down")


def test_provider_list_is_from_registry(client):
    data = client.get("/changelog/providers").json()
    assert data["total"] == len(PROVIDER_SOURCES)
    ids = {p["provider"] for p in data["providers"]}
    assert {"openai", "stripe", "twilio", "shopify"} <= ids
    for p in data["providers"]:
        assert p["changelog_url"].startswith("https://")
        assert p["monitored"] is True


def test_unknown_provider_404(client):
    assert client.get("/changelog/providers/does-not-exist").status_code == 404


def test_provider_metadata_present(client, monkeypatch):
    monkeypatch.setattr(cp, "db", lambda: _FailDb())
    res = client.get("/changelog/providers/stripe")
    assert res.status_code == 200
    data = res.json()
    assert data["provider"]["name"] == "Stripe"
    assert data["provider"]["changelog_url"].startswith("https://docs.stripe.com")


def test_db_failure_is_honest_empty_state(client, monkeypatch):
    monkeypatch.setattr(cp, "db", lambda: _FailDb())
    data = client.get("/changelog/providers/openai").json()
    assert data["entries"] == []
    assert data["history_available"] is False
    assert "No verified entries stored yet" in data["note"]
    assert data["breaking_count"] == 0


class _FakeTable:
    def __init__(self, rows): self._rows = rows
    def select(self, *a, **k): return self
    def eq(self, *a, **k): return self
    def order(self, *a, **k): return self
    def limit(self, *a, **k): return self
    def execute(self):
        class R: pass
        r = R(); r.data = self._rows; return r


class _OkDb:
    def __init__(self, rows): self._rows = rows
    def table(self, *a, **k): return _FakeTable(self._rows)


def test_entries_are_classified_and_do_not_leak_internal_fields(client, monkeypatch):
    rows = [
        {"id": "1", "api_name": "stripe", "change_type": "BREAKING_CHANGE",
         "description": "Removed charge.source", "source_url": "https://docs.stripe.com/changelog",
         "detected_at": "2026-12-01T00:00:00Z", "old_value": "source", "new_value": None,
         "content_hash": "SECRET-HASH", "processed_at": "x"},
        {"id": "2", "api_name": "stripe", "change_type": "DEPRECATION",
         "description": "Deprecated field", "source_url": "https://docs.stripe.com/changelog",
         "detected_at": "2026-11-01T00:00:00Z", "old_value": None, "new_value": None},
    ]
    monkeypatch.setattr(cp, "db", lambda: _OkDb(rows))
    data = client.get("/changelog/providers/stripe").json()
    assert len(data["entries"]) == 2
    assert data["breaking_count"] == 1
    assert data["deprecation_count"] == 1
    assert data["entries"][0]["classification"] == "breaking"
    assert data["entries"][0]["new_value"] is None  # no invented date/value
    assert "content_hash" not in data["entries"][0]
    assert "processed_at" not in data["entries"][0]


def test_cache_headers_present(client, monkeypatch):
    monkeypatch.setattr(cp, "db", lambda: _FailDb())
    res = client.get("/changelog/providers/twilio")
    assert "max-age" in (res.headers.get("cache-control") or "")


# ---------------------------------------------------------------------------
# Boilerplate cleaning (no invented wording)
# ---------------------------------------------------------------------------
def test_clean_entry_text_strips_html_and_navigation():
    raw = '<div class=""><p>We released a security update. <strong>Upgrade now.</strong></p></div>'
    assert cp.clean_entry_text(raw) == "We released a security update. Upgrade now."


def test_clean_entry_text_keeps_actual_notice():
    raw = ("Changelog Keep track of changes and upgrades to the Stripe API. "
           "Ask about this page Copy for LLM View as Markdown Install tools "
           "Learn what's changing in Dahlia 2026-08-26.dahlia Payments Adds support for X")
    out = cp.clean_entry_text(raw)
    assert out.startswith("Dahlia 2026-08-26")
    assert "Copy for LLM" not in out
    assert "Ask about this page" not in out
    assert "Adds support for X" in out


def test_clean_entry_text_strips_logo_and_date_prefix():
    raw = "Twilio Verify logo Aug 19, 2026 Verify tightens fraud prevention geo permissions"
    assert cp.clean_entry_text(raw).startswith("Verify tightens fraud prevention")

