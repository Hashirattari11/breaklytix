"use client";

import { useCallback, useMemo, useState } from "react";
import { Nav, Spinner } from "@/components/ui";

/**
 * Dependency & SDK version mapper.
 *
 * Reads manifest files locally in the browser, sends only their text to the
 * authenticated API, and renders the deterministic result. Nothing is stored
 * server-side. Unsupported packages are listed as "not evaluated" — never as
 * safe.
 */
const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";
const SUPPORTED = ["package.json", "requirements.txt", "pyproject.toml", "go.mod", "Gemfile.lock", "composer.json", "Pipfile"];
const MAX_FILES = 10;

type SdkMatch = {
  provider: string; package: string; ecosystem: string; file: string;
  installed: string; latest_known_major: number | null;
  status: "current" | "outdated" | "unknown_latest";
  severity: "info" | "warning" | "high";
  confidence: "high" | "medium"; evidence: string; reason: string;
};
type AnalyzeOut = {
  files_parsed: string[];
  files_rejected: { path: string; reason: string }[];
  ecosystems: Record<string, number>;
  sdks: SdkMatch[];
  unsupported: { package: string; ecosystem: string; reason: string }[];
  summary: Record<string, number>;
  note: string;
};

const STATUS_LABEL: Record<string, string> = {
  outdated: "Outdated major",
  current: "Current major",
  unknown_latest: "Latest unknown",
};

export default function DependencyMapperPage() {
  const [files, setFiles] = useState<{ path: string; content: string }[]>([]);
  const [result, setResult] = useState<AnalyzeOut | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const onFiles = useCallback(async (list: FileList | null) => {
    setError(null);
    setResult(null);
    if (!list || list.length === 0) return;
    const picked = Array.from(list).slice(0, MAX_FILES);
    const read: { path: string; content: string }[] = [];
    for (const f of picked) {
      const base = f.name;
      if (!SUPPORTED.includes(base)) {
        setError(`"${base}" is not a supported manifest. Supported: ${SUPPORTED.join(", ")}.`);
        continue;
      }
      if (f.size > 300_000) {
        setError(`"${base}" is larger than 300 KB and was skipped.`);
        continue;
      }
      read.push({ path: f.webkitRelativePath || base, content: await f.text() });
    }
    setFiles(read);
  }, []);

  const analyze = useCallback(async () => {
    if (files.length === 0) return;
    const token = localStorage.getItem("autofix_token");
    if (!token) { setError("Your session has expired. Please sign in again."); return; }
    setBusy(true); setError(null);
    try {
      const res = await fetch(`${API_BASE}/dependencies/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json", Authorization: `Bearer ${token}` },
        body: JSON.stringify({ files }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) { setError(data.detail || `Analysis failed (HTTP ${res.status}).`); return; }
      setResult(data as AnalyzeOut);
    } catch {
      setError("Could not reach the server. Check your connection and try again.");
    } finally {
      setBusy(false);
    }
  }, [files]);

  const summary = useMemo(() => result?.summary ?? null, [result]);

  return (
    <>
      <Nav />
      <main className="container page">
        <h1 style={{ marginBottom: 4 }}>Dependency &amp; SDK mapper</h1>
        <p className="muted" style={{ marginTop: 0, maxWidth: 680 }}>
          Upload your manifests to check cataloged provider SDKs against known-usable major versions.
          Supported: {SUPPORTED.join(", ")}. Up to {MAX_FILES} files, 300 KB each.
        </p>

        {error ? <div className="error-box" style={{ marginBottom: 16 }}>{error}</div> : null}

        <section className="card" style={{ maxWidth: 760 }}>
          <label style={{ display: "block", fontWeight: 600, marginBottom: 8 }} htmlFor="manifest-input">
            Manifest files
          </label>
          <input
            id="manifest-input"
            type="file"
            multiple
            accept=".json,.txt,.toml,.mod,.lock"
            onChange={(e) => void onFiles(e.target.files)}
            style={{ marginBottom: 12 }}
          />
          {files.length > 0 ? (
            <p className="muted small" style={{ margin: "0 0 12px" }}>
              Ready: {files.map((f) => f.path.split("/").pop()).join(", ")}
            </p>
          ) : null}
          <button className="btn btn-primary" onClick={() => void analyze()} disabled={busy || files.length === 0}>
            {busy ? <><Spinner /> Analyzing…</> : "Analyze manifests"}
          </button>
        </section>

        {result ? (
          <section style={{ marginTop: 24, display: "grid", gap: 16 }}>
            {summary ? (
              <div style={{ display: "flex", flexWrap: "wrap", gap: 10 }}>
                {[
                  ["SDK matches", summary.sdk_matches],
                  ["Outdated", summary.outdated],
                  ["Unknown latest", summary.unknown_latest],
                  ["Current", summary.current],
                  ["Not evaluated", summary.unsupported_packages],
                ].map(([label, value]) => (
                  <div key={String(label)} style={{ border: "1px solid var(--border)", borderRadius: 10, padding: "10px 16px", minWidth: 130 }}>
                    <div style={{ fontSize: 12, color: "var(--muted)" }}>{label}</div>
                    <div style={{ fontSize: 20, fontWeight: 800 }}>{value}</div>
                  </div>
                ))}
              </div>
            ) : null}

            <div className="card">
              <h2 style={{ marginTop: 0, fontSize: 17 }}>Cataloged SDKs</h2>
              {result.sdks.length === 0 ? (
                <p className="muted" style={{ margin: 0 }}>No cataloged provider SDK was found in the uploaded manifests.</p>
              ) : (
                <div style={{ display: "grid", gap: 10 }}>
                  {result.sdks.map((s, i) => (
                    <div key={`${s.package}-${s.ecosystem}-${i}`} style={{ border: "1px solid var(--border)", borderRadius: 10, padding: "12px 14px" }}>
                      <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "baseline", justifyContent: "space-between" }}>
                        <strong style={{ fontSize: 14.5 }}>{s.provider} · <code>{s.package}</code></strong>
                        <span style={{ fontSize: 12.5, fontWeight: 700, color: s.status === "outdated" ? "#fbbf24" : s.status === "current" ? "var(--green)" : "var(--muted)" }}>
                          {STATUS_LABEL[s.status] || s.status}
                        </span>
                      </div>
                      <div style={{ fontSize: 13, color: "var(--muted)", marginTop: 4 }}>
                        {s.file} · installed <code>{s.installed}</code>
                        {s.latest_known_major !== null ? <> · known-usable major <code>{s.latest_known_major}</code></> : null}
                        {" · "}confidence <strong>{s.confidence}</strong>
                      </div>
                      <div style={{ fontSize: 13, marginTop: 4 }}>{s.reason}</div>
                      <div style={{ fontSize: 12.5, color: "var(--muted)", marginTop: 2 }}>Evidence: {s.evidence}</div>
                    </div>
                  ))}
                </div>
              )}
            </div>

            {result.unsupported.length > 0 ? (
              <div className="card">
                <h2 style={{ marginTop: 0, fontSize: 17 }}>Not evaluated ({result.unsupported.length})</h2>
                <p className="muted small" style={{ marginTop: 0 }}>
                  These packages are not cataloged provider SDKs. They are neither safe nor vulnerable according to this check.
                </p>
                <ul style={{ margin: 0, paddingLeft: 20, fontSize: 13.5, lineHeight: 1.8, maxHeight: 260, overflowY: "auto" }}>
                  {result.unsupported.map((u) => <li key={`${u.ecosystem}-${u.package}`}><code>{u.package}</code> <span className="muted">({u.ecosystem})</span></li>)}
                </ul>
              </div>
            ) : null}

            {result.files_rejected.length > 0 ? (
              <div className="card">
                <h2 style={{ marginTop: 0, fontSize: 17 }}>Rejected files</h2>
                <ul style={{ margin: 0, paddingLeft: 20, fontSize: 13.5, lineHeight: 1.8 }}>
                  {result.files_rejected.map((f) => <li key={f.path}><code>{f.path}</code> — {f.reason}</li>)}
                </ul>
              </div>
            ) : null}

            <p className="muted small" style={{ margin: 0 }}>{result.note}</p>
          </section>
        ) : null}
      </main>
    </>
  );
}
