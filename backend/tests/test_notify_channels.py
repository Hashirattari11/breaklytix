"""Tests for Discord/Teams notification channels (validation, payloads, retries, dedupe)."""
import pytest

from app import notify_channels as nc


# ---------------------------------------------------------------------------
# URL validation / SSRF
# ---------------------------------------------------------------------------
def test_valid_discord_webhook():
    url = "https://discord.com/api/webhooks/123456789/abcdef"
    assert nc.validate_webhook_url("discord", url) == url


def test_valid_teams_workflow_webhook():
    url = "https://prod-12.westus.logic.azure.com/workflows/abc/triggers/manual"
    assert nc.validate_webhook_url("teams", url) == url


def test_valid_teams_legacy_connector():
    url = "https://outlook.webhook.office.com/webhookb2/abc@def/IncomingWebhook/token"
    assert nc.validate_webhook_url("teams", url) == url


@pytest.mark.parametrize(
    "channel,url",
    [
        ("discord", "http://discord.com/api/webhooks/1/x"),          # not https
        ("discord", "https://evil.example.com/api/webhooks/1/x"),    # wrong host
        ("discord", "https://discord.com/not-a-webhook"),             # wrong path
        ("discord", "https://user:pass@discord.com/api/webhooks/1/x"),  # credentials
        ("discord", "https://discord.com:8443/api/webhooks/1/x"),     # custom port
        ("teams", "https://evil.example.com/webhook"),                # wrong host
        ("teams", "https://localhost/webhook"),                       # SSRF target
        ("teams", "https://127.0.0.1/webhook"),                       # SSRF target
        ("slack", "https://discord.com/api/webhooks/1/x"),            # unknown channel
        ("discord", "not a url"),
    ],
)
def test_invalid_webhooks_rejected(channel, url):
    with pytest.raises(nc.ChannelError):
        nc.validate_webhook_url(channel, url)


def test_mask_webhook_hides_token():
    masked = nc.mask_webhook("https://discord.com/api/webhooks/123456789/super-secret-token")
    assert "super-secret-token" not in masked
    assert "discord.com" in masked
    assert masked.endswith("oken")


# ---------------------------------------------------------------------------
# Severity + payloads
# ---------------------------------------------------------------------------
def test_severity_threshold():
    assert nc.severity_at_least("critical", "warning")
    assert nc.severity_at_least("warning", "warning")
    assert not nc.severity_at_least("info", "warning")


def test_discord_payload_shape():
    p = nc.build_discord_payload(title="T", text="Body", severity="critical", link="https://breaklytix.site")
    assert p["embeds"][0]["title"] == "T"
    assert p["embeds"][0]["description"] == "Body"
    assert p["embeds"][0]["url"] == "https://breaklytix.site"
    assert p["embeds"][0]["color"] == 0xD33A3A


def test_teams_payload_is_adaptive_card():
    p = nc.build_teams_payload(title="T", text="Body", severity="warning")
    att = p["attachments"][0]
    assert att["contentType"] == "application/vnd.microsoft.card.adaptive"
    card = att["content"]
    assert card["type"] == "AdaptiveCard"
    assert any(b.get("text") == "Body" for b in card["body"])


# ---------------------------------------------------------------------------
# Retries
# ---------------------------------------------------------------------------
class _FakeResponse:
    def __init__(self, status, headers=None):
        self.status_code = status
        self.headers = headers or {}


def test_send_webhook_retries_then_succeeds(monkeypatch):
    calls = {"n": 0}

    class FakeClient:
        def __init__(self, *a, **k): ...
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def post(self, url, json):
            calls["n"] += 1
            return _FakeResponse(500 if calls["n"] == 1 else 204)

    monkeypatch.setattr(nc.httpx, "Client", FakeClient)
    monkeypatch.setattr(nc.time, "sleep", lambda _s: None)
    status, error, attempts = nc.send_webhook("discord", "https://discord.com/api/webhooks/1/x", {})
    assert status == 204 and error is None and attempts == 2


def test_send_webhook_does_not_retry_4xx(monkeypatch):
    calls = {"n": 0}

    class FakeClient:
        def __init__(self, *a, **k): ...
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def post(self, url, json):
            calls["n"] += 1
            return _FakeResponse(404)

    monkeypatch.setattr(nc.httpx, "Client", FakeClient)
    status, error, attempts = nc.send_webhook("teams", "https://x.webhook.office.com/y", {})
    assert status == 404 and error == "HTTP 404" and attempts == 1
    assert calls["n"] == 1


# ---------------------------------------------------------------------------
# Deliver: filtering, dedupe, history
# ---------------------------------------------------------------------------
def _patch_delivery_deps(monkeypatch, *, already=False, status=204):
    recorded = []
    monkeypatch.setattr(nc, "_already_delivered", lambda *a: already)
    monkeypatch.setattr(nc, "_record_delivery", lambda **kw: recorded.append(kw))
    monkeypatch.setattr(nc, "send_webhook", lambda *a, **k: (status, None, 1))
    return recorded


def test_deliver_skips_below_severity(monkeypatch):
    recorded = _patch_delivery_deps(monkeypatch)
    res = nc.deliver(user_id="u", channel="discord", webhook_url="https://discord.com/api/webhooks/1/x",
                     min_severity="critical", event_key="e1", severity="warning", title="t", text="x")
    assert res.status == "skipped"
    assert recorded == []


def test_deliver_dedupes_event(monkeypatch):
    recorded = _patch_delivery_deps(monkeypatch, already=True)
    res = nc.deliver(user_id="u", channel="teams", webhook_url="https://x.webhook.office.com/y",
                     min_severity="info", event_key="e1", severity="critical", title="t", text="x")
    assert res.status == "duplicate"
    assert recorded == []


def test_deliver_sends_and_records(monkeypatch):
    recorded = _patch_delivery_deps(monkeypatch)
    res = nc.deliver(user_id="u", channel="discord", webhook_url="https://discord.com/api/webhooks/1/x",
                     min_severity="warning", event_key="e1", severity="critical", title="t", text="x")
    assert res.status == "sent"
    assert recorded and recorded[0]["status"] == "sent"
    assert recorded[0]["event_key"] == "e1"


def test_deliver_records_failure(monkeypatch):
    recorded = _patch_delivery_deps(monkeypatch, status=500)
    res = nc.deliver(user_id="u", channel="discord", webhook_url="https://discord.com/api/webhooks/1/x",
                     min_severity="warning", event_key="e2", severity="warning", title="t", text="x")
    assert res.status == "failed"
    assert recorded[0]["status"] == "failed"


def test_deliver_to_user_failsoft_when_db_missing(monkeypatch):
    def boom():
        raise RuntimeError("no db")
    monkeypatch.setattr(nc, "db", boom)
    assert nc.deliver_to_user("u", event_key="e", severity="critical", title="t", text="x") == []


# ---------------------------------------------------------------------------
# Alert pipeline hook (Feature 4 end-to-end wiring)
# ---------------------------------------------------------------------------
def test_channel_severity_mapping():
    from app.alerts import _channel_severity
    assert _channel_severity({"severity": "CRITICAL"}, "high") == "critical"
    assert _channel_severity({"severity": "HIGH"}, "high") == "warning"
    assert _channel_severity({"severity": "MEDIUM"}, "high") == "warning"
    assert _channel_severity({}, "low") == "info"


def test_try_channel_alerts_forwards_and_never_raises(monkeypatch):
    from app import alerts
    seen = {}
    monkeypatch.setattr(nc, "deliver_to_user", lambda uid, **kw: seen.update({"uid": uid, **kw}) or [])
    alerts._try_channel_alerts(
        {"user_id": "u1", "id": "r1", "full_name": "acme/app"},
        {"id": "e1", "api_name": "stripe", "description": "Removed field", "source_url": "https://docs.stripe.com", "severity": "HIGH"},
        "high",
    )
    assert seen["uid"] == "u1"
    assert seen["event_key"] == "alert:e1:r1"
    assert seen["severity"] == "warning"
    assert "Stripe" in seen["title"]
    assert "https://docs.stripe.com" in seen["text"]


def test_try_channel_alerts_swallows_errors(monkeypatch):
    from app import alerts

    def boom(*a, **k):
        raise RuntimeError("channel down")

    monkeypatch.setattr(nc, "deliver_to_user", boom)
    alerts._try_channel_alerts({"user_id": "u", "id": "r", "full_name": "a/b"}, {"id": "e"}, "high")
