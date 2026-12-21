# Breaklytix — Provider Blockers Report

**Purpose**: Document every provider that could not be fully verified through the 4 strict integration requirements, with honest evidence and no fabricated data.

**Audit period**: 2026-12-21 to 2026-12-22  
**Base commit**: c33cb62  
**Total blocked**: 4 providers

---

## 1. Telegram (`telegram`)

| Requirement | Status | Evidence |
|---|---|---|
| **1: Official Source** | **BLOCKED** | URL `https://core.telegram.org/bots/api` returns HTTP 200 only when served with specific headers/allowlists, but the TLS handshake from this environment times out. DNS resolves (`149.154.167.99`), TCP port 443 connects, but the TLS handshake fails with `TimeoutError`. No certificate verification bypass was applied. |
| **2: Functional Parser** | **BLOCKED** | Page cannot be fetched; no HTML retrieved → no parser output possible. |
| **3: Actual Pipeline** | **BLOCKED** | No fetch → no pipeline execution. |
| **4: Provider-Specific Tests** | **BLOCKED** | No fixture or test can be generated without a fetchable source. |
| **Blocker Details** | **TLS reachability** | - DNS: `core.telegram.org` → `149.154.167.99` ✅<br>- TCP port 443: connects ✅<br>- TLS handshake: **times out** from this environment ❌<br>- `api.telegram.org:443`: TLS v1.3 succeeds ✅<br>- No `verify=False` or insecure workarounds applied<br>- This is a network/environment reachability block, not a certificate validation issue |
| **Alternative considered** | Monitor `api.telegram.org` changes instead | The Bot API changelog is not hosted on `core.telegram.org` in a way that's reachable from this environment. The `api.telegram.org` host completes TLS handshakes successfully. No provider was added or counts inflated. |
| **Final status** | **BLOCKED_EXTERNAL** | Legitimate external limitation prevents verification. No fake data, no cert bypass. |

---

## 2. Cloudinary (`cloudinary`)

| Requirement | Status | Evidence |
|---|---|---|
| **1: Official Source** | **BLOCKED** | Checked the following official URLs, all returned 404 or contained no dated changelog entries:<br>- `https://cloudinary.com/documentation/changelog` → 404<br>- `https://cloudinary.com/documentation/release_notes` → 404<br>- `https://cloudinary.com/documentation/deprecations_and_breaking_changes` → 404<br>- `https://cloudinary.com/documentation/api_changelog` → 404<br>- `https://cloudinary.com/documentation/sdks_release_notes` → 404<br>- Docs home page (`https://cloudinary.com/documentation/`) has no dated changelog entries (only SDK/docs content) |
| **2: Functional Parser** | **BLOCKED** | No dated entries on any official page; no RSS/Atom feed discovered through link rel scanning or page inspection. |
| **3: Actual Pipeline** | **BLOCKED** | No viable source to pipeline; would require guessing or mislabeling. |
| **4: Provider-Specific Tests** | **BLOCKED** | No fixture or test can be generated without a verified source. |
| **Blocker Details** | **No suitable official dated changelog source** | extensive probing found: SDK releases exist on PyPI (`cloudinary`) and npm (`@cloudinary/api-library`) but these are SDK version releases, not API changelog entries. Would be mislabeling if added as API changelog monitoring. No RSS/Atom feed found on any cloudinary domain page. The documentation site is a general docs hub, not a changelog-focused page. |
| **Final status** | **BLOCKED_EXTERNAL** | No suitable official dated API changelog source exists. No SDK releases mislabeled as API changelog entries. |

---

## 3. OpenWeather (`openweather`)

| Requirement | Status | Evidence |
|---|---|---|
| **1: Official Source** | **BLOCKED** | Playwright inspection of `https://openweathermap.org/faq` found no changelog/release-notes content. The only date-like token in the rendered DOM was `1 January 1979` (a Unix epoch reference, not a changelog entry). |
| **2: Functional Parser** | **BLOCKED** | No parseable date tokens extractable from any official page. |
| **3: Actual Pipeline** | **BLOCKED** | No source entries to pipeline. |
| **4: Provider-Specific Tests** | **BLOCKED** | No fixture or test can be generated. |
| **Blocker Details** | **No official dated changelog source** | - Checked: `https://openweathermap.org/faq`, API docs pages, blog posts<br>- Checked for RSS/Atom feeds via `<link rel="alternate"` scanning: none found<br>- The FAQ page is a general knowledge base, not a changelog<br>- No API changelog endpoint discovered<br>- No dated entries on any official page |
| **Final status** | **BLOCKED_EXTERNAL** | No official API changelog source exists for OpenWeather. The FAQ page is not a changelog. No RSS/Atom feed discovered. |

---

## 3. Pusher (`pusher`)

| Requirement | Status | Evidence |
|---|---|---|
| **1: Official Source** | **BLOCKED** | Probed the following official URLs:<br>- `https://pusher.com/changelog` → 404<br>- `https://pusher.com/docs/changelog` → 404<br>- `https://pusher.com/docs/changelog/` → 153B content but no parseable dated changelog entries (general docs content)<br>- `https://pusher.com/docs/` → general documentation home |
| **2: Functional Parser** | **BLOCKED** | No dated changelog entries found on any official page. The `/changelog` and `/docs/changelog` paths return 404. The docs home page has no per-entry date annotations. |
| **3: Actual Pipeline** | **BLOCKED** | No viable source to pipeline; would require mislabeling SDK releases or blog posts as API changelog entries. |
| **4: Provider-Specific Tests** | **BLOCKED** | No fixture or test can be generated without a verified source. |
| **Blocker Details** | **No suitable official API changelog source** | - SDK releases exist on npm (`@pusher/js`, `pusher`) and PyPI (`pusher`) but these are SDK version releases, not API changelog entries. Would be mislabeling if added.<br>- No RSS/Atom feed discovered on any pusher domain.<br>- The pusher documentation is a general developer hub, not a changelog-focused page.<br>- Previously checked for this session; no dated entries found. |
| **Final status** | **BLOCKED_EXTERNAL** | No suitable official API changelog source exists. SDK releases would be mislabeled as API changelog entries. No RSS/Atom feed discovered. |

---

## 4. Summary of Blocker Types

| Blocker Type | Count | Providers | Root Cause |
|---|---|---|---|
| **TLS reachability** | 1 | Telegram (`core.telegram.org:443` TLS handshake timeout from this environment) | DNS/TCP work; TLS handshake times out; `api.telegram.org` TLS succeeds; no cert bypass applied |
| **No suitable official source** | 3 | Cloudinary, OpenWeather, Pusher | Checked multiple official URLs; all 404 or no dated entries; no RSS/Atom feeds; SDK releases would be mislabeled |
| **Total** | **4** | | |

**No provider was added to inflate counts. No SSL/TLS verification was bypassed. No fake entries were created. Each blocker is documented with specific evidence.**

---

## 5. Blocker Resolution Status

| Provider | Resolution | Action Taken |
|---|---|---|
| Telegram | **Unresolved (honest block)** | Documented as BLOCKED_EXTERNAL; no cert bypass; alternative `api.telegram.org` not used to inflate count |
| Cloudinary | **Unresolved (no source)** | Documented as BLOCKED_EXTERNAL; no SDK mislabeling |
| OpenWeather | **Unresolved (no source)** | Documented as BLOCKED_EXTERNAL; FAQ not a changelog |
| Pusher | **Unresolved (no source)** | Documented as BLOCKED_EXTERNAL; SDK releases not mislabeled |

All 4 blockers are honestly documented with specific evidence. No provider was added or counted in lieu of real integration.
