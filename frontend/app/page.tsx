import type { Metadata } from "next";
import LandingClient from "../components/LandingClient";
import { ORG_SAME_AS, SITE_URL, SITE_DESCRIPTION, pageOpenGraph } from "../lib/site";
import { jsonLdHtml } from "../lib/jsonld";
import { LANDING_FAQ } from "../lib/landing-faq";

const PAGE_TITLE = "API Breaking Change Detection & Monitoring | Breaklytix";
const PAGE_DESCRIPTION =
  "API breaking change detection that monitors 44 provider changelogs, tracks API changes and maps affected files in your GitHub repositories.";

export const metadata: Metadata = {
  title: { absolute: PAGE_TITLE },
  description: PAGE_DESCRIPTION,
  alternates: { canonical: SITE_URL + "/" },
  robots: { index: true, follow: true },
  // pageOpenGraph("/") supplies url + type + siteName, matching every other
  // public page. This block previously hand-rolled `openGraph`, which is why
  // og:site_name was the ONLY public page missing it — social scrapers saw no
  // site name attached to the homepage share card.
  openGraph: {
    ...pageOpenGraph("/"),
    title: PAGE_TITLE,
    description: PAGE_DESCRIPTION,
  },
};

const jsonLd = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "SoftwareApplication",
      name: "Breaklytix",
      applicationCategory: "DeveloperApplication",
      operatingSystem: "Web",
      url: SITE_URL + "/",
      description: SITE_DESCRIPTION,
      offers: {
        // Aggregate of the three plans on /pricing: Starter $500, Growth
        // $2,000, Enterprise $10,000. A bare Offer with only a url told search
        // engines nothing about price, which is the one thing a pricing entity
        // is supposed to carry.
        "@type": "AggregateOffer",
        url: SITE_URL + "/pricing",
        lowPrice: "500",
        highPrice: "10000",
        priceCurrency: "USD",
        offerCount: 3,
      },
    },
    {
      "@type": "Organization",
      "@id": SITE_URL + "/#organization",
      name: "Breaklytix",
      url: SITE_URL + "/",
      sameAs: ORG_SAME_AS,
      logo: SITE_URL + "/logo.png",
    },
    {
      "@type": "WebSite",
      name: "Breaklytix",
      url: SITE_URL + "/",
      publisher: { "@id": SITE_URL + "/#organization" },
    },
    {
      "@type": "FAQPage",
      mainEntity: LANDING_FAQ.map((item) => ({
        "@type": "Question",
        name: item.q,
        acceptedAnswer: { "@type": "Answer", text: item.a },
      })),
    },
  ],
};

export default function Page() {
  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: jsonLdHtml(jsonLd) }}
      />
      <LandingClient />
    </>
  );
}
