"""Notification channel management: Discord and Microsoft Teams webhooks.

Slack has its own OAuth integration (routers/slack.py). These channels are
webhook-based and stored encrypted; the API never returns a full webhook URL.
Every route is authenticated and scoped to the calling user.
"""
from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from ..crypto import get_cipher
from ..db import db
from ..deps import get_current_user_id
from ..notify_channels import (
    CHANNELS,
    SEVERITIES,
    ChannelError,
    build_payload,
    deliver,
    mask_webhook,
    send_webhook,
    validate_webhook_url,
)

router = APIRouter(prefix="/channels", tags=["channels"])

ChannelName = Literal["discord", "teams"]
SeverityName = Literal["info", "warning", "critical"]


class ChannelConnectIn(BaseModel):
    channel: ChannelName
    webhook_url: str = Field(min_length=10, max_length=500)
    min_severity: SeverityName = "warning"


class ChannelOut(BaseModel):
    channel: str
    webhook_masked: str
    min_severity: str
    enabled: bool
    created_at: str | None = None


class ChannelTestOut(BaseModel):
    channel: str
    ok: bool
    http_status: int | None = None
    error: str | None = None


def _channel_out(row: dict) -> ChannelOut:
    try:
        url = get_cipher().decrypt(row["webhook_url"])
        masked = mask_webhook(url)
    except Exception:
        masked = "https://…(unreadable)"
    return ChannelOut(
        channel=row["channel"],
        webhook_masked=masked,
        min_severity=row.get("min_severity") or "warning",
        enabled=bool(row.get("enabled", True)),
        created_at=row.get("created_at"),
    )


@router.get("", response_model=list[ChannelOut])
def list_channels(user_id: str = Depends(get_current_user_id)) -> list[ChannelOut]:
    try:
        rows = (
            db().table("notification_channels")
            .select("channel,webhook_url,min_severity,enabled,created_at")
            .eq("user_id", user_id)
            .order("channel")
            .execute()
            .data
            or []
        )
    except Exception:
        # Table not migrated yet: an honest empty list, not a 500.
        return []
    return [_channel_out(r) for r in rows]


@router.post("", response_model=ChannelOut)
def connect_channel(
    body: ChannelConnectIn,
    user_id: str = Depends(get_current_user_id),
) -> ChannelOut:
    try:
        url = validate_webhook_url(body.channel, body.webhook_url)
    except ChannelError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    encrypted = get_cipher().encrypt(url)
    try:
        rows = (
            db().table("notification_channels")
            .upsert(
                {
                    "user_id": user_id,
                    "channel": body.channel,
                    "webhook_url": encrypted,
                    "min_severity": body.min_severity,
                    "enabled": True,
                },
                on_conflict="user_id,channel",
            )
            .execute()
            .data
            or []
        )
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="Notification channels are not available yet (database migration pending).",
        ) from exc
    return _channel_out(rows[0] if rows else {"channel": body.channel, "webhook_url": encrypted, "min_severity": body.min_severity, "enabled": True})


@router.delete("/{channel}", status_code=204)
def disconnect_channel(channel: str, user_id: str = Depends(get_current_user_id)) -> None:
    if channel not in CHANNELS:
        raise HTTPException(status_code=404, detail="Unknown channel")
    try:
        db().table("notification_channels").delete().eq("user_id", user_id).eq("channel", channel).execute()
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Notification channels are not available yet.") from exc


@router.post("/{channel}/test", response_model=ChannelTestOut)
def test_channel(channel: str, user_id: str = Depends(get_current_user_id)) -> ChannelTestOut:
    if channel not in CHANNELS:
        raise HTTPException(status_code=404, detail="Unknown channel")
    row = None
    try:
        rows = (
            db().table("notification_channels")
            .select("webhook_url,min_severity")
            .eq("user_id", user_id)
            .eq("channel", channel)
            .limit(1)
            .execute()
            .data
            or []
        )
        row = rows[0] if rows else None
    except Exception:
        row = None
    if not row:
        raise HTTPException(status_code=404, detail=f"No {channel} webhook connected.")
    try:
        url = get_cipher().decrypt(row["webhook_url"])
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Stored webhook cannot be decrypted; reconnect it.") from exc

    payload = build_payload(
        channel,
        title="Breaklytix test notification",
        text="This is a test message from Breaklytix. If you can read this, the channel is connected.",
        severity="info",
    )
    http_status, error, _ = send_webhook(channel, url, payload, attempts=1)
    ok = http_status is not None and 200 <= http_status < 300
    return ChannelTestOut(channel=channel, ok=ok, http_status=http_status, error=error)


@router.get("/deliveries")
def delivery_history(
    limit: int = 50,
    user_id: str = Depends(get_current_user_id),
) -> dict:
    limit = max(1, min(limit, 200))
    try:
        rows = (
            db().table("notification_deliveries")
            .select("channel,event_key,severity,status,attempts,http_status,error,created_at")
            .eq("user_id", user_id)
            .order("created_at", desc=True)
            .limit(limit)
            .execute()
            .data
            or []
        )
    except Exception:
        return {"items": [], "total": 0, "note": "Delivery history is not available yet (database migration pending)."}
    return {"items": rows, "total": len(rows)}
