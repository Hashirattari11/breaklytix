import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import BlogShell from "@/components/BlogShell";
import { BLOG_ARTICLES, categories, categoryArticles } from "@/lib/blog";
import { jsonLdHtml } from "@/lib/jsonld";
import { SITE_NAME, SITE_URL, pageOpenGraph } from "@/lib/site";

export function generateStaticParams() {
  return categories().map((c) => ({ category: c.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ category: string }> }): Promise<Metadata> {
  const { category } = await params;
  const c = categories().find((x) => x.slug === category);
  if (!c) return {};
  return {
    title: `${c.label} Articles`,
    description: `Practical ${c.label.toLowerCase()} guides for developers — changelog reading, deprecations, breaking changes and code impact, explained with real workflows.`,
    alternates: { canonical: `${SITE_URL}/blog/category/${c.slug}` },
    robots: { index: true, follow: true },
    openGraph: pageOpenGraph(`/blog/category/${c.slug}`),
  };
}

const fmt = (d: string) => new Date(d).toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric", timeZone: "UTC" });

export default async function BlogCategoryPage({ params }: { params: Promise<{ category: string }> }) {
  const { category } = await params;
  const c = categories().find((x) => x.slug === category);
  if (!c) notFound();
  const articles = categoryArticles(category);
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "CollectionPage",
    name: `${c.label} articles`,
    url: `${SITE_URL}/blog/category/${c.slug}`,
    isPartOf: { "@type": "WebSite", name: SITE_NAME, url: `${SITE_URL}/` },
    mainEntity: {
      "@type": "ItemList",
      itemListElement: articles.map((a, i) => ({ "@type": "ListItem", position: i + 1, url: `${SITE_URL}/blog/${a.slug}`, name: a.title })),
    },
  };

  return (
    <BlogShell breadcrumb={<><Link href="/">Home</Link> <span aria-hidden="true">›</span> <Link href="/blog">Blog</Link> <span aria-hidden="true">›</span> {c.label}</>}>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: jsonLdHtml(jsonLd) }} />
      <h1 className="h1" style={{ fontSize: 38, lineHeight: 1.15, marginBottom: 14 }}>{c.label}</h1>
      <p style={{ fontSize: 16, lineHeight: 1.7, color: "var(--muted-strong, #55555f)", margin: "0 0 28px" }}>
        {articles.length} article{articles.length !== 1 ? "s" : ""} in this topic. Every article stands on its own and links to the product workflow only where it is relevant.
      </p>
      <p style={{ fontSize: 14.5, lineHeight: 1.75, color: "var(--muted-strong, #55555f)", margin: "0 0 24px", maxWidth: 700 }}>
        These {c.label.toLowerCase()} guides answer practical developer questions: how to monitor external API
        dependencies, interpret provider changelogs and deprecation notices, recognise a breaking API change,
        and find the affected files and call sites in a GitHub repository. Each guide explains the workflow first;
        the connection to Breaklytix monitoring is a single contextual next step, not the point of the article.
      </p>
      <div style={{ display: "grid", gap: 14 }}>
        {articles.map((a) => (
          <article key={a.slug} style={{ border: "1px solid var(--border, #e5e7eb)", borderRadius: 12, padding: "18px 20px", background: "var(--surface, #fff)" }}>
            <div style={{ fontSize: 12.5, color: "var(--muted)", marginBottom: 6 }}><time dateTime={a.publishedAt}>{fmt(a.publishedAt)}</time> · {a.readingMinutes} min read</div>
            <h2 style={{ fontSize: 19, margin: "0 0 8px" }}><Link href={`/blog/${a.slug}`} style={{ color: "var(--text)", textDecoration: "none" }}>{a.title}</Link></h2>
            <p style={{ fontSize: 14.5, lineHeight: 1.65, margin: 0, color: "var(--muted-strong, #55555f)" }}>{a.description}</p>
          </article>
        ))}
      </div>
      <p style={{ marginTop: 28, fontSize: 14 }}><Link href="/blog" style={{ color: "var(--accent-text, #4d7c0f)" }}>← All articles ({BLOG_ARTICLES.length})</Link></p>
    </BlogShell>
  );
}
