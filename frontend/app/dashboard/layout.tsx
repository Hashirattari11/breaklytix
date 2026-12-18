import { ReactNode } from "react";
import DashboardShell from "./DashboardShell";
import { SITE_NAME, SITE_URL } from "@/lib/site";
import { jsonLdHtml } from "@/lib/jsonld";

/**
 * Server layout for the authenticated dashboard.
 *
 * This file exists only to hold `dynamic = "force-dynamic"`. The dashboard UI
 * itself is a Client Component (it reads useSearchParams and per-user auth
 * state), and Next.js ignores route-segment config exported from Client
 * Components. Keeping the export here means the flag still applies to every
 * /dashboard route while the public marketing pages are free to be static.
 */
export const dynamic = "force-dynamic";

// Schema for the dashboard SHELL only: page type, site entity and breadcrumb.
// It deliberately contains no user, repository, alert or account data.
const shellJsonLd = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebPage",
      "@id": `${SITE_URL}/dashboard#page`,
      url: `${SITE_URL}/dashboard`,
      name: "Breaklytix Dashboard",
      description: "Private Breaklytix application dashboard for API change monitoring.",
      isPartOf: { "@type": "WebSite", name: SITE_NAME, url: `${SITE_URL}/` },
      speakable: { "@type": "SpeakableSpecification", cssSelector: ["h1"] },
    },
    {
      "@type": "Organization",
      "@id": `${SITE_URL}/#organization`,
      name: SITE_NAME,
      url: `${SITE_URL}/`,
      logo: `${SITE_URL}/logo.png`,
    },
    {
      "@type": "BreadcrumbList",
      itemListElement: [
        { "@type": "ListItem", position: 1, name: "Home", item: `${SITE_URL}/` },
        { "@type": "ListItem", position: 2, name: "Dashboard", item: `${SITE_URL}/dashboard` },
      ],
    },
  ],
};

export default function DashboardLayout({ children }: { children: ReactNode }) {
  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: jsonLdHtml(shellJsonLd) }}
      />
      <DashboardShell>{children}</DashboardShell>
    </>
  );
}
