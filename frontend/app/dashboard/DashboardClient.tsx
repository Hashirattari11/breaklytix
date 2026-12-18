"use client";

// ---------------------------------------------------------------------------
// Breaklytix — Monitoring Overview (GLOBAL).
// This page aggregates the user's monitoring state across ALL connected
// repositories and providers. It is NOT repository-scoped: no repository
// selector here. Repository intelligence (per-repo findings/scans/impact)
// lives on repository pages and /dashboard/health, where repository_id is
// enforced by the backend. EVERY metric comes from the real backend —
// NO simulated data, NO fake trends.
// ---------------------------------------------------------------------------

import { useCallback, useEffect, useMemo, useState } from "react";
import Link from "next/link";
import {
  AlertWithRepo,
  DashboardStats,
  getDashboardStats,
  getHealthErrors,
  getProviderConnections,
  getProviderIncidentsFeed,
  HealthIssue,
  HealthRuntimeList,
  listAllAlerts,
  listRepos,
  ProviderConnection,
  ProviderIncident,
  Repo,
} from "@/lib/api";
import {
  Badge,
  ErrorCard,
  severityLabel,
  severityTone,
  Skeleton,
  SkeletonGrid,
  StatCard,
  timeAgo,
} from "@/components/dashboard-ui";
import { jsonLdHtml } from "@/lib/jsonld";

function fmtProvider(p: string): string {
  return p
    .split(/[_-]/)
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
    .join(" ");
}

// Real event kind: used for Recent Activity (all from real data).
type ActivityEvent = {
  id: string;
  ts: string;
  kind: "provider_connected" | "provider_error" | "api_error" | "break_alert" | "incident";
  label: string;
  detail: string;
  tone: "green" | "amber" | "red" | "gray";
};

function dotTone(tone: string): string {
  return tone === "green" ? "green" : tone === "amber" ? "amber" : tone === "red" ? "red" : "gray";
}

/* ── Activation checklist ──────────────────────────────────────────
   Drives first-run engagement. Every "done" flag is derived from REAL
   backend state (repos, scans, provider connections, alerts) — nothing
   is simulated. Dismissal is remembered locally only. */
type ChecklistStep = { label: string; href: string; done: boolean; cta: string };

function ActivationChecklist({
  steps,
  onDismiss,
}: {
  steps: ChecklistStep[];
  onDismiss: () => void;
}) {
  const done = steps.filter((s) => s.done).length;
  const pct = Math.round((done / steps.length) * 100);
  const next = steps.find((s) => !s.done);
  return (
    <div
      className="mc-panel"
      style={{
        background: "linear-gradient(135deg, rgba(200,245,66,0.12), rgba(168,217,46,0.06))",
        borderColor: "rgba(200,245,66,0.4)",
        position: "relative",
      }}
    >
      <button
        type="button"
        onClick={onDismiss}
        aria-label="Dismiss setup checklist"
        style={{ position: "absolute", top: 10, right: 12, background: "none", border: "none", color: "var(--muted)", cursor: "pointer", fontSize: 16, lineHeight: 1 }}
      >
        ×
      </button>
      <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "baseline", justifyContent: "space-between", paddingRight: 24 }}>
        <h3 style={{ margin: 0 }}>Get set up · {done} of {steps.length} complete</h3>
        {next && (
          <Link href={next.href} className="btn btn-primary" style={{ fontSize: 12.5, padding: "7px 14px" }}>
            {next.cta} →
          </Link>
        )}
      </div>
      <div style={{ height: 6, borderRadius: 999, background: "rgba(255,255,255,0.08)", overflow: "hidden", margin: "12px 0 14px" }}>
        <div style={{ width: `${pct}%`, height: "100%", background: "linear-gradient(90deg,#c8f542,#a8d92e)", transition: "width .4s ease" }} />
      </div>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(min(100%, 200px), 1fr))", gap: 10 }}>
        {steps.map((s) => (
          <Link
            key={s.label}
            href={s.href}
            style={{
              display: "flex",
              alignItems: "center",
              gap: 9,
              padding: "10px 12px",
              borderRadius: 10,
              textDecoration: "none",
              color: "inherit",
              border: "1px solid var(--border)",
              background: s.done ? "rgba(34,197,94,0.08)" : "var(--card, #0d1117)",
              opacity: s.done ? 0.75 : 1,
            }}
          >
            <span
              aria-hidden="true"
              style={{
                width: 20, height: 20, borderRadius: "50%", flexShrink: 0,
                display: "inline-flex", alignItems: "center", justifyContent: "center",
                fontSize: 12, fontWeight: 800,
                background: s.done ? "#22c55e" : "rgba(255,255,255,0.1)",
                color: s.done ? "#04140a" : "var(--muted)",
              }}
            >
              {s.done ? "✓" : ""}
            </span>
            <span style={{ fontSize: 13, fontWeight: 600, textDecoration: s.done ? "line-through" : "none" }}>{s.label}</span>
          </Link>
        ))}
      </div>
    </div>
  );
}

/* ── Real-data area chart (API errors / day) ───────────────────────
   Plots the same real counts the old bar chart used, as a smooth area.
   No invented points: missing days are genuine zeros. */
function PerfAreaChart({ days }: { days: { label: string; count: number }[] }) {
  const W = 560;
  const H = 130;
  const PAD = 8;
  const max = Math.max(1, ...days.map((d) => d.count));
  const stepX = (W - PAD * 2) / Math.max(1, days.length - 1);
  const pts = days.map((d, i) => ({
    x: PAD + i * stepX,
    y: H - PAD - (d.count / max) * (H - PAD * 2 - 14),
    ...d,
  }));
  const line = pts.map((p, i) => `${i === 0 ? "M" : "L"}${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");
  const area = `${line} L${pts[pts.length - 1].x.toFixed(1)},${H - PAD} L${pts[0].x.toFixed(1)},${H - PAD} Z`;
  const total = days.reduce((s, d) => s + d.count, 0);
  return (
    <div>
      <svg viewBox={`0 0 ${W} ${H}`} width="100%" height={H} role="img" aria-label={`API errors per day, last 7 days, ${total} total`} preserveAspectRatio="none">
        <defs>
          <linearGradient id="perfArea" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor={total > 0 ? "#f87171" : "#22c55e"} stopOpacity="0.35" />
            <stop offset="100%" stopColor={total > 0 ? "#f87171" : "#22c55e"} stopOpacity="0.02" />
          </linearGradient>
        </defs>
        <path d={area} fill="url(#perfArea)" />
        <path d={line} fill="none" stroke={total > 0 ? "#f87171" : "#22c55e"} strokeWidth="2" strokeLinejoin="round" strokeLinecap="round" />
        {pts.map((p) => (
          <circle key={p.label} cx={p.x} cy={p.y} r={p.count > 0 ? 3.5 : 2.5} fill={p.count > 0 ? "#f87171" : "#22c55e"} />
        ))}
      </svg>
      <div style={{ display: "flex", justifyContent: "space-between", marginTop: 6 }}>
        {days.map((d) => (
          <span key={d.label} style={{ fontSize: 11, color: "var(--muted)", textAlign: "center", flex: 1 }}>
            <b style={{ display: "block", color: d.count > 0 ? "#f87171" : "var(--muted)", fontSize: 12 }}>{d.count}</b>
            {d.label}
          </span>
        ))}
      </div>
    </div>
  );
}

// Product guidance shown at the end of the dashboard. It explains real
// features and links to public docs only — never account, repo or alert data.
const DASHBOARD_HELP = [
  {
    q: "How do I connect a repository?",
    a: "A repository is connected through GitHub OAuth from the Repositories page. Breaklytix reads only the code you authorize and builds an API usage map with file and line references.",
    href: "/dashboard/repos",
    label: "Connect a repository",
  },
  {
    q: "How are alerts created?",
    a: "An alert is created when a classified provider changelog entry overlaps the API usage detected in one of your repositories. Each alert carries the provider change, the affected file and line, and a confidence rating.",
    href: "/docs/alerts",
    label: "How alerts work",
  },
  {
    q: "What does a repository scan detect?",
    a: "A repository scan detects third-party SDK imports, package dependencies, endpoint strings, object and method calls, and environment variable names. It records the file path and line for each detection and never stores secret values.",
    href: "/docs/repository-scanner",
    label: "Scanner documentation",
  },
];

export default function DashboardClient() {
  // GLOBAL overview: intentionally NOT scoped by ?repository_id. All fetches
  // are unscoped (the backend still enforces per-user ownership), so the page
  // loads without any repository selection.
  const [connections, setConnections] = useState<ProviderConnection[] | null>(null);
  const [alerts, setAlerts] = useState<AlertWithRepo[] | null>(null);
  const [errors, setErrors] = useState<HealthRuntimeList<"errors"> | null>(null);
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [repos, setRepos] = useState<Repo[] | null>(null);
  const [incidents, setIncidents] = useState<ProviderIncident[] | null>(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [checklistDismissed, setChecklistDismissed] = useState(false);

  useEffect(() => {
    try {
      setChecklistDismissed(localStorage.getItem("bx_dash_checklist_dismissed") === "1");
    } catch {
      /* storage unavailable — checklist simply stays visible */
    }
  }, []);

  const refresh = useCallback(async () => {
    setLoading(true);
    setLoadError(null);
    try {
      const [conns, al, er, st, rp, inc] = await Promise.all([
        getProviderConnections().catch(() => ({ connections: [] as ProviderConnection[] })),
        listAllAlerts().catch(() => [] as AlertWithRepo[]),
        getHealthErrors(200).catch(() => null),
        getDashboardStats().catch(() => null),
        listRepos().catch(() => [] as Repo[]),
        getProviderIncidentsFeed()
          .then((r) => r.incidents || [])
          .catch(() => [] as ProviderIncident[]),
      ]);
      setConnections(conns.connections);
      setAlerts(al);
      setErrors(er);
      setStats(st);
      setRepos(rp);
      setIncidents(inc);
    } catch (e) {
      setLoadError(String(e));
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    refresh();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const connected = useMemo(() => connections ?? [], [connections]);
  const openAlerts = useMemo(
    () =>
      (alerts ?? []).filter((a) => !a.is_test && a.status !== "resolved" && a.status !== "ignored"),
    [alerts]
  );

  const errorIssues: HealthIssue[] = useMemo(
    () => (errors?.errors as HealthIssue[] | undefined) ?? [],
    [errors]
  );

  // Open incidents: real, from the runtime provider-incidents feed.
  const openIncidents = useMemo(
    () =>
      (incidents ?? [])
        .filter((inc) => !inc.status || String(inc.status).toLowerCase() !== "resolved")
        .sort((a, b) => (b.started_at ?? "").localeCompare(a.started_at ?? "")),
    [incidents]
  );

  // Real activity stream: connections, alerts, errors, incidents — no fabrications.
  const activity: ActivityEvent[] = useMemo(() => {
    const ev: ActivityEvent[] = [];
    for (const c of connected) {
      ev.push({
        id: `conn-${c.provider}`,
        ts: c.connected_at ?? "",
        kind: "provider_connected",
        label: "Provider connected",
        detail: `${fmtProvider(c.provider)} connected with a validated API key`,
        tone: c.last_error ? "amber" : "green",
      });
      if (c.last_error) {
        ev.push({
          id: `err-${c.provider}`,
          ts: c.connected_at ?? "",
          kind: "provider_error",
          label: "Provider collector error",
          detail: `${fmtProvider(c.provider)} — ${c.last_error}`,
          tone: "red",
        });
      }
    }
    for (const a of openAlerts.slice(0, 6)) {
      ev.push({
        id: `alert-${a.id}`,
        ts: a.created_at ?? "",
        kind: "break_alert",
        label: "Potential breaking change",
        detail: `${a.change_type} · ${a.repo_name}`,
        tone: severityTone(a.severity) === "red" ? "red" : severityTone(a.severity) === "amber" ? "amber" : "green",
      });
    }
    for (const err of errorIssues.slice(0, 6)) {
      ev.push({
        id: `api-${err.id}`,
        ts: err.created_at,
        kind: "api_error",
        label: "API error detected",
        detail: `${err.provider} · ${err.title}${err.repo_full_name ? ` · ${err.repo_full_name}` : ""}`,
        tone: err.severity === "critical" || err.severity === "high" ? "red" : "amber",
      });
    }
    for (const inc of openIncidents.slice(0, 4)) {
      ev.push({
        id: `inc-${inc.provider}`,
        ts: inc.started_at ?? "",
        kind: "incident",
        label: "Provider incident",
        detail: `${fmtProvider(inc.provider)} — ${inc.title}`,
        tone: "red",
      });
    }
    return ev
      .filter((e) => e.ts)
      .sort((a, b) => b.ts.localeCompare(a.ts))
      .slice(0, 10);
  }, [connected, openAlerts, errorIssues, openIncidents]);

  // API Performance: REAL error counts bucketed by day (last 7 days).
  const perfBars = useMemo(() => {
    const days: { label: string; count: number }[] = [];
    if (!errors) return days; // fetch failed → insufficient data
    const now = Date.now();
    for (let i = 6; i >= 0; i--) {
      const d = new Date(now - i * 86400000);
      days.push({ label: d.toLocaleDateString(undefined, { weekday: "short" }), count: 0 });
    }
    for (const err of errorIssues) {
      if (!err.created_at) continue;
      const idx = Math.floor((now - new Date(err.created_at).getTime()) / 86400000);
      if (idx >= 0 && idx < 7) days[6 - idx].count += 1;
    }
    return days;
  }, [errors, errorIssues]);

  const monitoringActive =
    connected.length > 0 || (repos ?? []).length > 0 || (stats?.scans_total ?? 0) > 0;

  // Overall health overview — derived from REAL signals only.
  type HealthStatus = "Healthy" | "Degraded" | "Unavailable" | "Unknown";
  const healthStatus: HealthStatus = useMemo(() => {
    if (connections === null && errors === null && incidents === null && stats === null) return "Unknown";
    if (openIncidents.length > 0 || connected.some((c) => c.last_error)) return "Degraded";
    if (errors !== null && (errors.total ?? 0) > 0) return "Degraded";
    if (monitoringActive) return "Healthy";
    return "Unavailable";
  }, [connections, errors, incidents, stats, openIncidents, connected, monitoringActive]);

  const healthTone = (s: HealthStatus) =>
    s === "Healthy" ? "green" : s === "Degraded" ? "amber" : "gray";

  // Open issues sorted Critical → High → Medium → Low; each links to its detail page.
  const openIssues = useMemo(() => {
    const order: Record<string, number> = { critical: 0, high: 1, medium: 2, low: 3 };
    return [...errorIssues].sort(
      (a, b) => (order[a.severity] ?? 9) - (order[b.severity] ?? 9)
    );
  }, [errorIssues]);

  // First-run activation steps — all flags from real backend state.
  const checklistSteps: ChecklistStep[] = useMemo(
    () => [
      { label: "Connect a GitHub repository", href: "/dashboard/repos", done: (repos?.length ?? 0) > 0, cta: "Connect repo" },
      { label: "Run your first scan", href: "/dashboard/health/scanner", done: (stats?.scans_completed ?? 0) > 0, cta: "Run scan" },
      { label: "Connect a provider", href: "/dashboard/providers", done: connected.length > 0, cta: "Connect provider" },
      { label: "Review your alerts", href: "/dashboard/alerts", done: (alerts?.length ?? 0) > 0, cta: "View alerts" },
    ],
    [repos, stats, connected, alerts]
  );
  const checklistComplete = checklistSteps.every((s) => s.done);
  const dismissChecklist = useCallback(() => {
    setChecklistDismissed(true);
    try {
      localStorage.setItem("bx_dash_checklist_dismissed", "1");
    } catch {
      /* ignore */
    }
  }, []);


  if (loading) {
    return (
      <div className="mc-grid mc-stack" style={{ padding: 4 }}>
        <SkeletonGrid count={6} card />
        <Skeleton style={{ height: 160 }} />
        <Skeleton style={{ height: 220 }} />
      </div>
    );
  }

  if (loadError && !connections) {
    return <ErrorCard title="Dashboard failed to load" body={loadError} />;
  }

  return (
    <div className="mc-grid mc-stack" style={{ padding: 4 }}>
      {/* ── Header ─────────────────────────────────────────────── */}
      <div style={{ display: "flex", flexWrap: "wrap", gap: 12, alignItems: "center", justifyContent: "space-between" }}>
        <div style={{ minWidth: 0 }}>
          <h1 style={{ margin: 0, fontSize: 20, fontWeight: 700 }}>API Monitoring Overview</h1>
          <p className="mc-header-note" style={{ margin: "4px 0 0", overflowWrap: "break-word" }}>
            {connected.length} connected provider{connected.length !== 1 ? "s" : ""} ·{" "}
            {(repos ?? []).length} monitored repositor{(repos ?? []).length !== 1 ? "ies" : "y"}
            {stats && stats.last_scan_at ? ` · updated ${timeAgo(stats.last_scan_at)}` : ""}
          </p>
        </div>
        <Link href="/dashboard/health" className="mc-status" style={{ textDecoration: "none", flexShrink: 0 }}>
          <span className={`mc-dot ${healthTone(healthStatus)}`} />
          {healthStatus}
        </Link>
      </div>

      {/* ── First-run activation checklist (real state) ────────── */}
      {!checklistDismissed && !checklistComplete && (
        <ActivationChecklist steps={checklistSteps} onDismiss={dismissChecklist} />
      )}

      {/* ── Metric cards (real, GLOBAL aggregates) ─────────────── */}
      <div className="mc-grid mc-cards">
        <StatCard label="Connected Providers" value={connected.length} tone={connected.length > 0 ? "accent" : "gray"} delta={connected.length > 0 ? "provider connections active" : "connect a provider to begin"} />
        <StatCard label="Monitored Repositories" value={(repos ?? []).length} tone={(repos ?? []).length > 0 ? "accent" : "gray"} delta={(repos ?? []).length > 0 ? "GitHub repositories connected" : "no repositories yet"} />
        <StatCard
          label="Monitored APIs"
          value={stats ? stats.monitored_api_count : "—"}
          tone={stats && stats.monitored_api_count > 0 ? "green" : "gray"}
          delta={stats ? "provider changelogs watched daily" : "no data"}
        />
        <StatCard
          label="Potential Breaks"
          value={alerts ? openAlerts.length : "—"}
          tone={openAlerts.length > 0 ? "amber" : "gray"}
          delta={!alerts ? "no data" : openAlerts.length === 0 ? "no open alerts" : "open breaking-change alerts"}
          href="/dashboard/alerts"
        />
        <StatCard label="Active Incidents" value={incidents ? openIncidents.length : "—"} tone={openIncidents.length > 0 ? "red" : "gray"} delta={!incidents ? "no data" : openIncidents.length === 0 ? "no active incidents" : "provider incidents open"} />
        <StatCard
          label="API Errors"
          value={errors ? errors.total : "—"}
          tone={(errors?.total ?? 0) > 0 ? "red" : "gray"}
          delta={!errors ? "no data" : `${errors.critical ?? 0} critical · ${errors.high ?? 0} high`}
          href="/dashboard/health/errors"
        />
        <StatCard
          label="Scans Completed"
          value={stats ? stats.scans_completed : "—"}
          tone={(stats?.scans_completed ?? 0) > 0 ? "green" : "gray"}
          delta={stats && stats.last_scan_at ? `last scan ${timeAgo(stats.last_scan_at)}` : "no scans yet"}
        />
        <StatCard
          label="Degraded Providers"
          value={connected.filter((c) => c.last_error).length}
          tone={connected.some((c) => c.last_error) ? "amber" : "gray"}
          delta={connected.some((c) => c.last_error) ? "connection requires attention" : connected.length > 0 ? "all connections healthy" : "no connections yet"}
        />
      </div>

      {/* ── API Performance ────────────────────────────────────── */}
      <div className="mc-panel">
        <h2>API Performance</h2>
        {perfBars.length === 0 ? (
          <p className="mc-empty">
            No performance history yet — error telemetry begins once monitoring runs. (Response-time
            telemetry is not collected; this graph plots real detected API errors.)
          </p>
        ) : (
          <>
            <PerfAreaChart days={perfBars} />
            <p className="mc-sub" style={{ marginTop: 8 }}>
              Real API errors per day (last 7 days) — {errorIssues.length} total detected.
            </p>
          </>
        )}
      </div>

      {/* ── Open Incidents ─────────────────────────────────────── */}
      <div className="mc-panel">
        <h2>Open Incidents</h2>
        {openIncidents.length === 0 ? (
          <p className="mc-empty">No active incidents.</p>
        ) : (
          <div>
            {openIncidents.slice(0, 6).map((inc, i) => (
              <div key={`${inc.provider}-${i}`} className="mc-row">
                <span className="mc-dot red" />
                <span style={{ minWidth: 0, flex: 1, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>
                  <span style={{ fontWeight: 600 }}>{fmtProvider(inc.provider)}</span> — {inc.title}
                </span>
                <Badge tone="red" dot>{inc.status}</Badge>
                <span className="mc-sub" style={{ whiteSpace: "nowrap" }}>{timeAgo(inc.started_at)}</span>
              </div>
            ))}
          </div>
        )}
        <Link href="/dashboard/health/incidents" style={{ fontSize: 12, color: "var(--accent)" }}>
          View all incidents →
        </Link>
      </div>

      {/* ── API Usage (real: changelog monitors + code detections) ───────────────────────────────── */}
      <div className="mc-panel">
        <h2>API Usage</h2>
        <div className="mc-grid mc-cards" style={{ marginBottom: 12 }}>
          <StatCard
            label="Integrations in Code"
            value={stats ? stats.providers_monitored : "—"}
            tone={stats && stats.providers_monitored > 0 ? "accent" : "gray"}
            delta={stats && stats.providers_monitored === 0 ? "connect a repo and scan to detect" : "detected by static analysis"}
          />
          <StatCard label="Findings" value={stats ? stats.findings_total : "—"} tone={(stats?.findings_open ?? 0) > 0 ? "amber" : "gray"} delta={stats ? `${stats.findings_open} open` : undefined} />
          <StatCard label="Auto-Fix PRs" value={stats ? stats.prs_created : "—"} tone={(stats?.prs_created ?? 0) > 0 ? "green" : "gray"} delta={stats ? `${stats.fixes_created} fixes generated` : undefined} />
        </div>
        <p className="mc-empty" style={{ marginTop: 0 }}>
          {stats && stats.providers_monitored === 0
            ? "No API integrations detected in your code yet — run a repository scan to map which third-party APIs you use."
            : "API usage is detected from real repository scans (static analysis of imports and SDK calls)."}
        </p>
        <div className="mc-actions">
          <Link href="/dashboard/health/code-usage" className="btn btn-secondary">API Usage in Code</Link>
          <Link href="/dashboard/health/sdk" className="btn btn-secondary">SDK / Library Checker</Link>
          <Link href="/dashboard/health/scanner" className="btn btn-secondary">Run Repository Scan</Link>
        </div>
      </div>

      {/* ── Recent Activity ────────────────────────────────────── */}
      <div className="mc-panel">
        <h2>Recent Activity</h2>
        {activity.length === 0 ? (
          <p className="mc-empty">
            No activity yet — events appear when providers are connected, keys verified, incidents
            detected, or scans complete.
          </p>
        ) : (
          <div>
            {activity.map((e) => (
              <div key={e.id} className="mc-row">
                <span className={`mc-dot ${dotTone(e.tone)}`} />
                <span style={{ minWidth: 0, flex: 1 }}>
                  <span style={{ display: "block", fontWeight: 600 }}>{e.label}</span>
                  <span style={{ display: "block", fontSize: 12, color: "var(--muted)" }}>{e.detail}</span>
                </span>
                <span className="mc-sub" style={{ whiteSpace: "nowrap" }}>{timeAgo(e.ts)}</span>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* ── Code Intelligence pointer (repository data lives on repo pages) ──── */}
      <div className="mc-panel">
        <h2>Code Intelligence</h2>
        {!stats || (stats.repos === 0 && (repos ?? []).length === 0) ? (
          <p className="mc-empty">
            No repositories monitored. <Link href="/dashboard/repos" style={{ color: "var(--accent)" }}>Connect a GitHub repository</Link> to enable code intelligence.
          </p>
        ) : (
          <p className="mc-empty" style={{ marginTop: 0 }}>
            Repository-scoped intelligence (findings, API dependency maps, impact analysis, per-repo
            scans) lives on each repository&apos;s page and under System Health. Totals above aggregate
            all {stats.repos} monitored repositories.
          </p>
        )}
      </div>

      {/* ── Breaks + Issues (two-column on wide screens) ───────── */}
      <div className="mc-grid mc-panels">
      <div className="mc-panel">
        <h2>Potential API Breaks</h2>
        {!alerts ? (
          <p className="mc-empty">No alert data available.</p>
        ) : openAlerts.length === 0 ? (
          <p className="mc-empty">No potential breaks detected.</p>
        ) : (
          <div className="p-table-scroll">
          <table className="mc-table responsive-cards">
            <thead>
              <tr>
                <th>Detected change</th>
                <th>Affected integration</th>
                <th>Severity</th>
                <th>Status</th>
                <th>Detected</th>
              </tr>
            </thead>
            <tbody>
              {openAlerts.slice(0, 8).map((a) => (
                <tr key={a.id}>
                  <td data-label="Detected change" style={{ fontWeight: 600 }}>{a.change_type}</td>
                  <td data-label="Affected integration">{a.repo_name}</td>
                  <td data-label="Severity"><Badge tone={severityTone(a.severity)} dot>{severityLabel(a.severity)}</Badge></td>
                  <td data-label="Status" style={{ fontSize: 12 }}>{a.status}</td>
                  <td data-label="Detected" style={{ color: "var(--muted)", fontSize: 12, whiteSpace: "nowrap" }}>{timeAgo(a.created_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
          </div>
        )}
        <div style={{ marginTop: 10 }}>
          <Link href="/dashboard/alerts" style={{ fontSize: 12, color: "var(--accent)" }}>View all alerts →</Link>
        </div>
      </div>

      {/* ── Open Health Issues (real, severity-sorted, linked) ───── */}
      <div className="mc-panel">
        <h2>Open Health Issues</h2>
        {!errors ? (
          <p className="mc-empty">No issue data available.</p>
        ) : openIssues.length === 0 ? (
          <p className="mc-empty">No open health issues detected.</p>
        ) : (
          <div>
            {openIssues.slice(0, 8).map((iss) => (
              <Link
                key={iss.id}
                href={`/dashboard/health/issues/${iss.id}`}
                className="mc-row"
                style={{ textDecoration: "none", color: "inherit" }}
              >
                <span className={`mc-dot ${severityTone(iss.severity) === "red" ? "red" : severityTone(iss.severity) === "amber" ? "amber" : "gray"}`} />
                <span style={{ minWidth: 0, flex: 1, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>
                  <span style={{ fontWeight: 600 }}>{iss.title}</span>{" "}
                  <span style={{ fontSize: 12, color: "var(--muted)" }}>
                    · {iss.provider}{iss.repo_full_name ? ` · ${iss.repo_full_name}` : ""}
                  </span>
                </span>
                <Badge tone={severityTone(iss.severity)} dot>{severityLabel(iss.severity)}</Badge>
                <span className="mc-sub" style={{ whiteSpace: "nowrap" }}>{timeAgo(iss.created_at)}</span>
              </Link>
            ))}
          </div>
        )}
        <div style={{ marginTop: 10, display: "flex", gap: 16, flexWrap: "wrap" }}>
          <Link href="/dashboard/health/errors" style={{ fontSize: 12, color: "var(--accent)" }}>
            View API errors →
          </Link>
          <Link href="/dashboard/health/issues" style={{ fontSize: 12, color: "var(--accent)" }}>
            View all issues →
          </Link>
        </div>
      </div>
      </div>

      {/* ── Quick Actions ──────────────────────────────────────── */}
      <div className="mc-panel">
        <h2>Quick Actions</h2>
        <div className="mc-actions">
          <Link href="/dashboard/repos" className="btn btn-primary">+ Connect Repository</Link>
          <Link href="/dashboard/health/scanner" className="btn btn-secondary">Run Repository Scan</Link>
          <Link href="/dashboard/health/incidents" className="btn btn-secondary">View Incidents</Link>
          <Link href="/dashboard/health/errors" className="btn btn-secondary">View API Errors</Link>
          <Link href="/dashboard/alerts" className="btn btn-secondary">View Alerts</Link>
        </div>
      </div>

      {/* ── Dashboard help (product guidance only; no account data) ── */}
      <div className="mc-panel">
        <h2>Dashboard help</h2>
        <div style={{ display: "grid", gap: 14 }}>
          {DASHBOARD_HELP.map((x) => (
            <div key={x.q}>
              <h3 style={{ margin: "0 0 4px", fontSize: 15 }}>{x.q}</h3>
              <p style={{ margin: 0, fontSize: 13.5, lineHeight: 1.6, color: "var(--muted)" }}>
                {x.a}{" "}
                <Link href={x.href} style={{ color: "var(--accent)" }}>{x.label} →</Link>
              </p>
            </div>
          ))}
        </div>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: jsonLdHtml({
              "@context": "https://schema.org",
              "@type": "FAQPage",
              mainEntity: DASHBOARD_HELP.map((x) => ({
                "@type": "Question",
                name: x.q,
                acceptedAnswer: { "@type": "Answer", text: x.a },
              })),
            }),
          }}
        />
      </div>
    </div>
  );
}
