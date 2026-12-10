"use client";

export const dynamic = "force-dynamic";

import Link from "next/link";
import { Suspense, useCallback, useEffect, useState } from "react";
import { useSearchParams } from "next/navigation";

import { Nav, Spinner } from "../../../../components/ui";

type SlackConn = {
  connected: boolean;
  team_id?: string;
  team_name?: string;
  channel_id?: string;
  channel_name?: string;
  connected_at?: string | null;
};

type WebhookChannel = {
  channel: "discord" | "teams";
  webhook_masked: string;
  min_severity: "info" | "warning" | "critical";
  enabled: boolean;
  created_at?: string | null;
};

const API_BASE =
  process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";

function IntegrationsContent() {
  const searchParams = useSearchParams();
  const [conn, setConn] = useState<SlackConn | null>(null);
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [channels, setChannels] = useState<WebhookChannel[]>([]);
  const [channelInputs, setChannelInputs] = useState<{ discord: string; teams: string }>({ discord: "", teams: "" });
  const [channelMessages, setChannelMessages] = useState<Record<string, string>>({});

  const connectedFlag = searchParams.get("connected");
  const oauthError = searchParams.get("error");

  const authToken = useCallback((): string | null => {
    const token = localStorage.getItem("autofix_token");
    if (!token) {
      setError("Your session has expired. Please sign in again.");
      return null;
    }
    return token;
  }, []);

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const token = authToken();
      if (!token) return;
      const res = await fetch(`${API_BASE}/slack/connection`, {
        headers: { Authorization: `Bearer ${token}` },
      });
      if (!res.ok) {
        const data = await res.json().catch(() => ({}));
        setError(data.detail || `Could not load Slack status (HTTP ${res.status}).`);
        return;
      }
      setConn(await res.json());
    } catch {
      setError("Could not reach the server. Check your connection and try again.");
    } finally {
      setLoading(false);
    }
  }, [authToken]);

  useEffect(() => {
    void load();
  }, [load]);

  const loadChannels = useCallback(async () => {
    const token = localStorage.getItem("autofix_token");
    if (!token) return;
    try {
      const res = await fetch(`${API_BASE}/channels`, { headers: { Authorization: `Bearer ${token}` } });
      if (res.ok) setChannels(await res.json());
    } catch {
      /* the Slack section still renders; channels are additive */
    }
  }, []);

  useEffect(() => {
    void loadChannels();
  }, [loadChannels]);

  async function connectChannel(channel: "discord" | "teams") {
    const url = channelInputs[channel].trim();
    if (!url) { setChannelMessages((m) => ({ ...m, [channel]: "Paste the webhook URL first." })); return; }
    setBusy(`connect-${channel}`);
    setChannelMessages((m) => ({ ...m, [channel]: "" }));
    try {
      const token = localStorage.getItem("autofix_token");
      if (!token) return;
      const res = await fetch(`${API_BASE}/channels`, {
        method: "POST",
        headers: { "Content-Type": "application/json", Authorization: `Bearer ${token}` },
        body: JSON.stringify({ channel, webhook_url: url, min_severity: "warning" }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) { setChannelMessages((m) => ({ ...m, [channel]: data.detail || "Could not connect." })); return; }
      setChannelInputs((v) => ({ ...v, [channel]: "" }));
      setChannelMessages((m) => ({ ...m, [channel]: "Connected." }));
      await loadChannels();
    } finally {
      setBusy(null);
    }
  }

  async function disconnectChannel(channel: "discord" | "teams") {
    setBusy(`disconnect-${channel}`);
    try {
      const token = localStorage.getItem("autofix_token");
      if (!token) return;
      await fetch(`${API_BASE}/channels/${channel}`, {
        method: "DELETE",
        headers: { Authorization: `Bearer ${token}` },
      });
      setChannelMessages((m) => ({ ...m, [channel]: "Disconnected." }));
      await loadChannels();
    } finally {
      setBusy(null);
    }
  }

  async function testChannel(channel: "discord" | "teams") {
    setBusy(`test-${channel}`);
    setChannelMessages((m) => ({ ...m, [channel]: "" }));
    try {
      const token = localStorage.getItem("autofix_token");
      if (!token) return;
      const res = await fetch(`${API_BASE}/channels/${channel}/test`, {
        method: "POST",
        headers: { Authorization: `Bearer ${token}` },
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) { setChannelMessages((m) => ({ ...m, [channel]: data.detail || "Test failed." })); return; }
      setChannelMessages((m) => ({ ...m, [channel]: data.ok ? "Test message sent." : `Test failed${data.http_status ? ` (HTTP ${data.http_status})` : ""}.` }));
    } finally {
      setBusy(null);
    }
  }

  async function connect() {
    setBusy("connect");
    setError(null);
    try {
      const token = authToken();
      if (!token) return;
      const res = await fetch(`${API_BASE}/slack/install`, {
        headers: { Authorization: `Bearer ${token}` },
      });
      const data = await res.json();
      if (res.ok && data.install_url) {
        window.location.href = data.install_url;
        return;
      }
      setError(data.detail || "Failed to start Slack connection.");
    } catch {
      setError("Failed to start Slack connection.");
    } finally {
      setBusy(null);
    }
  }

  async function disconnect() {
    setBusy("disconnect");
    setError(null);
    try {
      const token = authToken();
      if (!token) return;
      const res = await fetch(`${API_BASE}/slack/connection`, {
        method: "DELETE",
        headers: { Authorization: `Bearer ${token}` },
      });
      if (res.ok) {
        setConn({ connected: false });
      } else {
        const data = await res.json().catch(() => ({}));
        setError(data.detail || "Failed to disconnect Slack.");
      }
    } catch {
      setError("Failed to disconnect Slack.");
    } finally {
      setBusy(null);
    }
  }

  return (
    <>
      <Nav />
      <main className="container page">
        <p style={{ marginTop: 0 }}>
          <Link href="/dashboard/settings">← Back to settings</Link>
        </p>
        <div style={{ marginBottom: 24 }}>
          <h1 style={{ marginBottom: 4 }}>Integrations</h1>
          <p className="muted" style={{ margin: 0 }}>
            Connect external tools to mirror breaking-change alerts into Slack, Discord or Microsoft Teams.
          </p>
        </div>

        {connectedFlag === "true" && (
          <div className="pill pill-green" style={{ marginBottom: 16 }}>
            Slack connected successfully.
          </div>
        )}
        {oauthError && (
          <div className="error-box" style={{ marginBottom: 16 }}>
            Slack connection failed: {oauthError}
          </div>
        )}
        {error && <div className="error-box" style={{ marginBottom: 16 }}>{error}</div>}

        <section className="card" style={{ maxWidth: 640 }}>
          <div className="card-header">
            <h2>Slack</h2>
          </div>
          <p className="muted small" style={{ marginTop: 0 }}>
            Mirror breaking-change alerts to a Slack channel. Fix approval stays in
            the dashboard. Emails are still sent — Slack is additive.
          </p>

          {loading ? (
            <div style={{ padding: 20 }}><Spinner /> Loading…</div>
          ) : conn?.connected ? (
            <div style={{ marginTop: 16 }}>
              <div className="user-avatar-large" style={{ display: "inline-flex", alignItems: "center", justifyContent: "center" }}>
                #
              </div>
              <div style={{ marginTop: 12 }}>
                <div className="preference-title">{conn.team_name || "Connected workspace"}</div>
                <div className="preference-desc">
                  Channel: <code>#{conn.channel_name || conn.channel_id}</code>
                </div>
              </div>
              <div style={{ marginTop: 20 }}>
                <button className="btn btn-danger" onClick={disconnect} disabled={busy === "disconnect"}>
                  {busy === "disconnect" ? <><Spinner /> Disconnecting…</> : "Disconnect Slack"}
                </button>
              </div>
            </div>
          ) : (
            <div style={{ marginTop: 16 }}>
              <div className="preference-desc" style={{ marginBottom: 16 }}>
                Not connected. Set up the Breaklytix Slack app to start receiving
                alerts in your workspace.
              </div>
              <button className="btn btn-primary" onClick={connect} disabled={busy === "connect"}>
                {busy === "connect" ? <><Spinner /> Connecting…</> : "Connect Slack"}
              </button>
            </div>
          )}
        </section>

        {(["discord", "teams"] as const).map((channel) => {
          const existing = channels.find((c) => c.channel === channel);
          const label = channel === "discord" ? "Discord" : "Microsoft Teams";
          const hint = channel === "discord"
            ? "Server settings → Integrations → Webhooks → Copy Webhook URL."
            : "Teams → Workflows → \"Post to a channel when a webhook request is received\" → copy the URL.";
          return (
            <section className="card" style={{ maxWidth: 640, marginTop: 20 }} key={channel}>
              <div className="card-header">
                <h2>{label}</h2>
              </div>
              <p className="muted small" style={{ marginTop: 0 }}>
                Mirror Critical and Warning alerts into {label}. Email alerts stay active; this is additive.
              </p>
              {existing ? (
                <div style={{ marginTop: 12 }}>
                  <div className="preference-title">Connected</div>
                  <div className="preference-desc"><code>{existing.webhook_masked}</code> · min severity: {existing.min_severity}</div>
                  <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 16 }}>
                    <button className="btn" onClick={() => void testChannel(channel)} disabled={busy === `test-${channel}`}>
                      {busy === `test-${channel}` ? <><Spinner /> Sending…</> : "Send test"}
                    </button>
                    <button className="btn btn-danger" onClick={() => void disconnectChannel(channel)} disabled={busy === `disconnect-${channel}`}>
                      {busy === `disconnect-${channel}` ? <><Spinner /> Disconnecting…</> : `Disconnect ${label}`}
                    </button>
                  </div>
                </div>
              ) : (
                <div style={{ marginTop: 12 }}>
                  <label htmlFor={`${channel}-webhook`} className="preference-desc" style={{ display: "block", marginBottom: 8 }}>
                    Webhook URL. {hint}
                  </label>
                  <input
                    id={`${channel}-webhook`}
                    className="input"
                    type="url"
                    placeholder={channel === "discord" ? "https://discord.com/api/webhooks/…" : "https://…powerautomate.com/…"}
                    value={channelInputs[channel]}
                    onChange={(e) => setChannelInputs((v) => ({ ...v, [channel]: e.target.value }))}
                    style={{ width: "100%", marginBottom: 10 }}
                  />
                  <button className="btn btn-primary" onClick={() => void connectChannel(channel)} disabled={busy === `connect-${channel}`}>
                    {busy === `connect-${channel}` ? <><Spinner /> Connecting…</> : `Connect ${label}`}
                  </button>
                </div>
              )}
              {channelMessages[channel] ? (
                <div className="preference-desc" style={{ marginTop: 10 }} role="status">{channelMessages[channel]}</div>
              ) : null}
            </section>
          );
        })}
      </main>
    </>
  );
}

function SlackIntegrationsPage() {
  return (
    <Suspense fallback={
      <main className="container page" style={{ paddingTop: 60, textAlign: "center" }}>
        <Spinner /> Loading…
      </main>
    }>
      <IntegrationsContent />
    </Suspense>
  );
}

export default function Page() {
  return <Suspense fallback={<div />}><SlackIntegrationsPage /></Suspense>;
}
