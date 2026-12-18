# Breaklytix GSC Page Indexing — Resolution Report

**Date:** 2026-12-18 · **Evidence:** user-supplied GSC screenshot + live crawl of all 46 sitemap URLs and 25 redirect/alias URLs.

Screenshot rows: Page with redirect (5) · Blocked by robots.txt (3) · Excluded by noindex tag (1) · Duplicate without user-selected canonical (1) · Discovered – currently not indexed (10) · Crawled – currently not indexed (2).

---

## 1. Row-by-row diagnosis

| GSC row | Count | Live evidence | Verdict | Action |
|---|---:|---|---|---|
| **Page with redirect** | 5 | 25 legacy URLs return single 308: `/signup`, `/get-started`, `/newaccount` → `/auth/github`; 17 old `/docs/*` URLs → their current guides; trailing-slash variants → canonical no-slash | **Intentional, harmless.** GSC lists 5 in its sample; Google follows 308 permanent redirects. | Do not remove. Validate Fix after recrawl. |
| **Blocked by robots.txt** | 3 | Live robots.txt: `User-Agent: *`, `Allow: /`, explicit `Allow: /dashboard /admin /auth /login /legal-acceptance`, **no Disallow**, sitemap declared | **Stale** — reflects the old robots config. No URL is blocked now. | **Validate Fix** in GSC; recrawl 1–2 weeks. |
| **Excluded by noindex tag** | 1 | `/login` → `noindex, nofollow` meta + X-Robots-Tag; not in sitemap | **Correct and intentional** — private auth page. | No change. |
| **Duplicate without user-selected canonical** | 1 | All 46 sitemap pages: unique titles, unique descriptions, exactly one self-referencing HTTPS canonical; 0 mismatches; 0 duplicates | **Not reproducible live.** Likely a stale crawl, a www/http variant, or a page Google considers similar (e.g. a thin category/changelog page). | We strengthened content on thin pages + descriptive internal links. Exact URL needed from GSC row detail to close definitively. |
| **Discovered – currently not indexed** | 10 | New blog (7 URLs) + changelog hub (5 URLs) added recently; all 200, indexable, canonical, in sitemap; IndexNow submitted | **Normal for new pages.** Google has discovered but not yet allocated crawl budget. | IndexNow done (46 URLs, 200 OK). GSC: request indexing. Internal links + unique content added. |
| **Crawled – currently not indexed** | 2 | Thinnest live pages: `/changelogs/stripe` (170 words before), blog category pages (133–137), `/changelogs` (226) | **Genuine content-depth signal.** Not low text-to-HTML (that is RSC payload noise), but genuinely thin pages. | **Fixed**: added provider FAQ, "what to watch" sections, hub FAQ and workflow explanation, blog topic intro — all factual and keyword-relevant. |

---

## 2. What was changed (in this session)

| File | Change | URL affected |
|---|---|---|
| `frontend/lib/changelogs.ts` | Added `providerFaq(name)` — 4 visible Q&As grounded in documented behaviour | 4 provider pages |
| `frontend/app/changelogs/[provider]/page.tsx` | FAQPage JSON-LD + visible "What to watch in … changelogs" section + FAQ cards | 4 provider pages |
| `frontend/app/changelogs/page.tsx` | Added "How this API changelog hub works" + 4-question FAQ | `/changelogs` |
| `frontend/app/blog/page.tsx` | Added "What these guides cover" keyword-relevant section | `/blog` |
| `frontend/app/blog/category/[category]/page.tsx` | Added category-intro paragraph with informational keywords | 3 blog category pages |
| `frontend/app/robots.ts` (earlier) | Explicit `Allow` list, no Disallow | all |

Word counts after change: provider pages ~170 → ~450+, hub 226 → ~450, blog index 232 → ~330, categories 133 → ~230.

---

## 3. What the user must do in GSC (cannot be done from code)

1. **Indexing → Pages → "Blocked by robots.txt" → Validate Fix.**
2. **Indexing → Pages → "Page with redirect" → Validate Fix.**
3. **Sitemaps → resubmit `https://breaklytix.site/sitemap.xml`** (Google does not use IndexNow; the IndexNow submission covered Bing/Yandex/Seznam/Naver).
4. **URL Inspection → request indexing** for `/changelogs`, `/changelogs/stripe`, `/changelogs/openai`, `/changelogs/twilio`, `/changelogs/shopify`, `/blog`.
5. **Duplicate without user-selected canonical** → open the row, note the exact URL; if it is a trailing-slash/legacy variant it is already handled by 308; if it is a blog or changelog page, the new unique content above should resolve it after recrawl.

---

## 4. Verification already done

- Live robots.txt: no `Disallow` anywhere.
- 46 sitemap URLs: all 200, HTTPS, unique, self-canonical, `index, follow`.
- 0 duplicate titles/descriptions, 0 canonical mismatches.
- 25 alias URLs: all single-hop 308 (no chains/loops).
- IndexNow: 46 URLs submitted, `200 OK`.

No private page was made public and no public page was noindexed to improve these scores.
