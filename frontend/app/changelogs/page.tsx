import type { Metadata } from "next";
import Link from "next/link";
import { LegalFooter } from "@/components/LegalLayout";
import { LogoMark } from "@/components/Logo";
import { BreadcrumbJsonLd } from "@/components/JsonLd";
import { SITE_URL, pageOpenGraph } from "@/lib/site";
import { jsonLdHtml } from "@/lib/jsonld";
import { INITIAL_PROVIDERS } from "@/lib/changelogs";

/**
 * Public API changelog hub.
 *
 * Initial target providers only (OpenAI, Stripe, Twilio, Shopify) until other
 * providers have verified, reliable public data. Entries come from the
 * Breaklytix backend, which stores only officially sourced changelog events.
 * If history is unavailable we say so and link the official changelog.
 */
export const metadata: Metadata = {
  title: "Public API Changelog Hub",
  description:
    "Verified changelog entries for the third-party APIs Breaklytix monitors — Stripe, OpenAI, Twilio and Shopify first, each with its official source.",
  alternates: { canonical: `${SITE_URL}/changelogs` },
  robots: { index: true, follow: true },
  openGraph: pageOpenGraph("/changelogs"),
};

export default function ChangelogHubPage() {
  const url = `${SITE_URL}/changelogs`;
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    url,
    name: "Public API Changelog Hub",
    description: "Verified changelog entries for monitored third-party APIs, each linked to its official source.",
    isPartOf: { "@type": "WebSite", name: "Breaklytix", url: `${SITE_URL}/` },
    mainEntity: {
      "@type": "ItemList",
      itemListElement: INITIAL_PROVIDERS.map((p, i) => ({
        "@type": "ListItem",
        position: i + 1,
        name: `${p.name} changelog`,
        url: `${url}/${p.id}`,
      })),
    },
  };

  return (
    <>
      <header style={{ position: "sticky", top: 0, zIndex: 10, background: "var(--surface)", borderBottom: "1px solid var(--border)" }}>
        <div style={{ maxWidth: 860, margin: "0 auto", padding: "14px 24px", display: "flex", alignItems: "center", justifyContent: "space-between", gap: 16 }}>
          <Link href="/" className="brand" style={{ color: "var(--text)", fontSize: 17 }}>
            <LogoMark size={26} withWordmark />
          </Link>
          <nav aria-label="Site" style={{ display: "flex", gap: 16, fontSize: 13 }}>
            <Link href="/providers" style={{ color: "var(--muted)", textDecoration: "none" }}>Providers</Link>
            <Link href="/blog" style={{ color: "var(--muted)", textDecoration: "none" }}>Blog</Link>
            <Link href="/docs" style={{ color: "var(--muted)", textDecoration: "none" }}>Docs</Link>
          </nav>
        </div>
      </header>

      <main style={{ maxWidth: 860, margin: "0 auto", padding: "48px 24px 96px" }}>
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: jsonLdHtml(jsonLd) }} />
        <BreadcrumbJsonLd name="API Changelog Hub" path="/changelogs" />
        <h1 className="h1" style={{ fontSize: 38, lineHeight: 1.15, marginBottom: 14 }}>API changelog hub</h1>
        <p style={{ fontSize: 17, lineHeight: 1.7, color: "var(--muted-strong, #55555f)", maxWidth: 700, marginBottom: 30 }}>
          Verified change history for the third-party APIs Breaklytix monitors. Every entry comes from an
          official provider source; when no verified entry is stored yet, the page says so and links the
          official changelog instead.
        </p>

        <div style={{ display: "grid", gap: 14 }}>
          {INITIAL_PROVIDERS.map((p) => (
            <article key={p.id} style={{ border: "1px solid var(--border)", borderRadius: 12, padding: "18px 20px", background: "var(--surface)" }}>
              <div style={{ fontSize: 12.5, color: "var(--muted)", marginBottom: 6 }}>{p.category}</div>
              <h2 style={{ fontSize: 20, margin: "0 0 8px" }}>
                <Link href={`/changelogs/${p.id}`} style={{ color: "var(--text)", textDecoration: "none" }}>
                  {p.name} API changelog
                </Link>
              </h2>
              <p style={{ fontSize: 14.5, lineHeight: 1.65, margin: "0 0 10px", color: "var(--muted-strong, #55555f)" }}>
                Breaking changes, deprecations and notable API updates for {p.name}, with the official source for each entry.
              </p>
              <a href={p.source} target="_blank" rel="noopener noreferrer" style={{ fontSize: 13.5, color: "var(--accent-text, #4d7c0f)" }}>
                Official {p.name} changelog ↗
              </a>
            </article>
          ))}
        </div>

        <p style={{ marginTop: 26, fontSize: 14, lineHeight: 1.7, color: "var(--muted-strong, #55555f)" }}>
          More providers are added only after their public data source is verified and reliable. See the{" "}
          <Link href="/providers" style={{ color: "var(--accent-text, #4d7c0f)" }}>full provider directory</Link> for all 44 monitored APIs,
          or read <Link href="/blog/reading-api-changelogs" style={{ color: "var(--accent-text, #4d7c0f)" }}>how to read an API changelog</Link>.
        </p>
      </main>
      <LegalFooter />
    </>
  );
}
