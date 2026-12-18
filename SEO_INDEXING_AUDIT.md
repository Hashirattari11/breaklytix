# Breaklytix — SEO Indexing Configuration Audit

**Date:** 2026-12-18 · **Environment:** production (`https://breaklytix.site`, backend `backend-virid-ten-43.vercel.app`).
**Scope:** read-only audit. No code, robots, sitemap, routing or authentication changes were made.

---

## 1. robots.txt

`GET https://breaklytix.site/robots.txt` → **200**, `text/plain`:
```
User-Agent: *
Allow: /
Allow: /dashboard
Allow: /admin
Allow: /auth
Allow: /login
Allow: /legal-acceptance

Sitemap: https://breaklytix.site/sitemap.xml
```
- **0 `Disallow` rules** — nothing public or private is blocked.
- Private prefixes are explicitly allowed so crawlers can read their `noindex` directive instead of reporting "Blocked by robots.txt".
- Correct absolute sitemap reference.

## 2. sitemap.xml

`GET /sitemap.xml` → **200**, `application/xml`, **47 URLs**:
- 47/47 unique, 47/47 HTTPS, 47/47 on the canonical apex domain.
- 47/47 return HTTP 200 (no redirects, no 404s).
- 0 private URLs (`login`, `auth`, `dashboard`, `admin`, `authorize`, `checkout`, `legal-acceptance`, `scan`).
- Real `lastModified` dates; no build-time timestamps.
- 43/47 served from Vercel edge cache (`HIT`/`PRERENDER`/`STALE`); all Brotli-compressed.

## 3. Public pages — crawlable & indexable

All **47** sitemap URLs checked on rendered HTML:
| Check | Result |
|---|---|
| HTTP 200 | **47/47** |
| `meta robots = index, follow` | **47/47** |
| Exactly one HTTPS self-canonical | **47/47** |
| `X-Robots-Tag` on public pages | **0** |
| `lang="en"` + viewport | 47/47 (earlier verified) |
| Duplicate titles/descriptions | 0 |
| Structured-data parse errors | 0 |

## 4. Canonical URLs

Every public page has **exactly one** `<link rel="canonical">`, HTTPS, apex domain, self-referencing. 0 mismatches, 0 canonicals pointing to the homepage from unrelated pages. Trailing-slash variants 308 to the no-slash canonical.

## 5. Private routes — noindex & protection

| Route | HTTP | Meta robots | X-Robots-Tag | In sitemap | User data in HTML |
|---|---:|---|---|---|---|
| `/login`, `/auth/github`, `/auth/callback` | 200 | noindex, nofollow | noindex, nofollow | no | none |
| `/dashboard` + billing/onboarding/settings/repos/health/dependencies | 200 | noindex, nofollow | noindex, nofollow | no | none |
| `/admin`, `/admin/users` | 307 → `/login?next=…` | n/a (redirect) | noindex, nofollow | no | none |
| `/legal-acceptance`, `/checkout`, `/authorize/test-token` | 200 | noindex, nofollow | noindex, nofollow | no | none |
| `/scan/{unknown-id}` | 404 | n/a | noindex | no | none |

Backend authorization boundary (unauthenticated): `/auth/me` → **401**, `/admin/overview` → **401**, `/admin/users` → **401**, `/channels` → **401**, `/dependencies/analyze` → **401**. No private data exposed; authentication unchanged.

## 6. Redirects & protocol consistency (Googlebot UA)

| From | Status | Location |
|---|---:|---|
| `http://breaklytix.site/` | 308 | `https://breaklytix.site/` |
| `http://www.breaklytix.site/` | 308 | `https://www.breaklytix.site/` |
| `https://www.breaklytix.site/` | 308 | `https://breaklytix.site/` |
| `https://breaklytix.site/api-breaking-changes/` | 308 | `/api-breaking-changes` |

All single-hop permanent redirects; no chains or loops.

## 7. Googlebot access to public resources

Googlebot UA (`Mozilla/5.0 (compatible; Googlebot/2.1; …)`) fetched 18 public URLs: homepage, pricing, providers, docs, glossary, blog + article, changelog hub + provider, about, security, contact, privacy, SEO landing, sitemap, robots, llms.txt, IndexNow key → **18/18 HTTP 200**, 0 challenge headers.

10 hashed CSS/JS resources from the homepage → **10/10 HTTP 200**, Brotli where applicable, `Cache-Control: public, max-age=31536000, immutable`.

## 8. Verdict

| Requirement | Status |
|---|---|
| robots.txt valid, no accidental block | ✅ |
| Sitemap canonical, indexable, 200-only | ✅ |
| Public pages crawlable + indexable | ✅ |
| Canonical on every public page | ✅ |
| Private routes noindex + auth-protected | ✅ |
| Googlebot can access public resources | ✅ |
| No private content exposed / auth weakened | ✅ |
| Unrelated functionality modified | **No changes made** |

**Note:** Google Search Console still shows stale "Blocked by robots.txt" (3) and "Page with redirect" (5) rows from earlier crawls. Live configuration is clean; those reports require **Validate Fix** in GSC by the account owner. No indexing/ranking claim is made without GSC data.
