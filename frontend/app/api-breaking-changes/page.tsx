import type { Metadata } from "next";
import { SITE_URL, pageOpenGraph } from "@/lib/site";
import SeoLandingPage from "@/components/SeoLandingPage";

const SEO_TITLE = "API Breaking Change Detection & Alerts";
const SEO_DESCRIPTION = "API breaking change detection from official provider changelogs. Learn how to detect API breaking changes before production with file-level impact.";

export const metadata: Metadata = {
  title: SEO_TITLE,
  description: SEO_DESCRIPTION,
  alternates: { canonical: `${SITE_URL}/api-breaking-changes` },
  robots: { index: true, follow: true },
  openGraph: pageOpenGraph("/api-breaking-changes"),
};

const sections = [
  {
    heading: "What counts as an API breaking change",
    paragraphs: [
      "An API breaking change is any published modification to a provider's interface that can make an existing integration fail: a removed or renamed endpoint, a changed request or response field, a new required parameter, an authentication change, a version deprecation, or a rate-limit change.",
      "Providers publish these in changelogs and release notes. The problem is that the announcement is rarely read by the people whose code depends on it.",
    ],
  },
  {
    heading: "How Breaklytix surfaces breaking API changes",
    paragraphs: [
      "Breaklytix scans your repository to find every third-party API call — SDK imports, HTTP endpoints, environment variables and package dependencies. It then fetches provider changelogs daily and classifies each entry.",
      "When a classified change overlaps the endpoints, SDKs or symbols detected in your code, Breaklytix raises an alert with the repository, file and line. Alerts are confidence-rated so you can triage them honestly.",
    ],
    bullets: [
      "Official provider sources only — no scraped aggregators",
      "Matching against your detected usage, not just the provider name",
      "File and line references in every alert",
      "Mechanical fixes proposed as reviewable pull requests",
    ],
  },
  {
    heading: "React before the change reaches production",
    paragraphs: [
      "Because alerts arrive while the change is still a release note, your team can update the affected code, run tests and ship a fix before the provider removes or alters the behaviour.",
    ],
  },
  {
    heading: "Six categories of breaking change",
    paragraphs: [
      "Most breaking API changes fall into a small set of patterns: a removed or renamed endpoint, a changed request or response field, a new required parameter, an authentication change, a version deprecation that reaches removal, or a rate-limit change.",
      "Breaklytix classifies published changelog entries into these kinds of change and matches them against the API usage detected in your repositories. For the full taxonomy, see what counts as a breaking API change.",
    ],
    bullets: [
      "Removed or renamed endpoints",
      "Changed request / response fields and new required parameters",
      "Authentication, version and rate-limit changes",
    ],
    relatedHref: "/docs/breaking-api-changes",
    relatedLabel: "what counts as a breaking API change",
  },
];

const faqs = [
  {
    q: "How is a breaking API change different from a deprecation?",
    a: "A deprecation is a warning that something will be removed or changed later. A breaking change is the actual removal or alteration. Breaklytix tracks both and labels them separately.",
  },
  {
    q: "Does Breaklytix guess whether a change will break my code?",
    a: "No. It matches the provider's published change against the endpoints, SDKs and symbols detected in your repository. If there is no concrete overlap beyond the provider name, the change is not reported as a risk.",
  },
  {
    q: "Which providers are covered?",
    a: "Breaklytix monitors 44 providers including Stripe, OpenAI, Anthropic, Twilio, SendGrid, Supabase, Firebase, Slack, Resend, Shopify, PayPal, Plaid, Clerk, Auth0, Algolia, Sentry and others. See the full list on the providers page.",
  },
  {
    q: "Can I scan a public repo without signing up?",
    a: "Yes. The instant repo scan on the homepage analyses a public GitHub repository and reports the APIs it uses plus a code health score, with no account required.",
  },
  {
    q: "How can you detect API breaking changes before production?",
    a: "Monitor the provider's official changelog, extract the exact changed surface (endpoint, field, parameter, version or auth rule), and check that surface against your own code. Breaklytix does both: daily changelog monitoring plus a repository scan that points at the file and line where the API is used, with a confidence rating for triage.",
  },
  {
    q: "What should an API breaking change detector include?",
    a: "Official provider sources rather than scraped aggregators, classification of the change type, matching against your detected code usage, file and line references, a link to the original notice, and an honest confidence level. It should never claim to guarantee detection of every possible change.",
  },
  {
    q: "How do API breaking changes affect applications?",
    a: "A breaking change can make an existing request fail or return a different shape: a removed endpoint, renamed field, new required parameter or authentication change. When the application still calls the old surface, the failure appears at runtime — often in production — even though the code compiled and tests passed.",
  },
];

export default function Page() {
  return (
    <SeoLandingPage
      path="/api-breaking-changes"
      title={SEO_TITLE}
      description={SEO_DESCRIPTION}
      h1="API Breaking Changes"
      intro="Breaklytix detects API breaking changes the moment a provider publishes them and maps each one to the exact files and lines in your code that use the affected endpoint. Find out before production does."
      sections={sections}
      faqs={faqs}
      cta="Scan your repository for free"
    />
  );
}
