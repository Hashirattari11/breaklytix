# Breaklytix Security Audit (Feature Roadmap)

**Date:** 2026-12-10 · Scope: the seven features implemented in this cycle, on top of the existing security model.

---

## 1. Threat model summary

| Asset | Threat | Control |
|---|---|---|
| User GitHub tokens / App private key | Leak via logs or responses | Encrypted at rest (`crypto.py`); never logged; installation tokens held in memory only |
| Discord/Teams webhook URLs | Credential theft | Encrypted at rest; API returns masked URL only; never logged |
| Private source code | Exposure to crawlers or other tenants | Private routes noindex; backend enforces per-user ownership; PR analysis reads only via installation token |
| Webhook endpoint | Forged payloads, replay, flood | HMAC-SHA256 raw-body verification, delivery-id idempotency, 120/min rate limit, fail closed |
| Public scan/share pages | Private repo data exposure | Only public GitHub repos; no file contents persisted; redacted evidence |
| Changelog entries | Fabricated data | Official-source-only pipeline; public API exposes only stored fields |
| Dependency uploads | Abuse / storage of code | Auth required, 10-file and 300 KB caps, supported manifests only, parsed in memory, never stored |

## 2. Controls verified in code/tests

| Control | Where | Test |
|---|---|---|
| Constant-time webhook signature check; reject when secret missing | `github_pr.verify_signature`, `routers/github_webhooks.py` | `test_github_pr.py` (valid/invalid/missing/empty secret, 503, 401) |
| Replay protection via delivery id | `_claim_delivery` | `test_webhook_duplicate_delivery_is_not_reprocessed` |
| SSRF allow-list for webhook URLs (https, official hosts, no userinfo/port/IP/localhost) | `notify_channels.validate_webhook_url` | `test_invalid_webhooks_rejected` (10 cases) |
| Webhook URL encryption + masking | `channels.py`, `notify_channels.mask_webhook` | `test_mask_webhook_hides_token` |
| Secret redaction before a PR comment | `github_pr.build_comment` → `redact_snippet` | `test_comment_has_marker_and_redacts_secrets` |
| No automatic repository modification | `fixes.py`: PR only after explicit approve; `generate_fix` deterministic | existing fix tests |
| Tenant isolation for policies and channels | `_owned_repo` (404 on foreign repo), `user_id` filters on every channel query | existing repo-isolation pattern; route code review |
| Public changelog exposes no internal fields | `changelog_public.py` explicit select + mapping | `test_entries_are_classified_and_do_not_leak_internal_fields` |
| No fabricated public data | Empty state + official source; only stored values | `test_db_failure_is_honest_empty_state` |
| Auth required for channel/policy/dependency endpoints | `Depends(get_current_user_id)` | route inspection; dependency override in tests |

## 3. Findings and residual risks

| # | Severity | Finding | Status |
|---|---|---|---|
| S1 | Low | Webhook idempotency and channel dedupe fall back to best-effort when the new tables are not migrated (comment-marker dedupe still applies; a duplicate channel alert is theoretically possible during a race) | Accepted; apply the migration to close |
| S2 | Low | Discord/Teams delivery is server-side outbound HTTP; a compromised DB webhook could be pointed only at official hosts, but a revoked webhook can send failures into logs (no URL logged) | Accepted |
| S3 | Low | `X-GitHub-Delivery` rows grow unbounded without a retention job | Documented retention SQL in the migration |
| S4 | Info | `GITHUB_WEBHOOK_SECRET` is unset; the endpoint correctly returns 503 until configured | Expected |
| S5 | Info | Public changelog depends on `changelog_events` correctness; it displays source links so entries are auditable | Accepted |
| S6 | Medium (pre-existing) | Broad-scope `GITHUB_SCAN_TOKEN` and exposed Supabase PAT noted in earlier operational audits | Outside this feature scope; rotate as previously advised |

## 4. What was NOT security-tested

- No live penetration test against the deployed webhook endpoint.
- No fuzzing of the manifest parsers beyond malformed-input unit tests (parsers are exception-tolerant by design).
- No external review of the Teams Adaptive Card payload.

## 5. Verdict

No critical or high-severity issue was introduced by the seven features. All new endpoints are authenticated except the GitHub webhook, which is signature-authenticated and rate-limited. The design preserves tenant isolation, secret redaction and the "never modify a user repo without explicit approval" rule.
