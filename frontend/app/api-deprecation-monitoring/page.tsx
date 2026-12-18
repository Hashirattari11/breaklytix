import type { Metadata } from "next";
import { SITE_URL, pageOpenGraph } from "@/lib/site";
import SeoLandingPage from "@/components/SeoLandingPage";

const SEO_TITLE = "API Deprecation Monitoring & Tracking";
const SEO_DESCRIPTION = "API deprecation monitoring and tracking across 44 providers. Detect deprecated API endpoints and SDK calls in your code before removal.";

export const metadata: Metadata = {
  title: SEO_TITLE,
  description: SEO_DESCRIPTION,
  alternates: { canonical: `${SITE_URL}/api-deprecation-monitoring` },
  robots: { index: true, follow: true },
  openGraph: pageOpenGraph("/api-deprecation-monitoring"),
};

const sections = [
  {
    heading: "What API deprecation monitoring covers",
    paragraphs: [
      "API deprecation monitoring tracks the notices providers publish when an endpoint, field, parameter or SDK method is being phased out. It tells you which deprecated calls still exist in your codebase and gives you time to migrate before the provider removes them.",
      "Deprecations are easy to miss because they are usually announced in a changelog rather than in an error response. By the time the removed endpoint returns a 404, the migration is urgent.",
    ],
  },
  {
    heading: "How Breaklytix handles deprecations",
    paragraphs: [
      "Breaklytix scans your repository for provider usage and fetches official changelogs daily. Each classified deprecation is matched against the endpoints, SDKs and symbols your code calls.",
      "When a match is found, Breaklytix raises an alert with the repository, file and line, labelled as a deprecation with a confidence rating. Mechanical migrations can be proposed as reviewable pull requests.",
    ],
    bullets: [
      "Daily fetch of official provider changelogs",
      "Deprecation entries classified separately from breaking changes",
      "Matched against your detected endpoints and SDK calls",
      "File and line references in every alert",
    ],
  },
  {
    heading: "Plan migrations before the deadline",
    paragraphs: [
      "A deprecation notice gives you a window to migrate on your own schedule. Breaklytix keeps that window visible by surfacing the affected code the day the notice is published, not the day the endpoint stops responding.",
    ],
  },
  {
    heading: "Deprecation versus removal: why timing matters",
    paragraphs: [
      "A deprecation notice is a warning, not an outage. It gives your team a migration window, but only if someone sees it. Breaklytix labels deprecation entries separately from breaking changes and matches them against the SDKs, endpoints and symbols detected in your repositories.",
      "The result is a concrete list of places to migrate while the API still works. For how these findings appear in a repository scan, see code break detection and deprecations.",
    ],
    bullets: [
      "Deprecations classified separately from breaking changes",
      "Matched to detected SDKs, endpoints and symbols",
      "Migration window visible before removal",
    ],
    relatedHref: "/docs/code-breaks",
    relatedLabel: "code break detection and deprecations",
  },
];

const faqs = [
  {
    q: "Does Breaklytix track deprecations for SDK methods too?",
    a: "Yes. Deprecation notices that reference SDK classes, methods or parameters are matched against the symbols detected in your code.",
  },
  {
    q: "Will I be alerted for every deprecation a provider publishes?",
    a: "No. Only deprecations that overlap the endpoints, SDKs or symbols detected in your connected repositories raise an alert.",
  },
  {
    q: "Can I see deprecated usage without connecting a repo?",
    a: "The instant repo scan on the homepage reports the APIs a public repository uses and a code health score. Connecting a repository enables daily monitoring and alerts.",
  },
  {
    q: "How are deprecation alerts delivered?",
    a: "Alerts are shown in the dashboard and can be delivered by email when a matched change is detected.",
  },
  {
    q: "How do you track API deprecations across providers?",
    a: "Follow each provider's official deprecation notices and record the affected endpoint, field, parameter or SDK method and any published retirement date. Breaklytix monitors 44 providers daily, labels deprecations separately from breaking changes, and matches them to the calls detected in your repositories.",
  },
  {
    q: "How do you detect deprecated API endpoints in code?",
    a: "Scan your repositories for SDK imports, endpoint strings, method calls and environment variable names tied to the deprecated surface. Each detection keeps its file path and line number, so you can migrate the exact call sites instead of searching the whole codebase.",
  },
  {
    q: "What is API sunset monitoring?",
    a: "Sunset monitoring means watching for the date a provider will remove an API version or endpoint. Only show a date when the provider actually published one; 'no date announced' is an honest answer. Breaklytix surfaces deprecation notices early so migration can be planned before removal.",
  },
];

export default function Page() {
  return (
    <SeoLandingPage
      path="/api-deprecation-monitoring"
      title={SEO_TITLE}
      description={SEO_DESCRIPTION}
      h1="API Deprecation Monitoring"
      intro="Breaklytix monitors provider changelogs for deprecation notices and alerts you when a deprecated endpoint, field or SDK method is still called by your code. Migrate on your schedule, not the provider's."
      sections={sections}
      faqs={faqs}
      cta="Scan your repository for free"
    />
  );
}
