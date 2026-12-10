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
