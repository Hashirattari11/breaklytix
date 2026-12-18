"use client";

import { useEffect, useRef, useState } from "react";
import { PROVIDER_REGISTRY } from "../lib/providers/registry";
import type { ProviderCategory } from "../lib/providers/types";

/**
 * Below-fold "Supported APIs" grid.
 *
 * Split out of LandingClient so the 44-provider registry is no longer in the
 * initial JS bundle. Rendered after hydration with an SSR placeholder in the
 * parent, which keeps the #apis anchor and prevents layout shift.
 */
const CATEGORY_COLORS: Record<ProviderCategory, string> = {
  payment: "#635bff",
  communication: "#f22f46",
  cloud: "#06b6d4",
  ai: "#a78bfa",
  analytics: "#f59e0b",
  database: "#22c55e",
  devtools: "#1f2328",
  media: "#ec4899",
  other: "#64748b",
};

const capitalize = (s: string) => (s ? s.charAt(0).toUpperCase() + s.slice(1) : s);

export default function LandingApis() {
  const ref = useRef<HTMLDivElement>(null);
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      setVisible(true);
      return;
    }
    const io = new IntersectionObserver(([e]) => {
      if (e.isIntersecting) { setVisible(true); io.disconnect(); }
    }, { threshold: 0.1 });
    io.observe(el);
    return () => io.disconnect();
  }, []);

  return (
    <section id="apis" className="section" style={{ background: "var(--surface)" }} aria-labelledby="apis-title">
      <div className="container">
        <div className="section-header">
          <h2 id="apis-title" style={{ fontSize: "clamp(28px, 4vw, 40px)", fontWeight: 800, lineHeight: 1.2, margin: "0 0 12px" }}>Supported APIs</h2>
          <p className="section-subheadline">
            We detect and monitor <strong style={{ color: "var(--accent)" }}>{PROVIDER_REGISTRY.length} third-party APIs</strong> — payments, communication, cloud, AI, analytics, databases and more.
          </p>
        </div>
        <div
          ref={ref}
          className="lp-apis-grid"
          style={{ display: "grid", gridTemplateColumns: "repeat(5, 1fr)", gap: 20, maxWidth: 1200, margin: "0 auto", opacity: visible ? 1 : 0, transition: "opacity 0.6s ease" }}
        >
          {PROVIDER_REGISTRY.map((api) => (
            <div key={api.id} className="lp-api-card">
              <div className="lp-api-logo" style={{ background: CATEGORY_COLORS[api.category] || "#64748b" }}>{api.displayName.charAt(0)}</div>
              <h3 style={{ fontSize: 16, fontWeight: 700, margin: "0 0 4px" }}>{api.displayName}</h3>
              <span style={{ display: "inline-flex", alignItems: "center", padding: "2px 8px", borderRadius: 999, fontSize: 11, fontWeight: 600, background: "var(--green-bg)", color: "var(--green)", textTransform: "uppercase", letterSpacing: "0.05em", marginBottom: 12 }}>
                {api.monitoringStatus === "supported" ? "Monitored" : "Detected"}
              </span>
              <p style={{ fontSize: 12, color: "var(--muted)", margin: 0, lineHeight: 1.5 }}>
                {capitalize(api.category)} · {api.detectionEnabled ? "Detection active" : "Detection ready"}
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
