import { SITE_NAME, SITE_URL } from "@/lib/site";

/**
 * Editorial content registry for /blog.
 *
 * Rules enforced by this module:
 * - Every entry is written and factually reviewed before it enters this list.
 * - No fabricated author credentials, customer examples, statistics or dates.
 * - `publishedAt` / `updatedAt` are real editorial dates, never `new Date()`.
 * - Product claims are limited to capabilities documented elsewhere on the site
 *   (see /docs): 44-provider changelog monitoring, repo scanning, file/line
 *   mapping, alerts, reviewable fixes.
 */
export type BlogBlock =
  | { type: "p"; text: string }
  | { type: "h2"; text: string }
  | { type: "h3"; text: string }
  | { type: "list"; items: string[] }
  | { type: "code"; text: string }
  | { type: "callout"; text: string };

export type BlogArticle = {
  slug: string;
  title: string;
  description: string;
  category: string;
  categoryLabel: string;
  tags: string[];
  publishedAt: string;
  updatedAt: string;
  author: string;
  readingMinutes: number;
  featuredImage: string;
  featuredImageAlt: string;
  productHref: string;
  productCta: string;
  relatedSlugs: string[];
  blocks: BlogBlock[];
};

export const BLOG_FEATURED_IMAGE = `${SITE_URL}/opengraph-image.png`;
export const BLOG_AUTHOR = `${SITE_NAME} Engineering`;

export const BLOG_ARTICLES: BlogArticle[] = [
  {
    slug: "reading-api-changelogs",
    title: "How to read an API changelog without missing impact",
    description:
      "A practical method for turning a provider changelog entry into a decision: identify the surface that changed, check your own usage, then triage with evidence.",
    category: "monitoring",
    categoryLabel: "API monitoring",
    tags: ["changelog", "api-change-monitoring", "triage"],
    publishedAt: "2026-12-04",
    updatedAt: "2026-12-04",
    author: BLOG_AUTHOR,
    readingMinutes: 6,
    featuredImage: BLOG_FEATURED_IMAGE,
    featuredImageAlt: "Breaklytix — API change monitoring",
    productHref: "/api-change-monitoring",
    productCta: "See how API change monitoring works",
    relatedSlugs: ["deprecation-vs-breaking-change", "find-code-affected-by-api-change"],
    blocks: [
      { type: "p", text: "A changelog entry is a claim about someone else's system. Whether it matters to you depends on a fact the changelog usually does not contain: which parts of your code call the surface that changed. Reading a changelog well is therefore a two-part job — understand the entry precisely, then check it against your own usage." },
      { type: "h2", text: "1. Separate the announcement from the interpretation" },
      { type: "p", text: "Most entries contain two different things: a dated, verifiable fact (a field was removed, a version was deprecated, an auth header changed) and the provider's framing of it ('minor update', 'improved behaviour'). Trust the fact, not the label. Write down the provider, the date, the affected surface and the exact wording before you decide what it means." },
      { type: "h2", text: "2. Identify the surface, not just the provider" },
      { type: "p", text: "'Stripe changed something' is not an actionable statement. Look for the specific endpoint, SDK method, request parameter, response field, model identifier or environment variable named in the entry. A provider-level match produces noise; a surface-level match produces a file to open." },
      { type: "h3", text: "Questions worth writing down" },
      { type: "list", items: [
        "Which exact endpoint, method, field or identifier changed?",
        "Is the change effective now, or on a published future date?",
        "Does the provider link an official migration note?",
        "Which of our repositories call that surface?",
      ] },
      { type: "h2", text: "3. Check your code before you trust a guess" },
      { type: "p", text: "Search your repositories for the import, endpoint string, symbol or environment variable named in the entry. A repository scan that records the file and line for each detected usage gives you a concrete list instead of a memory-based guess. If nothing matches, say so explicitly — 'no detected usage' is a valid, useful conclusion." },
      { type: "callout", text: "Be honest about uncertainty. If the entry describes behaviour that a static scan cannot see, record it as 'needs manual review' rather than claiming it is safe." },
      { type: "h2", text: "4. Triage with evidence" },
      { type: "p", text: "Rank a change by three things: does your code actually call the changed surface, is the change already effective or scheduled, and does the provider give a migration path. High-confidence, already-effective, in-use changes go first. Everything else can wait or be dismissed with a recorded reason." },
      { type: "h2", text: "5. Keep a record you can revisit" },
      { type: "p", text: "A link to the official entry, the date you read it, the matched locations and your decision are enough. Six weeks later, the reason you ignored an entry matters as much as the ones you acted on." },
      { type: "p", text: "Breaklytix automates the matching half of this workflow: it watches official provider changelogs and points at the files and lines in connected repositories where the changed API is used. The decision to change code still belongs to a human." },
    ],
  },
  {
    slug: "deprecation-vs-breaking-change",
    title: "API deprecation vs breaking change: when to act",
    description:
      "Deprecations are warnings; breaking changes are the event. A clear comparison that helps teams decide when to migrate and when to act.",
    category: "deprecations",
    categoryLabel: "API deprecation",
    tags: ["deprecation", "breaking-change", "migration"],
    publishedAt: "2026-12-04",
    updatedAt: "2026-12-04",
    author: BLOG_AUTHOR,
    readingMinutes: 7,
    featuredImage: BLOG_FEATURED_IMAGE,
    featuredImageAlt: "Breaklytix — API change monitoring",
    productHref: "/api-deprecation-monitoring",
    productCta: "See how deprecation monitoring works",
    relatedSlugs: ["reading-api-changelogs", "find-code-affected-by-api-change"],
    blocks: [
      { type: "p", text: "Teams lose time when they treat every provider notice as an emergency — or when they ignore a warning until it becomes an outage. The distinction between a deprecation and a breaking change is the simplest way to decide which response is appropriate." },
      { type: "h2", text: "What a deprecation actually is" },
      { type: "p", text: "A deprecation says: this surface still works today, but the provider intends to remove or change it. It usually names an endpoint, field, parameter, SDK method or version, and often (not always) gives a retirement date. It is a migration window, not an incident." },
      { type: "h2", text: "What a breaking change actually is" },
      { type: "p", text: "A breaking change is the removal or alteration itself: a renamed or removed endpoint, a changed request or response field, a newly required parameter, an authentication change or a version that stops being served. Existing calls may fail immediately." },
      { type: "h2", text: "A practical comparison" },
      { type: "list", items: [
        "Timing: deprecation is advance notice; breaking change is effective now.",
        "Urgency: deprecation is scheduled work; breaking change is triage work.",
        "Evidence: both should name the affected surface — if they do not, treat that as a signal to investigate rather than to act.",
        "Action: deprecation → plan migration; breaking change → confirm impact and fix or roll back.",
      ] },
      { type: "h2", text: "Build a migration window you can actually use" },
      { type: "p", text: "A date on a vendor page is useful only if it reaches the people who own the calling code. Record the surface, the deadline if one is published, and the locations in your repositories that call it. When no deadline is announced, say that plainly — an unconfirmed date is not a guess you should invent." },
      { type: "h3", text: "When you should act immediately" },
      { type: "p", text: "Act now if the deprecated surface is already removed in a version you have upgraded to, if the provider shortened the timeline, or if the change affects authentication or payment paths where silent failure is expensive." },
      { type: "callout", text: "Do not promise a fixed response time you cannot meet. An honest 'we review matched notices daily' is more credible than an invented SLA." },
      { type: "h2", text: "How monitoring helps without replacing judgement" },
      { type: "p", text: "Breaklytix labels deprecations separately from breaking changes and matches both against the API usage detected in connected repositories. That tells you where to look; choosing the migration sequence and verifying the fix remains engineering work." },
    ],
  },
  {
    slug: "find-code-affected-by-api-change",
    title: "How to find the code affected by an API change",
    description:
      "A step-by-step approach to locating the files and call sites a provider change touches, from dependency inventory to a verified fix.",
    category: "code-impact",
    categoryLabel: "Code impact",
    tags: ["code-impact", "dependencies", "repository-scanning"],
    publishedAt: "2026-12-04",
    updatedAt: "2026-12-04",
    author: BLOG_AUTHOR,
    readingMinutes: 8,
    featuredImage: BLOG_FEATURED_IMAGE,
    featuredImageAlt: "Breaklytix — API change monitoring",
    productHref: "/code-impact-analysis",
    productCta: "See how code impact analysis works",
    relatedSlugs: ["reading-api-changelogs", "deprecation-vs-breaking-change"],
    blocks: [
      { type: "p", text: "When a provider changes an API, the hard part is rarely understanding the notice. It is answering 'where do we call this?' across repositories whose dependency files do not list REST endpoints, model identifiers or environment variables." },
      { type: "h2", text: "1. Inventory what your code actually calls" },
      { type: "p", text: "Start with imports and package manifests, then add HTTP endpoint strings, SDK object and method calls, model identifiers and environment variable names. That combined inventory is closer to reality than a lockfile alone." },
      { type: "code", text: "# examples of what to look for\ngrep -R \"stripe.checkout.sessions\" src/\ngrep -R \"api.openai.com\" src/\ngrep -R \"STRIPE_API_KEY\" . --exclude-dir=node_modules" },
      { type: "h2", text: "2. Read the notice for a surface, not a brand" },
      { type: "p", text: "Extract the exact endpoint, field, parameter, method or identifier named in the changelog. A brand-level match will light up every repository that imports the SDK, most of which are unaffected." },
      { type: "h2", text: "3. Match the surface to your inventory" },
      { type: "p", text: "For each detected usage, record the repository, file path and line number. Group matches by owning team where you can. Keep a separate list of 'no detected usage' so you can explain why a change was dismissed." },
      { type: "h2", text: "4. Assess honestly" },
      { type: "list", items: [
        "Confirmed match: the exact changed surface appears in your code.",
        "Possible match: only a related symbol or constant appears — needs a human look.",
        "No detected match: report it as such, not as 'safe'.",
      ] },
      { type: "h2", text: "5. Fix and verify" },
      { type: "p", text: "Change the matched call sites, run your existing tests and check the provider's migration guidance. Mechanical edits can be proposed as reviewable pull requests, but a human should review and merge them — generated code is not proof of correctness." },
      { type: "callout", text: "Static analysis cannot see runtime-only behaviour. If the change is behavioural rather than structural, say that the scan cannot confirm impact and review manually." },
      { type: "h2", text: "6. Keep the map current" },
      { type: "p", text: "An inventory goes stale as code changes. A repeatable repository scan, run on a schedule or at key branches, is what keeps 'which files are affected' answerable next time." },
      { type: "p", text: "Breaklytix performs the matching step across connected repositories and records file and line for each detected usage; it does not remove the need to verify the fix in your own test suite." },
    ],
  },
];

export function getArticle(slug: string): BlogArticle | undefined {
  return BLOG_ARTICLES.find((a) => a.slug === slug);
}

/** Question-style answers for each article, rendered visibly and mirrored in
 *  FAQPage JSON-LD. Sources are the article's own documented explanations. */
export const BLOG_FAQS: Record<string, { q: string; a: string }[]> = {
  "reading-api-changelogs": [
    {
      q: "How do developers monitor third-party API changes?",
      a: "Identify which third-party APIs your code calls, watch those providers' official changelogs, and check each entry against your own usage. The useful question is whether a change touches a surface you actually call — not whether a provider published something.",
    },
    {
      q: "How can you detect API changes automatically?",
      a: "Use a tool that fetches official provider changelogs on a schedule, classifies each entry and matches it against a repository scan of SDK imports, endpoints and symbols. Keep a human review step: automated matching is evidence to triage, not proof of an outage.",
    },
    {
      q: "What is an API change tracking tool?",
      a: "A tool that records provider changes with their source and date, then points at the code locations that use the affected API. Breaklytix does this by combining daily changelog monitoring with file-and-line detection from repository scans.",
    },
  ],
  "deprecation-vs-breaking-change": [
    {
      q: "How do you track API deprecations?",
      a: "Record the provider's notice, the affected endpoint, field, parameter or SDK method, and any published retirement date. Only show a date the provider actually published. Map those surfaces to your code so migration can be scheduled while the API still works.",
    },
    {
      q: "How can you prevent API integration failures?",
      a: "Treat deprecations as scheduled work and breaking changes as urgent triage. Watch official notices, keep an inventory of your API usage, and verify the affected call sites before a provider removes or alters the surface.",
    },
    {
      q: "What is API version deprecation monitoring?",
      a: "It means watching announcements that a version or endpoint will be retired, then locating your use of that version. Breaklytix labels deprecations separately from breaking changes and matches them to the SDK calls detected in connected repositories.",
    },
  ],
  "find-code-affected-by-api-change": [
    {
      q: "How do I identify affected code when API changes?",
      a: "List the SDK imports, package dependencies, endpoint strings, method calls and environment variables in your repositories with file paths and line numbers. Match the exact surface named in the provider notice against that list, then review the matched call sites.",
    },
    {
      q: "What is API dependency mapping?",
      a: "A map of which third-party APIs each repository uses and where: provider, package, endpoint, symbol, file and line. It turns a broad provider announcement into a short list of code locations to inspect.",
    },
    {
      q: "Can static analysis detect every affected file?",
      a: "No. Static analysis sees imports, literals and call sites, but it cannot observe runtime-only behaviour or every indirect dependency. Breaklytix reports confidence and evidence, and labels uncertain findings for manual review.",
    },
  ],
};

export function categories(): { slug: string; label: string }[] {
  const seen = new Map<string, string>();
  for (const a of BLOG_ARTICLES) if (!seen.has(a.category)) seen.set(a.category, a.categoryLabel);
  return [...seen].map(([slug, label]) => ({ slug, label }));
}

export function categoryArticles(slug: string): BlogArticle[] {
  return BLOG_ARTICLES.filter((a) => a.category === slug);
}

export function relatedArticles(article: BlogArticle): BlogArticle[] {
  return article.relatedSlugs
    .map((slug) => getArticle(slug))
    .filter((a): a is BlogArticle => Boolean(a));
}
