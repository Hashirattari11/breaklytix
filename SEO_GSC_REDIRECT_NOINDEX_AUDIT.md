# Breaklytix — GSC Redirect & Noindex Audit

**Date:** 2026-12-21 · **Environment:** production (`https://breaklytix.site`)
**Method:** live HTTP chain following (manual redirects, max 6 hops), final-page metadata inspection, Googlebot-UA fetches, browser click-through of the login flow.
**No code or redirect was changed:** every audited redirect is intentional and every destination is healthy.

---

## 1. Redirect URLs

| URL | Current status | Final destination | Issue | Recommended fix | Verification |
|---|---|---|---|---|---|
| `/docs/theme` | 308 (1 hop) | `https://breaklytix.site/docs/settings` → 200 | None | Keep | Destination 200, title "Settings, Theme, API Keys and Security", self-canonical, `index, follow` |
| `http://breaklytix.site/` | 308 (1 hop) | `https://breaklytix.site/` → 200 | None | Keep | HTTPS apex, canonical `https://breaklytix.site` |
| `http://www.breaklytix.site/` | 308 → 308 (2 hops) | `http://www…` → `https://www…` → `https://breaklytix.site/` → 200 | Minor: two hops instead of one | Optional: in Vercel, make the `www` + http combination redirect straight to the apex (domain settings). Not a loop; Google follows it. | Final 200, apex canonical |
| `https://www.breaklytix.site/` | 308 (1 hop) | `https://breaklytix.site/` → 200 | None | Keep | Final 200, apex canonical |
| `/docs/deploy-day` | 308 (1 hop) | `https://breaklytix.site/docs/impact-overview` → 200 | None | Keep | Destination covers deploy-day checklist |
| `/docs/notifications` | 308 (1 hop) | `https://breaklytix.site/docs/alerts` → 200 | None | Keep | Destination is the alert/notification guide |
| `/docs/slack-integration` | 308 (1 hop) | `https://breaklytix.site/docs/cli` → 200 | None | Keep | Destination is "Developer CLI and Slack Integration" |
| `/docs/fire-drill` | 308 (1 hop) | `https://breaklytix.site/docs/impact-overview` → 200 | None | Keep | Destination covers fire drills |

**Summary:** 8/8 intentional; 0 loops; 0 broken destinations; 0 accidental redirects; all finals HTTPS on the apex host, 200, `index, follow`, self-canonical.

---

## 2. Noindex: `https://breaklytix.site/login`

| Check | Result |
|---|---|
| HTTP status | 200 |
| Meta robots | `noindex, nofollow` (intentional: private auth page) |
| `X-Robots-Tag` | `noindex, nofollow` (defense-in-depth alongside the meta tag) |
| In sitemap.xml | **No** |
| H1 | 1 ("Sign in to Breaklytix") |
| Password field | None (GitHub OAuth only) |
| Functionality | Browser click on "Continue with GitHub" → `/auth/github` → GitHub OAuth authorize page (`client_id=Iv23lim…`, `redirect_uri=https://breaklytix.site/auth/callback`) — flow works |
| Private-route protection | Dashboard/admin still `noindex` + auth-gated (401 without token) |

**Issue:** None. Noindex is correct and must stay. The page is excluded from the sitemap and search engines are not used as a substitute for authentication.

---

## 3. SEO verification

| Check | Result |
|---|---|
| Canonical tags | All audited final pages self-canonical on HTTPS apex; 47/47 sitemap URLs canonical |
| Sitemap URLs | 47, unique, HTTPS, all 200; **no** redirecting legacy docs URLs included |
| Internal links to canonical destinations | 47 unique static internal hrefs audited earlier; all resolve directly to live routes. The only `/docs/*changelog` matches in source are **external** provider changelog URLs in the provider registry, not internal links |
| Metadata / indexing | Public pages `index, follow` with unique title/description; private pages `noindex, nofollow` |
| Googlebot accessibility | Googlebot UA fetched `/`, `/docs/settings`, `/docs/impact-overview`, `/docs/alerts`, `/docs/cli` → **5/5 HTTP 200**, no challenge headers |
| Robots.txt | `Allow: /`, no `Disallow`, sitemap declared |

---

## 4. Verdict

The GSC exclusions are expected consequences of intentional permanent redirects and one intentionally noindexed private page. Nothing is broken, so nothing was changed. The single optional improvement is collapsing the `http://www` two-hop chain in Vercel domain settings.
