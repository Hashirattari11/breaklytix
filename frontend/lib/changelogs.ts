import { SITE_URL } from "@/lib/site";

/**
 * Shared config for the public API changelog hub.
 *
 * Only providers with verified, reliable public data are listed. Adding one
 * requires confirming its official changelog URL and that the backend stores
 * events from it.
 */
export const INITIAL_PROVIDERS = [
  { id: "openai", name: "OpenAI", category: "AI", source: "https://platform.openai.com/docs/changelog" },
  { id: "stripe", name: "Stripe", category: "Payments", source: "https://docs.stripe.com/changelog" },
  { id: "twilio", name: "Twilio", category: "Communication", source: "https://www.twilio.com/en-us/changelog" },
  { id: "shopify", name: "Shopify", category: "Commerce", source: "https://shopify.dev/changelog" },
] as const;

export type InitialProviderId = (typeof INITIAL_PROVIDERS)[number]["id"];

export function getInitialProvider(id: string) {
  return INITIAL_PROVIDERS.find((p) => p.id === id);
}

export const CHANGELOG_API_BASE =
  process.env.API_BASE_URL ||
  process.env.NEXT_PUBLIC_API_BASE_URL ||
  "http://localhost:8000";

export type ChangelogEntry = {
  id: string;
  change_type: string | null;
  classification: "breaking" | "deprecation" | "change";
  title: string;
  source_url: string | null;
  detected_at: string | null;
  old_value: string | null;
  new_value: string | null;
};

export type ProviderChangelog = {
  provider: {
    provider: string;
    name: string;
    category: string;
    changelog_url: string;
    source_kind: string;
    monitored: boolean;
  };
  entries: ChangelogEntry[];
  history_available: boolean;
  note: string | null;
  breaking_count: number;
  deprecation_count: number;
};

/** Server-side fetch with a hard timeout; never throws, returns null on failure. */
export async function fetchProviderChangelog(provider: string): Promise<ProviderChangelog | null> {
  try {
    const res = await fetch(`${CHANGELOG_API_BASE}/changelog/providers/${provider}`, {
      cache: "no-store",
      signal: AbortSignal.timeout(5000),
    });
    if (!res.ok) return null;
    return (await res.json()) as ProviderChangelog;
  } catch {
    return null;
  }
}

export const changelogHubUrl = `${SITE_URL}/changelogs`;

export const CLASSIFICATION_LABEL: Record<ChangelogEntry["classification"], string> = {
  breaking: "Breaking",
  deprecation: "Deprecation",
  change: "Change",
};

/** Visible Q&A used on each provider page (and mirrored in FAQPage JSON-LD).
 *  Every answer is grounded in documented product behaviour — no invented
 *  provider dates, customer examples or detection claims. */
export function providerFaq(name: string) {
  return [
    {
      q: `How does Breaklytix know which ${name} APIs my code uses?`,
      a: `You connect a GitHub repository and Breaklytix scans it for third-party API usage: SDK imports, package dependencies, endpoint strings, environment variable names and call sites. Each detection keeps its file path and line number, so a ${name} changelog entry can be matched to the code that actually calls it.`,
    },
    {
      q: `Are these verified ${name} changelog entries?`,
      a: `Every entry on this page is stored by the Breaklytix monitoring pipeline from the provider's official source and links back to that source. When no verified entry exists yet, we say so plainly instead of filling the page with guesses. Old and new values, and dates, appear only when the provider published them.`,
    },
    {
      q: `Can I check a repository for ${name} usage without signing up?`,
      a: `Yes. The instant repository scan on the homepage analyses a public GitHub repo and reports the third-party APIs it uses, including ${name}, plus a code health score. No account is required; connecting GitHub enables daily monitoring and alerts.`,
    },
    {
      q: `What kinds of ${name} changes are worth watching?`,
      a: `Breaking changes (removed or renamed endpoints, changed fields, new required parameters, authentication changes and version removals), deprecations with a published migration window, and notable SDK or behaviour changes. Breaklytix classifies stored entries and only reports a risk when a change overlaps usage detected in your repository — not just because the provider name appears.`,
    },
  ];
}
