import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { LegalFooter } from "@/components/LegalLayout";
import { LogoMark } from "@/components/Logo";
import { SITE_URL, pageOpenGraph } from "@/lib/site";
import { jsonLdHtml } from "@/lib/jsonld";
import {
  CLASSIFICATION_LABEL,
  INITIAL_PROVIDERS,
  fetchProviderChangelog,
  getInitialProvider,
  providerFaq,
} from "@/lib/changelogs";

export function generateStaticParams() {
  return INITIAL_PROVIDERS.map((p) => ({ provider: p.id }));
}

export async function generateMetadata({ params }: { params: Promise<{ provider: string }> }): Promise<Metadata> {
  const { provider } = await params;
  const p = getInitialProvider(provider);
  if (!p) return {};
  return {
    title: `${p.name} API Changelog: Breaking Changes & Deprecations`,
    description: `Verified ${p.name} API changelog entries tracked by Breaklytix: breaking changes, deprecations and notable updates, each linked to its official source.`,
    alternates: { canonical: `${SITE_URL}/changelogs/${p.id}` },
    robots: { index: true, follow: true },
    openGraph: pageOpenGraph(`/changelogs/${p.id}`),
  };
}

const fmt = (d: string | null) => {
  if (!d) return null;
  const date = new Date(d);
  return Number.isNaN(date.getTime()) ? null : date.toISOString().slice(0, 10);
};

const TONE: Record<string, { bg: string; fg: string; border: string }> = {
  breaking: { bg: "rgba(239,68,68,0.12)", fg: "#ff8a8a", border: "rgba(239,68,68,0.4)" },
  deprecation: { bg: "rgba(245,158,11,0.12)", fg: "#fbbf24", border: "rgba(245,158,11,0.4)" },
  change: { bg: "rgba(148,163,184,0.12)", fg: "#cbd5e1", border: "rgba(148,163,184,0.35)" },
};

export default async function ProviderChangelogPage({ params }: { params: Promise<{ provider: string }> }) {
  const { provider } = await params;
  const p = getInitialProvider(provider);
  if (!p) notFound();

  const data = await fetchProviderChangelog(p.id);
  const entries = data?.entries ?? [];
  const url = `${SITE_URL}/changelogs/${p.id}`;
  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "WebPage",
        "@id": `${url}#page`,
        url,
        name: `${p.name} API Changelog`,
        description: `Verified ${p.name} API changelog entries tracked by Breaklytix.`,
        isPartOf: { "@type": "WebSite", name: "Breaklytix", url: `${SITE_URL}/` },
      },
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "Home", item: `${SITE_URL}/` },
          { "@type": "ListItem", position: 2, name: "API Changelog Hub", item: `${SITE_URL}/changelogs` },
          { "@type": "ListItem", position: 3, name: `${p.name} changelog`, item: url },
        ],
      },
      {
        "@type": "FAQPage",
        mainEntity: providerFaq(p.name).map((f) => ({
          "@type": "Question",
          name: f.q,
          acceptedAnswer: { "@type": "Answer", text: f.a },
        })),
      },
    ],
  };

  return (
    <>
      <header style={{ position: "sticky", top: 0, zIndex: 10, background: "var(--surface)", borderBottom: "1px solid var(--border)" }}>
        <div style={{ maxWidth: 860, margin: "0 auto", padding: "14px 24px", display: "flex", alignItems: "center", justifyContent: "space-between", gap: 16 }}>
          <Link href="/" className="brand" style={{ color: "var(--text)", fontSize: 17 }}>
            <LogoMark size={26} withWordmark />
          </Link>
          <nav aria-label="Site" style={{ display: "flex", gap: 16, fontSize: 13 }}>
            <Link href="/changelogs" style={{ color: "var(--muted)", textDecoration: "none" }}>Changelog hub</Link>
            <Link href="/providers" style={{ color: "var(--muted)", textDecoration: "none" }}>Providers</Link>
          </nav>
        </div>
      </header>

      <main id="main-content" style={{ maxWidth: 860, margin: "0 auto", padding: "48px 24px 96px" }}>
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: jsonLdHtml(jsonLd) }} />
        <nav aria-label="Breadcrumb" style={{ fontSize: 13, color: "var(--muted)", marginBottom: 24 }}>
          <Link href="/">Home</Link> <span aria-hidden="true">›</span>{" "}
          <Link href="/changelogs">API changelog hub</Link> <span aria-hidden="true">›</span> {p.name}
        </nav>

        <h1 className="h1" style={{ fontSize: 38, lineHeight: 1.15, marginBottom: 14 }}>
          {p.name} API changelog
        </h1>
        <p style={{ fontSize: 17, lineHeight: 1.7, color: "var(--muted-strong, #55555f)", marginBottom: 18 }}>
          Breaking changes, deprecations and notable updates for {p.name}, collected by Breaklytix from the
          official source. {entries.length > 0 ? `${entries.length} verified entr${entries.length === 1 ? "y" : "ies"} stored.` : ""}
        </p>

        <div style={{ display: "flex", flexWrap: "wrap", gap: 10, marginBottom: 28 }}>
          <a href={p.source} target="_blank" rel="noopener noreferrer" style={{ fontSize: 13.5, fontWeight: 600, padding: "7px 14px", borderRadius: 999, border: "1px solid var(--border)", color: "var(--text)", textDecoration: "none" }}>
            Official {p.name} changelog ↗
          </a>
          {data ? (
            <>
              <span style={{ fontSize: 13.5, padding: "7px 14px", borderRadius: 999, border: "1px solid var(--border)", color: "var(--muted)" }}>
                Breaking: {data.breaking_count}
              </span>
              <span style={{ fontSize: 13.5, padding: "7px 14px", borderRadius: 999, border: "1px solid var(--border)", color: "var(--muted)" }}>
                Deprecations: {data.deprecation_count}
              </span>
            </>
          ) : null}
        </div>

        {entries.length === 0 ? (
          <div style={{ border: "1px solid var(--border)", borderRadius: 12, padding: "22px 20px", background: "var(--surface)" }}>
            <h2 style={{ fontSize: 18, margin: "0 0 8px" }}>No verified entries stored yet</h2>
            <p style={{ margin: 0, fontSize: 14.5, lineHeight: 1.7, color: "var(--muted-strong, #55555f)" }}>
              {data?.history_available === false
                ? "The change history service is temporarily unavailable. "
                : "Breaklytix has not stored a verified entry for this provider yet. "}
              Nothing is invented to fill the page: check the{" "}
              <a href={p.source} target="_blank" rel="noopener noreferrer" style={{ color: "var(--accent-text, #4d7c0f)" }}>official {p.name} changelog</a>{" "}
              in the meantime.
            </p>
          </div>
        ) : (
          <ol style={{ listStyle: "none", margin: 0, padding: 0, display: "grid", gap: 12 }}>
            {entries.map((e) => {
              const tone = TONE[e.classification] || TONE.change;
              return (
                <li key={e.id} style={{ border: "1px solid var(--border)", borderRadius: 12, padding: "16px 18px", background: "var(--surface)" }}>
                  <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "center", marginBottom: 8 }}>
                    <span style={{ fontSize: 11.5, fontWeight: 700, letterSpacing: "0.04em", textTransform: "uppercase", padding: "3px 9px", borderRadius: 999, background: tone.bg, color: tone.fg, border: `1px solid ${tone.border}` }}>
                      {CLASSIFICATION_LABEL[e.classification] || "Change"}
                    </span>
                    {e.change_type ? <code style={{ fontSize: 12 }}>{e.change_type}</code> : null}
                    {fmt(e.detected_at) ? <time dateTime={e.detected_at || undefined} style={{ fontSize: 12.5, color: "var(--muted)" }}>{fmt(e.detected_at)}</time> : null}
                  </div>
                  <p style={{ margin: "0 0 8px", fontSize: 14.5, lineHeight: 1.7 }}>{e.title}</p>
                  {e.old_value || e.new_value ? (
                    <p style={{ margin: "0 0 8px", fontSize: 13, color: "var(--muted-strong, #55555f)" }}>
                      {e.old_value ? <>Old: <code>{e.old_value}</code>. </> : null}
                      {e.new_value ? <>New: <code>{e.new_value}</code>.</> : null}
                    </p>
                  ) : null}
                  {e.source_url ? (
                    <a href={e.source_url} target="_blank" rel="noopener noreferrer" style={{ fontSize: 13, color: "var(--accent-text, #4d7c0f)" }}>
                      Original source ↗
                    </a>
                  ) : null}
                </li>
              );
            })}
          </ol>
        )}

        <section style={{ marginTop: 30 }}>
          <h2 style={{ fontSize: 20, marginBottom: 10 }}>What to watch in {p.name} changelogs</h2>
          <p style={{ fontSize: 14.5, lineHeight: 1.75, color: "var(--muted-strong, #55555f)", margin: "0 0 10px" }}>
            API change monitoring for {p.name} means watching the provider&apos;s official notices for version
            changes, removed or renamed endpoints, changed request and response fields, new required parameters,
            authentication changes, deprecations and SDK releases. The useful question is never just
            &ldquo;did {p.name} change something?&rdquo; — it is whether your own code calls the affected surface.
          </p>
          <ul style={{ margin: 0, paddingLeft: 20, fontSize: 14.5, lineHeight: 1.8 }}>
            <li>Breaking changes: endpoints, fields or parameters that are removed or altered.</li>
            <li>Deprecations: a published warning window before a surface is removed.</li>
            <li>SDK and version changes: package releases that signal a migration path.</li>
            <li>Notable behaviour changes that a static scan cannot confirm on its own.</li>
          </ul>
          <p style={{ fontSize: 13.5, lineHeight: 1.7, color: "var(--muted)", margin: "10px 0 0" }}>
            Breaklytix matches each stored notice against the {p.name} usage detected in connected repositories and
            points at the file and line. It does not claim to detect every possible API or SDK mismatch; see the{" "}
            <Link href="/docs/repository-scanner" style={{ color: "var(--accent-text, #4d7c0f)" }}>repository scanner</Link>{" "}
            and <Link href="/docs/breaking-api-changes" style={{ color: "var(--accent-text, #4d7c0f)" }}>breaking change categories</Link>.
          </p>
        </section>

        <section style={{ marginTop: 32 }}>
          <h2 style={{ fontSize: 20, marginBottom: 12 }}>{p.name} changelog questions</h2>
          <div style={{ display: "grid", gap: 12 }}>
            {providerFaq(p.name).map((f) => (
              <div key={f.q} style={{ border: "1px solid var(--border)", borderRadius: 12, padding: "14px 16px", background: "var(--surface)" }}>
                <h3 style={{ fontSize: 15.5, margin: "0 0 6px" }}>{f.q}</h3>
                <p style={{ margin: 0, fontSize: 14, lineHeight: 1.7, color: "var(--muted-strong, #55555f)" }}>{f.a}</p>
              </div>
            ))}
          </div>
        </section>

        <p style={{ marginTop: 26, fontSize: 14, lineHeight: 1.7, color: "var(--muted-strong, #55555f)" }}>
          Want to know which {p.name} APIs <em>your</em> code uses?{" "}
          <Link href="/#instant-scan" style={{ color: "var(--accent-text, #4d7c0f)" }}>Scan a public repository free</Link>{" "}
          or read <Link href="/blog/reading-api-changelogs" style={{ color: "var(--accent-text, #4d7c0f)" }}>how to read a changelog</Link>.
        </p>
      </main>
      <LegalFooter />
    </>
  );
}
