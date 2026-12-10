"""Discord and Microsoft Teams notification channels.

Design rules
------------
- Webhook URLs are credentials: validated strictly, stored encrypted
  (Fernet via ``crypto.get_cipher``), never logged, never returned unmasked.
- SSRF protection: only official https hosts for each channel are accepted.
  No localhost, private IPs, userinfo, ports, or arbitrary domains.
- Deliveries are idempotent per ``event_key`` (a DB unique index plus a
  pre-check), so a retried alert never spams a channel.
- Retries only on transient failures (network errors, 429, 5xx), with a
  bounded attempt count. A 4xx (bad webhook) is not retried.
- Every attempt is recorded in ``notification_deliveries`` when the table
  exists; a missing table degrades to a returned status, never an exception.

Microsoft Teams: classic Office 365 connectors are being retired. The
currently supported mechanism is a Teams Workflow webhook (Power Automate),
which accepts an Adaptive Card payload. Both the legacy ``*.webhook.office.com``
URL and the Workflow hosts are accepted so an operator can use whichever
their tenant currently supports.
"""
from __future__ import annotations

import time
from dataclasses import dataclass
from urllib.parse import urlparse

import httpx

from .crypto import get_cipher
from .db import db

SEVERITIES = ("info", "warning", "critical")
_SEVERITY_RANK = {name: i for i, name in enumerate(SEVERITIES)}

CHANNELS = ("discord", "teams")

# Official hosts only (SSRF allow-list).
_DISCORD_HOSTS = {"discord.com", "discordapp.com", "ptb.discord.com", "canary.discord.com"}
_TEAMS_HOST_SUFFIXES = (
    ".webhook.office.com",
    ".powerautomate.com",
    ".logic.azure.com",
)

_MAX_WEBHOOK_LEN = 500


class ChannelError(ValueError):
    """Invalid channel configuration (safe message for the client)."""


@dataclass
class DeliveryResult:
    channel: str
    status: str          # "sent" | "skipped" | "failed" | "duplicate"
    attempts: int
    http_status: int | None = None
    error: str | None = None


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------
def validate_webhook_url(channel: str, raw: str) -> str:
    """Return the normalized URL or raise ChannelError.

    Only https, official hosts, no credentials/query tricks beyond the path.
    """
    if channel not in CHANNELS:
        raise ChannelError(f"Unsupported channel '{channel}'.")
    url = (raw or "").strip()
    if not url or len(url) > _MAX_WEBHOOK_LEN:
        raise ChannelError("Webhook URL is missing or too long.")
    try:
        parsed = urlparse(url)
    except ValueError as exc:
        raise ChannelError("Webhook URL is not valid.") from exc
    if parsed.scheme != "https":
        raise ChannelError("Webhook URL must use https.")
    if parsed.username or parsed.password:
        raise ChannelError("Webhook URL must not contain credentials.")
    host = (parsed.hostname or "").lower()
    if not host:
        raise ChannelError("Webhook URL has no host.")
    if channel == "discord":
        if host not in _DISCORD_HOSTS:
            raise ChannelError("Discord webhook must be a discord.com URL.")
        if not parsed.path.startswith("/api/webhooks/"):
            raise ChannelError("Discord webhook path must start with /api/webhooks/.")
    else:
        if not any(host.endswith(suffix) for suffix in _TEAMS_HOST_SUFFIXES):
            raise ChannelError(
                "Teams webhook must be an official *.webhook.office.com or "
                "*.powerautomate.com workflow URL."
            )
    if parsed.port and parsed.port != 443:
        raise ChannelError("Webhook URL must not use a custom port.")
    return url


def mask_webhook(url: str) -> str:
    """Show only the host and last 4 characters of a stored webhook."""
    try:
        host = urlparse(url).hostname or "webhook"
    except ValueError:
        host = "webhook"
    tail = url[-4:] if len(url) >= 4 else "****"
    return f"https://{host}/…{tail}"


def severity_at_least(severity: str, minimum: str) -> bool:
    """True when `severity` is at or above the configured minimum."""
    return _SEVERITY_RANK.get(severity, 0) >= _SEVERITY_RANK.get(minimum, 0)


# ---------------------------------------------------------------------------
# Payloads (no user code, no secrets, no invented data)
# ---------------------------------------------------------------------------
def _severity_color(severity: str) -> int:
    # Discord embeds use decimal colour ints.
    return {"critical": 0xD33A3A, "warning": 0xE0A100, "info": 0x4D7C0F}.get(severity, 0x4D7C0F)


def build_discord_payload(*, title: str, text: str, severity: str, link: str | None = None) -> dict:
    embed: dict = {
        "title": title[:256],
        "description": text[:3800],
        "color": _severity_color(severity),
        "footer": {"text": f"Breaklytix · {severity}"},
    }
    if link:
        embed["url"] = link
    return {"embeds": [embed]}


def build_teams_payload(*, title: str, text: str, severity: str, link: str | None = None) -> dict:
    """Adaptive Card wrapped for Teams Workflows (and legacy connectors)."""
    body: list[dict] = [
        {"type": "TextBlock", "text": f"Breaklytix · {severity.upper()}", "weight": "Bolder", "size": "Small"},
        {"type": "TextBlock", "text": title, "weight": "Bolder", "wrap": True},
        {"type": "TextBlock", "text": text, "wrap": True},
    ]
    actions = []
    if link:
        actions.append({"type": "Action.OpenUrl", "title": "Open Breaklytix", "url": link})
    card: dict = {
        "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
        "type": "AdaptiveCard",
        "version": "1.4",
        "body": body,
    }
    if actions:
        card["actions"] = actions
    return {
        "type": "message",
        "attachments": [
            {
                "contentType": "application/vnd.microsoft.card.adaptive",
                "contentUrl": None,
                "content": card,
            }
        ],
    }


def build_payload(channel: str, *, title: str, text: str, severity: str, link: str | None = None) -> dict:
    if channel == "discord":
        return build_discord_payload(title=title, text=text, severity=severity, link=link)
    return build_teams_payload(title=title, text=text, severity=severity, link=link)


# ---------------------------------------------------------------------------
# Transport with bounded retries
# ---------------------------------------------------------------------------
_RETRYABLE_STATUS = {429, 500, 502, 503, 504}


def send_webhook(
    channel: str,
    webhook_url: str,
    payload: dict,
    *,
    attempts: int = 3,
    timeout: float = 8.0,
    backoff: float = 0.4,
) -> tuple[int | None, str | None, int]:
    """POST the payload. Returns (http_status, error, attempt_count).

    Never raises for transport errors; the caller records the outcome.
    """
    last_status: int | None = None
    last_error: str | None = None
    for attempt in range(1, attempts + 1):
        try:
            with httpx.Client(timeout=timeout, follow_redirects=False) as client:
                res = client.post(webhook_url, json=payload)
            last_status = res.status_code
            if 200 <= res.status_code < 300:
                return res.status_code, None, attempt
            if res.status_code not in _RETRYABLE_STATUS:
                # Bad webhook URL / revoked webhook: retrying cannot help.
                return res.status_code, f"HTTP {res.status_code}", attempt
            last_error = f"HTTP {res.status_code}"
            if res.status_code == 429:
                retry_after = res.headers.get("retry-after")
                try:
                    wait = min(float(retry_after), 5.0) if retry_after else backoff
                except ValueError:
                    wait = backoff
            else:
                wait = backoff
        except httpx.HTTPError as exc:
            last_error = exc.__class__.__name__
            wait = backoff
        if attempt < attempts:
            time.sleep(wait * attempt)
    return last_status, last_error, attempts


# ---------------------------------------------------------------------------
# Delivery history (fail-soft: schema may not be migrated yet)
# ---------------------------------------------------------------------------
def _record_delivery(
    *, user_id: str, channel: str, event_key: str | None, severity: str,
    status: str, attempts: int, http_status: int | None, error: str | None,
) -> None:
    try:
        db().table("notification_deliveries").insert({
            "user_id": user_id,
            "channel": channel,
            "event_key": event_key,
            "severity": severity,
            "status": status,
            "attempts": attempts,
            "http_status": http_status,
            "error": (error or "")[:300] or None,
        }).execute()
    except Exception:
        # Missing table or transient DB error must never fail the alert path.
        pass


def _already_delivered(user_id: str, channel: str, event_key: str) -> bool:
    if not event_key:
        return False
    try:
        rows = (
            db().table("notification_deliveries")
            .select("id")
            .eq("user_id", user_id)
            .eq("channel", channel)
            .eq("event_key", event_key)
            .eq("status", "sent")
            .limit(1)
            .execute()
            .data
        )
        return bool(rows)
    except Exception:
        return False


def deliver(
    *,
    user_id: str,
    channel: str,
    webhook_url: str,
    min_severity: str,
    event_key: str | None,
    severity: str,
    title: str,
    text: str,
    link: str | None = None,
) -> DeliveryResult:
    """Deliver one alert to one channel with dedupe, filtering and history."""
    if severity not in SEVERITIES:
        severity = "info"
    if not severity_at_least(severity, min_severity):
        return DeliveryResult(channel=channel, status="skipped", attempts=0)
    if _already_delivered(user_id, channel, event_key or ""):
        return DeliveryResult(channel=channel, status="duplicate", attempts=0)

    payload = build_payload(channel, title=title, text=text, severity=severity, link=link)
    http_status, error, attempts = send_webhook(channel, webhook_url, payload)
    ok = http_status is not None and 200 <= http_status < 300
    status = "sent" if ok else "failed"
    _record_delivery(
        user_id=user_id, channel=channel, event_key=event_key, severity=severity,
        status=status, attempts=attempts, http_status=http_status, error=error,
    )
    return DeliveryResult(
        channel=channel, status=status, attempts=attempts,
        http_status=http_status, error=error,
    )


def deliver_to_user(
    user_id: str,
    *,
    event_key: str | None,
    severity: str,
    title: str,
    text: str,
    link: str | None = None,
) -> list[DeliveryResult]:
    """Fan out one event to every enabled channel of this user.

    A DB error returns an empty list (fail-soft) rather than raising into the
    alert pipeline.
    """
    try:
        rows = (
            db().table("notification_channels")
            .select("channel,webhook_url,min_severity,enabled")
            .eq("user_id", user_id)
            .eq("enabled", True)
            .execute()
            .data
            or []
        )
    except Exception:
        return []

    results: list[DeliveryResult] = []
    cipher = get_cipher()
    for row in rows:
        try:
            url = cipher.decrypt(row["webhook_url"])
        except Exception:
            results.append(DeliveryResult(channel=row.get("channel", "?"), status="failed", attempts=0, error="undecryptable webhook"))
            continue
        results.append(
            deliver(
                user_id=user_id,
                channel=row["channel"],
                webhook_url=url,
                min_severity=row.get("min_severity") or "warning",
                event_key=event_key,
                severity=severity,
                title=title,
                text=text,
                link=link,
            )
        )
    return results
