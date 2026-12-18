import type { MetadataRoute } from "next";
import { CONTENT_UPDATED, SITE_URL } from "@/lib/site";
import { DOCS } from "@/lib/docs";
import { DOC_SEO } from "@/lib/docs-seo";
import { BLOG_ARTICLES, categories } from "@/lib/blog";

/**
 * Single source of truth for `/sitemap.xml`.
 *
 * 29 URLs is small enough for one flat urlset, so that is what we ship: one
 * file a person can open and read top to bottom. A sitemap index would add a
 * second hop for the crawler and nothing else at this size.
 *
 * `lastModified` is a real per-route date (see CONTENT_UPDATED and
 * DOC_SEO[slug].updated), never `new Date()`. A build timestamp makes every URL
 * look modified on every deploy, and crawlers discount that to noise — which
 * throws away the one signal that gets a genuinely changed page recrawled.
 */
type SitemapEntry = MetadataRoute.Sitemap[number];

const absolute = (path: string) => (path === "/" ? SITE_URL : `${SITE_URL}${path}`);

// Marketing routes that carry the commercial intent.
const CORE_PAGES: { path: string; priority: number; changeFrequency: SitemapEntry["changeFrequency"] }[] = [
  { path: "/", priority: 1, changeFrequency: "weekly" },
  { path: "/pricing", priority: 0.9, changeFrequency: "weekly" },
  { path: "/providers", priority: 0.8, changeFrequency: "weekly" },
  { path: "/docs", priority: 0.8, changeFrequency: "weekly" },
  { path: "/api-change-monitoring", priority: 0.7, changeFrequency: "monthly" },
  { path: "/api-breaking-changes", priority: 0.7, changeFrequency: "monthly" },
  { path: "/api-deprecation-monitoring", priority: 0.7, changeFrequency: "monthly" },
  { path: "/code-impact-analysis", priority: 0.7, changeFrequency: "monthly" },
  { path: "/third-party-api-monitoring", priority: 0.7, changeFrequency: "monthly" },
  { path: "/about", priority: 0.5, changeFrequency: "monthly" },
  { path: "/security", priority: 0.4, changeFrequency: "monthly" },
  { path: "/contact", priority: 0.3, changeFrequency: "monthly" },
];

// Policy pages must be crawlable and indexable, but they are not acquisition
// pages, so they sit at the bottom of the priority range.
const LEGAL_PAGES: { path: string; priority: number }[] = [
  { path: "/privacy", priority: 0.3 },
  { path: "/terms", priority: 0.3 },
  { path: "/acceptable-use", priority: 0.2 },
  { path: "/cookies", priority: 0.2 },
];

// The flagship explainer gets weekly crawl frequency. The other articles —
// including the two long-form guides — are reference material and stay monthly.
const FLAGSHIP_DOC = "breaking-api-changes";

// Public API changelog hub. Only providers whose public data source is
// verified get a page (see frontend/lib/changelogs.ts). The date is the real
// creation date of these pages, not a build timestamp.
const CHANGELOG_CREATED = "2026-12-10";
const CHANGELOG_PATHS = [
  "/changelogs",
  "/changelogs/openai",
  "/changelogs/stripe",
  "/changelogs/twilio",
  "/changelogs/shopify",
];

function coreEntries(): SitemapEntry[] {
  return CORE_PAGES.map(({ path, priority, changeFrequency }) => ({
    // Next normalises the home canonical to `https://breaklytix.site` (no
    // trailing slash), so the sitemap entry matches it exactly.
    url: absolute(path),
    lastModified: CONTENT_UPDATED[path],
    changeFrequency,
    priority,
  }));
}

function docEntries(): SitemapEntry[] {
  return DOCS.map((doc) => ({
    url: `${SITE_URL}/docs/${doc.slug}`,
    lastModified: DOC_SEO[doc.slug]?.updated,
    changeFrequency: doc.slug === FLAGSHIP_DOC ? "weekly" : "monthly",
    priority: doc.slug === FLAGSHIP_DOC ? 0.8 : 0.6,
  }));
}

function legalEntries(): SitemapEntry[] {
  return LEGAL_PAGES.map(({ path, priority }) => ({
    url: absolute(path),
    lastModified: CONTENT_UPDATED[path],
    changeFrequency: "monthly",
    priority,
  }));
}

// Editorial pages use their REAL published/updated dates (never build time).
// Category pages take the newest article date they contain.
function blogEntries(): SitemapEntry[] {
  const articles = BLOG_ARTICLES.map((a) => ({
    url: `${SITE_URL}/blog/${a.slug}`,
    lastModified: a.updatedAt,
    changeFrequency: "monthly" as const,
    priority: 0.6,
  }));
  const cats = categories().map((c) => ({
    url: `${SITE_URL}/blog/category/${c.slug}`,
    lastModified: BLOG_ARTICLES.filter((a) => a.category === c.slug).reduce(
      (latest, a) => (a.updatedAt > latest ? a.updatedAt : latest),
      BLOG_ARTICLES[0]?.updatedAt
    ),
    changeFrequency: "monthly" as const,
    priority: 0.4,
  }));
  return [{ url: `${SITE_URL}/blog`, lastModified: BLOG_ARTICLES[0]?.updatedAt, changeFrequency: "weekly", priority: 0.7 }, ...cats, ...articles];
}

export function allEntries(): MetadataRoute.Sitemap {
  const changelog = CHANGELOG_PATHS.map((path) => ({
    url: absolute(path),
    lastModified: CHANGELOG_CREATED,
    changeFrequency: "weekly" as const,
    priority: path === "/changelogs" ? 0.7 : 0.6,
  }));
  const glossary = [{
    url: `${SITE_URL}/docs/glossary`,
    lastModified: "2026-12-18",
    changeFrequency: "monthly" as const,
    priority: 0.6,
  }];
  return [...coreEntries(), ...docEntries(), ...legalEntries(), ...blogEntries(), ...changelog, ...glossary];
}
