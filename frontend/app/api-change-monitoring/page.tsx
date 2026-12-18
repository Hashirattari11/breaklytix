import type { Metadata } from "next";
import { SITE_NAME, SITE_URL, pageOpenGraph } from "@/lib/site";
import SeoLandingPage from "@/components/SeoLandingPage";

const SEO_TITLE = "API Change Monitoring Tool for Developers";
const SEO_DESCRIPTION = "API change monitoring tool that tracks 44 provider changelogs, detects breaking changes and maps every change to the affected files in your code.";

export const metadata: Metadata = {
  title: SEO_TITLE,
  description: SEO_DESCRIPTION,
  alternates: { canonical: `${SITE_URL}/api-change-monitoring` },
  robots: { index: true, follow: true },
  openGraph: pageOpenGraph("/api-change-monitoring"),
};

const sections = [
  {
    heading: "What is API change monitoring?",
    paragraphs: [
      "API change monitoring is the practice of tracking the release notes, changelogs and deprecation notices published by the third-party APIs your application depends on, and checking whether any of those changes affect the code you actually ship.",
      "Most teams only learn about an API change when a request starts failing in production. API change monitoring moves that signal earlier: it reads the provider side for you and tells you, in your own repository, which calls are at risk.",
    ],
  },
  {
    heading: "How Breaklytix monitors API changes",
    paragraphs: [
      "Breaklytix connects to your GitHub repositories and scans them for third-party API usage — SDK imports, endpoint strings, environment variable names and package dependencies. It then fetches each provider's official changelog daily and classifies every entry.",
      "When a change matches a detected usage, Breaklytix creates an alert pointing at the exact file and line. Mechanical fixes can be proposed as reviewable pull requests.",
    ],
    bullets: [
      "Daily fetch of 44 provider changelogs from official sources only",
      "Detection of SDKs, endpoints, objects and environment variables in your code",
      "Confidence-rated matches, never a blanket 'this may break' guess",
      "File and line references in every alert",
    ],
  },
  {
    heading: "Why it matters",
    paragraphs: [
      "Third-party APIs change on their own schedule. A renamed field, a removed endpoint or a new authentication requirement can break an integration silently. API change monitoring gives your team time to react before users see the failure.",
    ],
  },
  {
    heading: "What a useful API change alert contains",
    paragraphs: [
      "An actionable alert names the provider and the exact published change, links the official changelog entry, and lists the repositories, files and lines where your code calls the affected endpoint. It also carries a confidence rating so you can tell a concrete match from a loose provider-name overlap.",
      "That is the difference between a changelog digest and code-level monitoring. To see how alerts are created and delivered, read how the alert lifecycle works.",
    ],
    bullets: [
      "Provider, change type and official source link",
      "Detected API usage mapped to file and line",
      "Confidence rating for triage",
    ],
    relatedHref: "/docs/alerts",
    relatedLabel: "how alerts are created and delivered",
  },
];

const faqs = [
  {
    q: "What kinds of API changes does Breaklytix track?",
    a: "Breaking changes, deprecations, API version changes, endpoint changes, request and response schema changes, authentication changes, SDK changes, rate-limit changes and behaviour changes published in official provider changelogs.",
  },
  {
    q: "Does Breaklytix read my source code?",
    a: "Yes — with the GitHub access you authorize. It reads repository contents to detect which APIs your code calls. It never pushes or merges changes on its own; proposed fixes are pull requests you review and merge.",
  },
  {
    q: "How often are changelogs checked?",
    a: "Provider changelogs are fetched daily. Alerts are created when a classified change matches detected usage in a connected repository.",
  },
  {
    q: "Is there a free way to try it?",
    a: "Yes. The instant repo scan on the homepage analyses a public GitHub repository and reports the APIs it uses plus a code health score, with no account required.",
  },
  {
    q: "How do developers monitor third-party API changes?",
    a: "Start with an inventory of the third-party APIs your code calls, then watch the official changelogs of those providers. Breaklytix automates that workflow: it scans connected GitHub repositories for SDK imports, endpoints and environment variables, fetches provider changelogs daily, and matches each classified change to the file and line that uses it.",
  },
  {
    q: "What does automated API change detection look for?",
    a: "It looks for published provider changes — breaking changes, deprecations, version changes, field and parameter changes, and authentication changes — then checks whether your code calls the affected surface. A change is reported as a risk only when there is a concrete code overlap, not merely because the provider name appears.",
  },
  {
    q: "How can I track API changes without reading every changelog?",
    a: "Use a dedicated API change tracking tool that watches official sources for you and sends alerts only for changes that match your detected usage. You still review each alert and decide whether to change code; automated detection is a signal, not proof that your integration is safe.",
  },
];

export default function Page() {
  return (
    <SeoLandingPage
      path="/api-change-monitoring"
      title={SEO_TITLE}
      description={SEO_DESCRIPTION}
      h1="API Change Monitoring"
      intro="Breaklytix watches the changelogs of the third-party APIs your code depends on and tells you, file by file, when a published change may affect your integration. Stop learning about breaking API changes from production errors."
      sections={sections}
      faqs={faqs}
      cta="Scan your repository for free"
    />
  );
}
