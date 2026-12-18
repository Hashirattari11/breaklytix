import type { Metadata } from "next";
import Link from "next/link";
import BlogShell from "@/components/BlogShell";
import { BreadcrumbJsonLd } from "@/components/JsonLd";
import { BLOG_ARTICLES, categories } from "@/lib/blog";
import { jsonLdHtml } from "@/lib/jsonld";
import { SITE_NAME, SITE_URL, pageOpenGraph } from "@/lib/site";

export const metadata: Metadata = {
  title: "API Change Monitoring Blog & Developer Guides",
  description:
    "Practical guides on API changelogs, deprecations, breaking changes and finding the code affected by provider changes — written for developers.",
  alternates: { canonical: `${SITE_URL}/blog` },
  robots: { index: true, follow: true },
  openGraph: pageOpenGraph("/blog"),
};

const jsonLd = {
  "@context": "https://schema.org",
  "@graph": [
    { "@type": "Blog", name: `${SITE_NAME} Engineering Blog`, url: `${SITE_URL}/blog`, publisher: { "@type": "Organization", name: SITE_NAME, url: `${SITE_URL}/` } },
    {
      "@type": "ItemList",
      itemListElement: BLOG_ARTICLES.map((a, i) => ({
        "@type": "ListItem",
        position: i + 1,
        url: `${SITE_URL}/blog/${a.slug}`,
        name: a.title,
      })),
    },
  ],
};

const fmt = (d: string) => new Date(d).toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric", timeZone: "UTC" });

export default function BlogIndexPage() {
  return (
    <BlogShell breadcrumb={<><Link href="/">Home</Link> <span aria-hidden="true">›</span> Blog</>}>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: jsonLdHtml(jsonLd) }} />
      <BreadcrumbJsonLd name="Blog" path="/blog" />
      <h1 className="h1" style={{ fontSize: 38, lineHeight: 1.15, marginBottom: 14 }}>API change monitoring, explained for developers</h1>
      <p className="p" style={{ fontSize: 17, lineHeight: 1.7, maxWidth: 700, marginBottom: 36, color: "var(--muted-strong, #55555f)" }}>
        Working methods for reading provider changelogs, handling deprecations and finding the exact code a change affects. No rankings, no vendor hype — just the workflow.
      </p>

      <section style={{ marginBottom: 30 }}>
        <h2 className="h2" style={{ fontSize: 18, marginBottom: 10 }}>What these guides cover</h2>
        <ul style={{ margin: 0, paddingLeft: 20, display: "grid", gap: 8, fontSize: 14.5, lineHeight: 1.7, color: "var(--muted-strong, #55555f)" }}>
          <li>API change monitoring and how to track provider changelogs without missing what affects your code.</li>
          <li>Breaking API changes, API versioning and deprecation notices — and when each one needs action.</li>
          <li>Third-party API dependencies, SDK version mismatches and the limits of static detection.</li>
          <li>Code impact analysis: finding the affected files, call sites and lines after a provider change.</li>
          <li>Practical GitHub repository scanning and an API change monitoring workflow for engineering teams.</li>
        </ul>
        <p style={{ margin: "12px 0 0", fontSize: 13.5, color: "var(--muted)" }}>
          Every guide stands on its own and links to the relevant{" "}
          <Link href="/docs" style={{ color: "var(--accent-text, #4d7c0f)" }}>documentation</Link>{" "}
          and{" "}
          <Link href="/api-change-monitoring" style={{ color: "var(--accent-text, #4d7c0f)" }}>product workflow</Link>{" "}
          only where it is genuinely useful.
        </p>
      </section>

      <section style={{ marginBottom: 36 }}>
        <h2 className="h2" style={{ fontSize: 18, marginBottom: 12 }}>Topics</h2>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 10 }}>
          {categories().map((c) => (
            <Link
              key={c.slug}
              href={`/blog/category/${c.slug}`}
              style={{ fontSize: 13.5, fontWeight: 600, padding: "7px 14px", borderRadius: 999, border: "1px solid var(--border, #e5e7eb)", textDecoration: "none", color: "var(--text)" }}
            >
              {c.label}
            </Link>
          ))}
        </div>
      </section>

      <section>
        <h2 className="h2" style={{ fontSize: 18, marginBottom: 12 }}>Latest articles</h2>
        <div style={{ display: "grid", gap: 14 }}>
          {BLOG_ARTICLES.map((a) => (
            <article key={a.slug} style={{ border: "1px solid var(--border, #e5e7eb)", borderRadius: 12, padding: "18px 20px", background: "var(--surface, #fff)" }}>
              <div style={{ fontSize: 12.5, color: "var(--muted)", marginBottom: 6 }}>
                {a.categoryLabel} · <time dateTime={a.publishedAt}>{fmt(a.publishedAt)}</time> · {a.readingMinutes} min read
              </div>
              <h3 style={{ fontSize: 19, lineHeight: 1.3, margin: "0 0 8px" }}>
                <Link href={`/blog/${a.slug}`} style={{ color: "var(--text)", textDecoration: "none" }}>{a.title}</Link>
              </h3>
              <p style={{ fontSize: 14.5, lineHeight: 1.65, margin: 0, color: "var(--muted-strong, #55555f)" }}>{a.description}</p>
            </article>
          ))}
        </div>
      </section>
    </BlogShell>
  );
}
