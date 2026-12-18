import type { Metadata } from "next";
import Link from "next/link";
import { LegalFooter } from "@/components/LegalLayout";
import { LogoMark } from "@/components/Logo";
import { SITE_URL, pageOpenGraph } from "@/lib/site";
import { jsonLdHtml } from "@/lib/jsonld";

/**
 * Glossary: a genuinely distinct reference page for developers searching for
 * precise API monitoring terminology. Definitions match the language used in
 * the product documentation — no invented capabilities or dates.
 */
export const metadata: Metadata = {
  title: "API Monitoring Glossary: Key Terms Defined",
  description:
    "Plain-language definitions of API change monitoring, breaking changes, deprecations, versioning, code impact analysis and other terms developers search for.",
  alternates: { canonical: `${SITE_URL}/docs/glossary` },
  robots: { index: true, follow: true },
  openGraph: pageOpenGraph("/docs/glossary"),
};

const TERMS = [
  {
    term: "API breaking change detection",
    definition: "The practice of identifying published provider changes that can make existing API calls fail — for example a removed endpoint, renamed field, new required parameter or authentication change. Detection compares the notice with the API usage found in your own code.",
    link: "/api-breaking-changes",
    label: "API breaking change detection",
  },
  {
    term: "API change monitoring",
    definition: "Watching official provider changelogs and release notes for changes that could affect an integration, then checking those changes against the third-party APIs your code actually calls.",
    link: "/api-change-monitoring",
    label: "API change monitoring",
  },
  {
    term: "API deprecation monitoring",
    definition: "Tracking notices that an endpoint, field, parameter, SDK method or version will be removed in future. A deprecation is a migration window, not an outage; a retirement date is shown only when the provider published one.",
    link: "/api-deprecation-monitoring",
    label: "API deprecation monitoring",
  },
  {
    term: "Third-party API monitoring",
    definition: "Monitoring external services your application depends on from two sides: the provider side (changelogs and release feeds) and the code side (which endpoints, SDKs and environment variables your repositories use).",
    link: "/third-party-api-monitoring",
    label: "third-party API monitoring",
  },
  {
    term: "Code impact analysis",
    definition: "Mapping a provider change to the exact repositories, files, functions and lines that call the affected API, so a team knows what to review instead of searching the entire codebase.",
    link: "/code-impact-analysis",
    label: "code impact analysis",
  },
  {
    term: "API dependency mapping",
    definition: "An inventory of the third-party APIs used by a repository, including SDK packages, HTTP endpoints, method calls and environment variable names, each with a file path and line number.",
    link: "/docs/repository-scanner",
    label: "repository scanner",
  },
  {
    term: "Breaking change",
    definition: "A published modification to an API interface that can break an existing integration when it takes effect. See the guide on what counts as a breaking API change for the categories Breaklytix classifies.",
    link: "/docs/breaking-api-changes",
    label: "breaking API change categories",
  },
  {
    term: "Deprecation",
    definition: "A provider's warning that a surface is planned for removal. It still works today; the useful response is to migrate the affected call sites before the removal date.",
    link: "/docs/code-breaks",
    label: "deprecations in code",
  },
  {
    term: "API versioning",
    definition: "The practice of publishing dated API versions so providers can evolve behaviour. A new version can change fields or endpoints; monitoring helps you notice when a version you use is deprecated or removed.",
    link: "/docs/stripe-changelog-example",
    label: "reading a provider changelog",
  },
  {
    term: "API schema change",
    definition: "A change to the shape of a request or response — a field added, removed or renamed, or a type changed. Some schema changes are compatible; others break existing clients.",
    link: "/docs/breaking-api-changes",
    label: "breaking change categories",
  },
  {
    term: "API endpoint change alert",
    definition: "A notification that a provider changed an endpoint you call. Useful alerts include the original source, the change type, the detected code location and a confidence level.",
    link: "/docs/alerts",
    label: "alert lifecycle",
  },
  {
    term: "SDK version mismatch",
    definition: "An installed SDK major that is older than a version the product can verify as usable. Uncataloged packages are reported as not evaluated — not as safe.",
    link: "/dashboard/health/dependencies",
    label: "dependency and SDK mapper",
  },
  {
    term: "Instant repository scan",
    definition: "A no-account scan of a public GitHub repository that reports which third-party APIs it uses and a code health score. It does not require a GitHub login.",
    link: "/#instant-scan",
    label: "instant repository scan",
  },
  {
    term: "GitHub App PR check",
    definition: "An automated check on newly opened or updated pull requests: added lines are scanned, a deduplicated review comment is posted, and a commit status is set according to a per-repository severity policy.",
    link: "/docs/code-breaks",
    label: "auto-fix pull requests",
  },
  {
    term: "Blast radius / fire drill",
    definition: "A rehearsal that shows which parts of your code would be affected by a provider change before the change ships, using the same usage map as a real alert.",
    link: "/docs/impact-overview",
    label: "impact engine and fire drills",
  },
];

const FAQ = [
  {
    q: "What is API breaking change detection?",
    a: "It is the process of finding published provider changes that can break existing integrations and checking whether your code uses the affected surface. Breaklytix combines daily official-changelog monitoring with a repository scan that records file paths and line numbers.",
  },
  {
    q: "How do API breaking changes affect applications?",
    a: "When a provider removes or alters a surface your code still calls, the request can fail at runtime even though the application compiled and tests passed. The failure is usually discovered in production unless the change is monitored and mapped to code first.",
  },
  {
    q: "How can developers monitor third-party API changes?",
    a: "Inventory the APIs your code calls, watch official provider changelogs, and match each entry to your detected usage. A monitoring tool automates the fetch and matching steps while a human reviews the resulting alerts.",
  },
  {
    q: "How can you identify code affected by an API change?",
    a: "Scan the repository for SDK imports, packages, endpoint strings and environment variables with file and line references, then match the exact surface named in the provider notice against that inventory.",
  },
];

export default function GlossaryPage() {
  const url = `${SITE_URL}/docs/glossary`;
  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "WebPage",
        "@id": `${url}#page`,
        url,
        name: "API Monitoring Glossary: Key Terms Defined",
        description: metadata.description,
        isPartOf: { "@type": "WebSite", name: "Breaklytix", url: `${SITE_URL}/` },
      },
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "Home", item: `${SITE_URL}/` },
          { "@type": "ListItem", position: 2, name: "Documentation", item: `${SITE_URL}/docs` },
          { "@type": "ListItem", position: 3, name: "Glossary", item: url },
        ],
      },
      {
        "@type": "FAQPage",
        mainEntity: FAQ.map((f) => ({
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
          <nav aria-label="Documentation" style={{ display: "flex", gap: 16, fontSize: 13 }}>
            <Link href="/docs" style={{ color: "var(--muted)", textDecoration: "none" }}>Docs</Link>
            <Link href="/providers" style={{ color: "var(--muted)", textDecoration: "none" }}>Providers</Link>
            <Link href="/changelogs" style={{ color: "var(--muted)", textDecoration: "none" }}>Changelogs</Link>
          </nav>
        </div>
      </header>

      <main id="main-content" style={{ maxWidth: 860, margin: "0 auto", padding: "48px 24px 96px" }}>
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: jsonLdHtml(jsonLd) }} />
        <nav aria-label="Breadcrumb" style={{ fontSize: 13, color: "var(--muted)", marginBottom: 24 }}>
          <Link href="/">Home</Link> <span aria-hidden="true">›</span>{" "}
          <Link href="/docs">Documentation</Link> <span aria-hidden="true">›</span> Glossary
        </nav>

        <h1 className="h1" style={{ fontSize: 38, lineHeight: 1.15, marginBottom: 14 }}>API monitoring glossary</h1>
        <p style={{ fontSize: 17, lineHeight: 1.7, color: "var(--muted-strong, #55555f)", maxWidth: 700, marginBottom: 32 }}>
          Precise definitions for the terms developers use when searching for API change monitoring, breaking change
          detection, deprecation tracking and code impact analysis. Each definition links to the relevant Breaklytix guide.
        </p>

        <ol style={{ listStyle: "none", margin: 0, padding: 0, display: "grid", gap: 14 }}>
          {TERMS.map((t, i) => (
            <li key={t.term} style={{ border: "1px solid var(--border)", borderRadius: 12, padding: "16px 18px", background: "var(--surface)" }}>
              <h2 style={{ fontSize: 18, margin: "0 0 8px" }}>{t.term}</h2>
              <p style={{ fontSize: 14.5, lineHeight: 1.75, margin: "0 0 8px", color: "var(--text)" }}>{t.definition}</p>
              <Link href={t.link} style={{ fontSize: 13.5, color: "var(--accent-text, #4d7c0f)" }}>
                Learn more: {t.label} →
              </Link>
            </li>
          ))}
        </ol>

        <section style={{ marginTop: 36 }}>
          <h2 style={{ fontSize: 21, marginBottom: 12 }}>Common questions</h2>
          <div style={{ display: "grid", gap: 12 }}>
            {FAQ.map((f) => (
              <div key={f.q} style={{ border: "1px solid var(--border)", borderRadius: 12, padding: "14px 16px", background: "var(--surface)" }}>
                <h3 style={{ fontSize: 16, margin: "0 0 6px" }}>{f.q}</h3>
                <p style={{ margin: 0, fontSize: 14.5, lineHeight: 1.7, color: "var(--muted-strong, #55555f)" }}>{f.a}</p>
              </div>
            ))}
          </div>
        </section>
      </main>
      <LegalFooter />
    </>
  );
}
