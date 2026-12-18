/** @type {import('next').NextConfig} */
// ALLOW_LOCAL_API=1 (build-time only) whitelists http://localhost:8000 in
// connect-src so the local mock API (scripts/mock-api.py) can serve fixtures
// for offline UI width audits. Production/Vercel builds never set it, so the
// CSP there stays exactly as before.
const localApiSrc = process.env.ALLOW_LOCAL_API === "1" ? " http://localhost:8000" : "";

// Keep connect-src aligned with the API origin the client actually calls. The
// old hardcoded Vercel host silently broke every API request as soon as
// NEXT_PUBLIC_API_BASE_URL pointed at the canonical backend.
const configuredApiBase =
  process.env.NEXT_PUBLIC_API_BASE_URL || "https://backend-virid-ten-43.vercel.app";
let apiOrigin = "https://backend-virid-ten-43.vercel.app";
try {
  apiOrigin = new URL(configuredApiBase).origin;
} catch {
  // Keep the production fallback for an invalid build-time value.
}
const apiSrc = ` ${apiOrigin}`;

// `next dev` ships Next's React Refresh runtime, which evaluates strings as
// code. The production bundle never includes that runtime, so 'unsafe-eval' is
// ONLY ever added to the local dev server's CSP. Without it the strict CSP
// aborts the client bundle mid-hydration (EvalError in react-refresh-utils),
// leaving every IntersectionObserver reveal stuck at opacity:0 — the landing
// page renders with whole sections invisible in dev. Vercel builds keep the
// strict CSP exactly as before, mirroring the ALLOW_LOCAL_API convention above.
const scriptSrc =
  process.env.NODE_ENV === "development"
    ? "script-src 'self' 'unsafe-inline' 'unsafe-eval'"
    : "script-src 'self' 'unsafe-inline' https://cdn.paddle.com";

// Marketing / documentation routes that render the same HTML for everyone.
// Login, auth, dashboard and admin are deliberately absent — they are private.
const PUBLIC_CACHE_PATHS = [
  "/",
  "/about",
  "/providers",
  "/pricing",
  "/docs",
  "/docs/:slug*",
  "/contact",
  "/privacy",
  "/terms",
  "/security",
  "/acceptable-use",
  "/cookies",
  "/api-change-monitoring",
  "/api-breaking-changes",
  "/api-deprecation-monitoring",
  "/code-impact-analysis",
  "/third-party-api-monitoring",
  "/blog",
  "/blog/:slug*",
  "/blog/category/:category",
  "/changelogs",
  "/changelogs/:provider",
];
const nextConfig = {
  reactStrictMode: true,
  // The docs set was consolidated from 35 pages to 18 substantial guides. The
  // thin stubs were merged into their section guide, so their URLs permanently
  // redirect to the page that now owns the content. Permanent (308) preserves
  // whatever ranking signal the old URLs accumulated.
  async redirects() {
    return [
      // "Get Started" / "New account" / "Signup" all map to the single GitHub
      // OAuth flow — Breaklytix has no email/password signup, so creating an
      // account IS connecting GitHub.
      { source: "/get-started", destination: "/auth/github", permanent: true },
      { source: "/newaccount", destination: "/auth/github", permanent: true },
      { source: "/signup", destination: "/auth/github", permanent: true },
      { source: "/docs/privacy-policy", destination: "/privacy", permanent: true },
      { source: "/docs/terms-of-service", destination: "/terms", permanent: true },
      { source: "/docs/github-connection", destination: "/docs/sign-in", permanent: true },
      { source: "/docs/changelog", destination: "/docs/providers", permanent: true },
      { source: "/docs/api-errors", destination: "/docs/runtime-intelligence", permanent: true },
      { source: "/docs/provider-incidents", destination: "/docs/runtime-intelligence", permanent: true },
      { source: "/docs/rate-limit-events", destination: "/docs/runtime-intelligence", permanent: true },
      { source: "/docs/deprecated-apis", destination: "/docs/code-breaks", permanent: true },
      { source: "/docs/auto-fix-prs", destination: "/docs/code-breaks", permanent: true },
      { source: "/docs/fire-drill", destination: "/docs/impact-overview", permanent: true },
      { source: "/docs/deploy-day", destination: "/docs/impact-overview", permanent: true },
      { source: "/docs/notifications", destination: "/docs/alerts", permanent: true },
      { source: "/docs/email-alerts", destination: "/docs/alerts", permanent: true },
      { source: "/docs/agency-invites", destination: "/docs/agency-mode", permanent: true },
      { source: "/docs/slack-integration", destination: "/docs/cli", permanent: true },
      { source: "/docs/theme", destination: "/docs/settings", permanent: true },
      { source: "/docs/api-keys", destination: "/docs/settings", permanent: true },
      { source: "/docs/security-model", destination: "/docs/settings", permanent: true },
      { source: "/docs/faq", destination: "/docs/troubleshooting", permanent: true },
    ];
  },
  // README badges are embedded on third-party sites, so they must live on the
  // canonical marketing domain rather than exposing the backend host. The
  // backend renders the SVG; Vercel proxies it (and caches at the edge).
  // `:file` captures the whole `owner/repo.svg` segment so the `.svg` suffix is
  // not parsed as a rewrite delimiter.
  async rewrites() {
    return [
      {
        source: "/badge/:owner/:file",
        destination: `${apiOrigin}/badge/:owner/:file`,
      },
    ];
  },
  async headers() {
    return [
      {
        source: "/:path*",
        headers: [
          {
            key: "Content-Security-Policy",
            value: [
              "default-src 'self'",
              scriptSrc + " https://www.googletagmanager.com",
              "style-src 'self' 'unsafe-inline'",
              // The only external images are the directory listing badges
              // (Launchstag and ShipNLaunch static SVGs). Everything else is
              // local, so the old `https:` wildcard stays removed — this
              // resolves ZAP's "CSP: Wildcard Directive" (Medium) while still
              // allowing the two explicitly allow-listed hosts.
              "img-src 'self' data: blob: https://launchstag.com https://www.shipnlaunch.com",
              "font-src 'self' data:",
              "connect-src 'self'" + apiSrc + " https://api.github.com https://github.com" + localApiSrc + " https://api.paddle.com https://www.googletagmanager.com https://www.google-analytics.com https://region1.google-analytics.com",
              "frame-src 'self'",
              "base-uri 'self'",
              "form-action 'self'",
              "frame-ancestors 'none'",
              "object-src 'none'",
              "upgrade-insecure-requests",
            ].join("; "),
          },
          {
            key: "Permissions-Policy",
            value: "camera=(), microphone=(), geolocation=(), payment=(), usb=(), fullscreen=(self)",
          },
          {
            key: "X-XSS-Protection",
            value: "1; mode=block",
          },
          // Belt-and-braces (Vercel already sends HSTS / X-Content-Type-Options).
          { key: "X-Content-Type-Options", value: "nosniff" },
          { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
        ],
      },
      // Defense-in-depth for private routes: the authoritative exclusion is the
      // root layout's `robots: noindex,nofollow` meta tag. This header repeats it
      // at the HTTP layer. robots.txt deliberately still allows crawling so
      // Googlebot can SEE the noindex signal (see app/robots.ts).
      // Patterns are exact private prefixes — no public marketing/docs path
      // matches them. /scan/{id} share pages use noindex,follow in their own
      // metadata, so the header mirrors that instead of forcing nofollow.
      {
        source: "/login",
        headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }],
      },
      {
        source: "/auth/:path*",
        headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }],
      },
      {
        source: "/dashboard/:path*",
        headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }],
      },
      {
        source: "/admin/:path*",
        headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }],
      },
      {
        source: "/legal-acceptance",
        headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }],
      },
      {
        source: "/checkout",
        headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }],
      },
      {
        source: "/authorize/:path*",
        headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }],
      },
      {
        source: "/scan/:id",
        headers: [{ key: "X-Robots-Tag", value: "noindex" }],
      },
      // Public, non-personalised pages. The root layout sets
      // `dynamic = "force-dynamic"` (required so dashboard routes never
      // prerender a tree that reads useSearchParams), which makes Next emit
      // `Cache-Control: private, no-store` for every route — including these.
      // A crawler then costs a full server render on every hit. These pages are
      // identical for every visitor, so they are safe to share at the edge.
      ...PUBLIC_CACHE_PATHS.map((source) => ({
        source,
        headers: [
          {
            key: "Cache-Control",
            value: "public, max-age=0, s-maxage=3600, stale-while-revalidate=86400",
          },
        ],
      })),
    ];
  },
};

module.exports = nextConfig;