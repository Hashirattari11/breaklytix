import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/site";

/**
 * robots.txt
 *
 * Policy: allow everything public AND private. Private routes (dashboard,
 * admin, auth, consent gate) inherit `noindex` from the root layout, so
 * blocking them in robots.txt would only prevent Google from seeing the
 * noindex and turn them into "Blocked by robots.txt" in Search Console.
 * Letting Googlebot crawl them exercises the noindex signal instead.
 *
 * `/authorize/<token>` is deliberately absent for the same reason.
 */
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: "*",
        // Everything is crawlable. Private routes are listed explicitly only
        // so a strict crawler cannot misread them as blocked: they must be
        // fetched for Googlebot to see their `noindex` meta tag / X-Robots-Tag.
        // A robots.txt disallow would hide that signal (the stale
        // "Blocked by robots.txt" report in Search Console).
        allow: ["/", "/dashboard", "/admin", "/auth", "/login", "/legal-acceptance"],
      },
    ],
    sitemap: `${SITE_URL}/sitemap.xml`,
  };
}
