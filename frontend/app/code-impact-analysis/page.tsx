import type { Metadata } from "next";
import { SITE_URL, pageOpenGraph } from "@/lib/site";
import SeoLandingPage from "@/components/SeoLandingPage";

const SEO_TITLE = "API Change Impact Analysis & Code Mapping";
const SEO_DESCRIPTION = "API change impact analysis that maps provider changes to affected files, functions and lines in your GitHub repositories, with code references.";

export const metadata: Metadata = {
  title: SEO_TITLE,
  description: SEO_DESCRIPTION,
  alternates: { canonical: `${SITE_URL}/code-impact-analysis` },
  robots: { index: true, follow: true },
  openGraph: pageOpenGraph("/code-impact-analysis"),
};

const sections = [
  {
    heading: "What code impact analysis means",
    paragraphs: [
      "Code impact analysis answers a specific question: when a provider publishes a change, which parts of your codebase are actually affected? Instead of a generic 'Stripe changed something', you get the repository, file and line that calls the affected endpoint.",
      "That precision is what makes the alert actionable. A team can open the referenced file, understand the usage and ship a fix without searching the whole codebase.",
    ],
  },
  {
    heading: "How Breaklytix performs code impact analysis",
    paragraphs: [
      "Breaklytix scans connected GitHub repositories and builds a map of third-party API usage: SDK imports, HTTP endpoints, object and method calls, and environment variable names. It stores the file and line for each detection.",
      "When a classified provider change is fetched, Breaklytix matches it against that map. Matches become alerts that carry the repository, file and line of the affected usage, along with a confidence rating.",
    ],
    bullets: [
      "Detection of providers, SDKs, endpoints and symbols in your code",
      "Confidence-rated matching against published provider changes",
      "File and line references in every alert",
      "Proposed fixes as reviewable pull requests",
    ],
  },
  {
    heading: "Reduce noise, focus on real impact",
    paragraphs: [
      "A provider change that does not touch anything your code calls is not reported as a risk. Breaklytix only surfaces changes with a concrete overlap beyond the provider name, so alerts stay relevant.",
    ],
  },
  {
    heading: "Where the usage map comes from",
    paragraphs: [
      "The impact map is built by static analysis of connected repositories: SDK imports, package dependencies, HTTP endpoint strings, object and method calls, and environment variable names. Each detection keeps its file path and line number.",
      "That is what lets a published provider change become a specific file to open rather than a generic warning. See how the repository scanner builds this map and where its honest blind spots are.",
    ],
    bullets: [
      "SDK imports, packages, endpoints and symbols",
      "Environment variable names tied to providers",
      "File path and line stored per detection",
    ],
    relatedHref: "/docs/repository-scanner",
    relatedLabel: "how the repository scanner works",
  },
];

const faqs = [
  {
    q: "Does Breaklytix support private repositories?",
    a: "Yes. Repository scanning uses the GitHub access you authorize, including private repositories. Breaklytix reads repository contents to detect API usage.",
  },
  {
    q: "How precise are the file and line references?",
    a: "Breaklytix records the file path and line number for each detected usage, so alerts point at the exact location in your code.",
  },
  {
    q: "Can Breaklytix propose fixes?",
    a: "Mechanical fixes can be proposed as reviewable pull requests. A human still reviews and merges every change.",
  },
  {
    q: "Is there a free way to try it?",
    a: "Yes. The instant repo scan on the homepage analyses a public GitHub repository and reports the APIs it uses plus a code health score, with no account required.",
  },
  {
    q: "How do I identify the code affected by an API change?",
    a: "Build an inventory of API usage first: SDK imports, package dependencies, endpoint strings, object and method calls, and environment variables, each with a file path and line number. Then match the exact surface named in the provider's notice against that inventory and review the resulting call sites.",
  },
  {
    q: "What is API dependency impact analysis?",
    a: "It is the practice of connecting a provider-side change to the code that depends on it. Instead of reporting that a provider changed something, an impact analysis names the repository, file and function that call the affected API, so a team can decide what to update and verify.",
  },
  {
    q: "How do you find affected files from an API change?",
    a: "Use a repository scanner that records the location of every detected third-party API usage. A provider change can then be matched to those locations, producing a concrete list of files and lines rather than a brand-level guess. Static analysis still cannot confirm runtime-only behaviour.",
  },
];

export default function Page() {
  return (
    <SeoLandingPage
      path="/code-impact-analysis"
      title={SEO_TITLE}
      description={SEO_DESCRIPTION}
      h1="Code Impact Analysis"
      intro="Breaklytix performs code impact analysis for every provider change: it maps each published change to the repositories, files and lines that use the affected endpoint. Know exactly what to fix and where."
      sections={sections}
      faqs={faqs}
      cta="Scan your repository for free"
    />
  );
}
