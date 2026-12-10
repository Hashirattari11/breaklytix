"""Tests for GitHub PR analysis pure logic and webhook signature handling."""
import hashlib
import hmac

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app import github_pr as gp
from app.config import settings
from app.routers import github_webhooks as wh


# ---------------------------------------------------------------------------
# Signature
# ---------------------------------------------------------------------------
def _sig(secret: str, payload: bytes) -> str:
    return "sha256=" + hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()


def test_signature_valid():
    payload = b'{"action":"opened"}'
    assert gp.verify_signature(payload, _sig("s3cret", payload), "s3cret")


def test_signature_invalid_or_missing():
    payload = b"body"
    assert not gp.verify_signature(payload, _sig("other", payload), "s3cret")
    assert not gp.verify_signature(payload, None, "s3cret")
    assert not gp.verify_signature(payload, "sha1=abc", "s3cret")
    assert not gp.verify_signature(payload, _sig("s3cret", payload), "")  # no secret -> fail closed


# ---------------------------------------------------------------------------
# Patch parsing
# ---------------------------------------------------------------------------
PATCH = """@@ -1,4 +1,6 @@
 import stripe
-const x = 1;
+const stripe = require('stripe')(key);
+await stripe.checkout.sessions.create({});
 context
@@ -20,2 +22,3 @@
 unchanged
+const openai = new OpenAI();
"""


def test_added_lines_tracks_new_line_numbers():
    added = gp.added_lines_from_patch(PATCH)
    by_text = {text: n for n, text in added}
    assert by_text["const stripe = require('stripe')(key);"] == 2
    assert by_text["await stripe.checkout.sessions.create({});"] == 3
    assert by_text["const openai = new OpenAI();"] == 23
    assert all(not t.startswith("-") for _, t in added)


def test_scan_patch_detects_real_providers_with_line_numbers():
    dets = gp.scan_patch("src/pay.js", PATCH)
    providers = {(d.api_name, d.line_number) for d in dets}
    assert ("stripe", 2) in providers
    assert ("openai", 23) in providers


def test_scan_patch_empty_patch():
    assert gp.scan_patch("a.py", None) == []
    assert gp.scan_patch("a.py", "") == []


# ---------------------------------------------------------------------------
# SDK version changes
# ---------------------------------------------------------------------------
def test_detect_sdk_version_change_pair():
    files = [{
        "filename": "package.json",
        "patch": '@@ -5,4 +5,4 @@\n-    "stripe": "^17.5.0",\n+    "stripe": "^18.2.0",\n',
    }]
    changes = gp.detect_sdk_version_changes(files)
    assert len(changes) == 1
    assert changes[0]["package"] == "stripe"
    assert changes[0]["old"] == "17.5.0"
    assert changes[0]["new"] == "18.2.0"


def test_detect_sdk_version_ignores_new_dependency_without_old():
    files = [{"filename": "requirements.txt", "patch": '@@ -1,1 +1,2 @@\n+stripe==18.0.0\n'}]
    assert gp.detect_sdk_version_changes(files) == []


def test_detect_sdk_version_ignores_non_manifest():
    files = [{"filename": "src/x.py", "patch": '@@ -1 +1 @@\n-stripe = "17"\n+stripe = "18"\n'}]
    assert gp.detect_sdk_version_changes(files) == []


# ---------------------------------------------------------------------------
# Comment + status
# ---------------------------------------------------------------------------
def _detection(line="const k = 'sk_live_abcdefghijklmnop1234';\nstripe.checkout()"):
    from app.detection import Detection
    return Detection(api_name="stripe", file_path="src/a.js", line_number=7, matched_snippet=line)


def test_comment_has_marker_and_redacts_secrets():
    body = gp.build_comment(
        repo_full_name="acme/app",
        detections=[_detection()],
        risks=[],
        sdk_changes=[],
    )
    assert gp.COMMENT_MARKER in body
    assert "sk_live_abcdefghijklmnop1234" not in body
    assert "••••••" in body


def test_comment_empty_state_is_honest():
    body = gp.build_comment(repo_full_name="acme/app", detections=[], risks=[], sdk_changes=[])
    assert "No supported API usage was detected" in body
    assert "does not prove the change is safe" in body


@pytest.mark.parametrize(
    "fail_on,expected",
    [
        ("none", "success"),
        ("any", "failure"),
        ("sdk", "failure"),
        ("notice", "failure"),
        ("breaking", "failure"),
    ],
)
def test_status_policy(fail_on, expected):
    risks = [{"change_type": "BREAKING_CHANGE"}]
    state, _ = gp.status_state(risks, [{"package": "stripe"}], [_detection()], fail_on)
    assert state == expected


def test_status_policy_breaking_not_present():
    state, _ = gp.status_state([{"change_type": "DEPRECATION"}], [], [], "breaking")
    assert state == "success"


# ---------------------------------------------------------------------------
# Webhook endpoint (signature enforced)
# ---------------------------------------------------------------------------
@pytest.fixture()
def client():
    app = FastAPI()
    app.include_router(wh.router)
    return TestClient(app)


def test_webhook_rejects_without_secret(client, monkeypatch):
    monkeypatch.setattr(settings, "github_webhook_secret", "")
    res = client.post("/webhooks/github", json={"action": "opened"}, headers={"X-GitHub-Event": "pull_request"})
    assert res.status_code == 503


def test_webhook_rejects_bad_signature(client, monkeypatch):
    monkeypatch.setattr(settings, "github_webhook_secret", "s3cret")
    res = client.post(
        "/webhooks/github",
        content=b'{"action":"opened"}',
        headers={"X-GitHub-Event": "pull_request", "X-Hub-Signature-256": "sha256=deadbeef"},
    )
    assert res.status_code == 401


def test_webhook_ping_with_valid_signature(client, monkeypatch):
    monkeypatch.setattr(settings, "github_webhook_secret", "s3cret")
    body = b'{"zen":"hi"}'
    res = client.post(
        "/webhooks/github",
        content=body,
        headers={
            "X-GitHub-Event": "ping",
            "X-Hub-Signature-256": _sig("s3cret", body),
            "Content-Type": "application/json",
        },
    )
    assert res.status_code == 200
    assert res.json()["event"] == "ping"


def test_webhook_ignores_other_events(client, monkeypatch):
    monkeypatch.setattr(settings, "github_webhook_secret", "s3cret")
    body = b'{"action":"created"}'
    res = client.post(
        "/webhooks/github",
        content=body,
        headers={
            "X-GitHub-Event": "issues",
            "X-Hub-Signature-256": _sig("s3cret", body),
            "Content-Type": "application/json",
        },
    )
    assert res.status_code == 200
    assert res.json()["handled"] is False


def test_webhook_duplicate_delivery_is_not_reprocessed(client, monkeypatch):
    monkeypatch.setattr(settings, "github_webhook_secret", "s3cret")
    monkeypatch.setattr(wh, "_claim_delivery", lambda *a: False)
    monkeypatch.setattr(wh, "get_installation_access_token", lambda *a: pytest.fail("must not run"))
    payload = {
        "action": "opened",
        "repository": {"full_name": "acme/app", "private": False},
        "pull_request": {"number": 1, "head": {"sha": "abc"}},
        "installation": {"id": 1},
    }
    import json
    body = json.dumps(payload).encode()
    res = client.post(
        "/webhooks/github",
        content=body,
        headers={
            "X-GitHub-Event": "pull_request",
            "X-Hub-Signature-256": _sig("s3cret", body),
            "X-GitHub-Delivery": "delivery-1",
            "Content-Type": "application/json",
        },
    )
    assert res.status_code == 200
    assert res.json()["reason"] == "duplicate delivery"
