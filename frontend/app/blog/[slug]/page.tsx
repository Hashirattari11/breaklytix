import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import BlogShell from "@/components/BlogShell";
import { BLOG_ARTICLES, BLOG_FAQS, getArticle, relatedArticles, type BlogBlock } from "@/lib/blog";
import { jsonLdHtml } from "@/lib/jsonld";
import { SITE_NAME, SITE_URL, pageOpenGraph } from "@/lib/site";

export function generateStaticParams() {
  return BLOG_ARTICLES.map((a) => ({ slug: a.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const { slug } = await params;
  const a = getArticle(slug);
  if (!a) return {};
  return {
    title: a.title,
    description: a.description,
    alternates: { canonical: `${SITE_URL}/blog/${a.slug}` },
    robots: { index: true, follow: true },
    openGraph: {
      ...pageOpenGraph(`/blog/${a.slug}`),
      type: "article",
      publishedTime: a.publishedAt,
      modifiedTime: a.updatedAt,
      title: a.title,
      description: a.description,
      images: [{ url: a.featuredImage, width: 1200, height: 630, alt: a.featuredImageAlt }],
    },
  };
}

const fmt = (d: string) => new Date(d).toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric", timeZone: "UTC" });

function Block({ block }: { block: BlogBlock }) {
  switch (block.type) {
    case "h2":
      return <h2 className="h2" style={{ fontSize: 22, lineHeight: 1.3, margin: "32px 0 12px" }}>{block.text}</h2>;
    case "h3":
      return <h3 style={{ fontSize: 17, lineHeight: 1.35, margin: "24px 0 10px" }}>{block.text}</h3>;
    case "p":
      return <p style={{ fontSize: 15.5, lineHeight: 1.8, margin: "0 0 16px", color: "var(--text)" }}>{block.text}</p>;
    case "list":
      return (
        <ul style={{ margin: "0 0 18px", paddingLeft: 22, display: "grid", gap: 8, fontSize: 15.5, lineHeight: 1.7 }}>
          {block.items.map((item, i) => <li key={i}>{item}</li>)}
        </ul>
      );
    case "code":
      return (
        <pre style={{ background: "var(--p-surface-2, #17171a)", border: "1px solid var(--border, #232327)", borderRadius: 10, padding: "14px 16px", overflowX: "auto", fontSize: 13.5, lineHeight: 1.6, margin: "0 0 18px" }}>
          <code>{block.text}</code>
        </pre>
      );
    case "callout":
      return (
        <aside style={{ borderLeft: "3px solid var(--accent, #c8f542)", background: "var(--p-bg-soft, #101012)", borderRadius: "0 10px 10px 0", padding: "14px 18px", margin: "0 0 20px", fontSize: 14.5, lineHeight: 1.7 }}>
          {block.text}
        </aside>
      );
  }
}

export default async function BlogArticlePage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const a = getArticle(slug);
  if (!a) notFound();
  const related = relatedArticles(a);
  const url = `${SITE_URL}/blog/${a.slug}`;

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: a.title,
    description: a.description,
    url,
    mainEntityOfPage: { "@type": "WebPage", "@id": url },
    datePublished: a.publishedAt,
    dateModified: a.updatedAt,
    inLanguage: "en",
    articleSection: a.categoryLabel,
    author: { "@type": "Organization", name: a.author, url: `${SITE_URL}/blog` },
    publisher: {
      "@type": "Organization",
      name: SITE_NAME,
      url: `${SITE_URL}/`,
      logo: { "@type": "ImageObject", url: `${SITE_URL}/logo.png` },
    },
    image: { "@type": "ImageObject", url: a.featuredImage, width: 1200, height: 630 },
    keywords: a.tags.join(", "),
  };
  const faqs = BLOG_FAQS[a.slug] || [];
  const breadcrumbLd = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      { "@type": "ListItem", position: 1, name: "Home", item: `${SITE_URL}/` },
      { "@type": "ListItem", position: 2, name: "Blog", item: `${SITE_URL}/blog` },
      { "@type": "ListItem", position: 3, name: a.title, item: url },
    ],
  };

  return (
    <BlogShell
      breadcrumb={
        <>
          <Link href="/">Home</Link> <span aria-hidden="true">›</span>{" "}
          <Link href="/blog">Blog</Link> <span aria-hidden="true">›</span>{" "}
          <Link href={`/blog/category/${a.category}`}>{a.categoryLabel}</Link>
        </>
      }
    >
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: jsonLdHtml(jsonLd) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: jsonLdHtml(breadcrumbLd) }} />
      {faqs.length > 0 ? (
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: jsonLdHtml({
              "@context": "https://schema.org",
              "@type": "FAQPage",
              mainEntity: faqs.map((f) => ({
                "@type": "Question",
                name: f.q,
                acceptedAnswer: { "@type": "Answer", text: f.a },
              })),
            }),
          }}
        />
      ) : null}

      <article>
        <div style={{ fontSize: 12.5, color: "var(--muted)", marginBottom: 10 }}>
          <Link href={`/blog/category/${a.category}`} style={{ color: "var(--accent-text, #4d7c0f)", textDecoration: "none", fontWeight: 600 }}>
            {a.categoryLabel}
          </Link>{" "}
          · <time dateTime={a.publishedAt}>{fmt(a.publishedAt)}</time> · {a.readingMinutes} min read
        </div>
        <h1 className="h1" style={{ fontSize: 38, lineHeight: 1.15, margin: "0 0 16px" }}>{a.title}</h1>
        <p style={{ fontSize: 17, lineHeight: 1.7, color: "var(--muted-strong, #55555f)", margin: "0 0 24px" }}>{a.description}</p>

        {/* eslint-disable-next-line @next/next/no-img-element -- site OG image used as article featured image */}
        <img
          src={a.featuredImage}
          alt={a.featuredImageAlt}
          width={1200}
          height={630}
          style={{ width: "100%", height: "auto", borderRadius: 12, border: "1px solid var(--border, #232327)", display: "block", marginBottom: 28 }}
        />

        <div style={{ fontSize: 13.5, color: "var(--muted)", borderBottom: "1px solid var(--border, #232327)", paddingBottom: 16, marginBottom: 24 }}>
          By {a.author} · Published <time dateTime={a.publishedAt}>{fmt(a.publishedAt)}</time>
          {a.updatedAt !== a.publishedAt ? (
            <> · Updated <time dateTime={a.updatedAt}>{fmt(a.updatedAt)}</time></>
          ) : null}
        </div>

        {a.blocks.map((b, i) => <Block key={i} block={b} />)}
      </article>

        {faqs.length > 0 && (
          <section style={{ marginTop: 36 }}>
            <h2 className="h2" style={{ fontSize: 22, margin: "0 0 12px" }}>Questions developers ask</h2>
            <div style={{ display: "grid", gap: 12 }}>
              {faqs.map((f) => (
                <div key={f.q} style={{ border: "1px solid var(--border)", borderRadius: 12, padding: "14px 16px", background: "var(--surface)" }}>
                  <h3 style={{ fontSize: 16, margin: "0 0 6px" }}>{f.q}</h3>
                  <p style={{ margin: 0, fontSize: 14.5, lineHeight: 1.7, color: "var(--muted-strong, #55555f)" }}>{f.a}</p>
                </div>
              ))}
            </div>
          </section>
        )}

      <section style={{ marginTop: 40, border: "1px solid var(--border, #232327)", borderRadius: 12, padding: 20, background: "var(--p-bg-soft, #101012)" }}>
        <h2 className="h2" style={{ fontSize: 18, margin: "0 0 8px" }}>Product connection</h2>
        <p style={{ fontSize: 14.5, lineHeight: 1.7, margin: "0 0 14px", color: "var(--muted-strong, #b8b8c0)" }}>
          Breaklytix applies this workflow across connected repositories: it watches official provider changelogs and points at the files and lines where a change is used. You keep the decision and the verification.
        </p>
        <Link href={a.productHref} className="btn btn-primary" style={{ fontSize: 14, padding: "10px 18px" }}>{a.productCta}</Link>
      </section>

      {related.length > 0 && (
        <section style={{ marginTop: 36 }}>
          <h2 className="h2" style={{ fontSize: 18, marginBottom: 12 }}>Related articles</h2>
          <div style={{ display: "grid", gap: 10 }}>
            {related.map((r) => (
              <Link key={r.slug} href={`/blog/${r.slug}`} style={{ color: "var(--accent-text, #4d7c0f)", fontSize: 14.5, textDecoration: "none" }}>
                {r.title}
              </Link>
            ))}
          </div>
        </section>
      )}
    </BlogShell>
  );
}
