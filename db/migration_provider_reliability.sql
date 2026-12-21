-- ============================================================================
-- Breaklytix — Provider reliability migration (additive)
-- ============================================================================
-- Supports the monitoring-health matrix:
--   * an index for "latest event per provider" lookups,
--   * a SQL aggregate so the API can expose the latest verified event date per
--     provider in one query instead of 44 round-trips.
-- The backend degrades honestly when this is not applied: the matrix reports
-- `latest_events_available: false` instead of inventing dates.
-- Idempotent: safe to re-run.
-- ============================================================================

create index if not exists idx_changelog_events_provider_time
  on changelog_events(api_name, detected_at desc);

create or replace function provider_latest_events()
returns table(provider_id text, latest_event_at timestamptz)
language sql
stable
as $$
  select api_name::text, max(detected_at)
  from changelog_events
  group by api_name;
$$;
