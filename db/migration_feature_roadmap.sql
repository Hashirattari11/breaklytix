-- ============================================================================
-- Breaklytix — Feature Roadmap migration (additive)
-- ============================================================================
-- Covers the schema needed by:
--   Feature 2  GitHub PR auto-comment / status check  -> github_webhook_deliveries, repo_pr_policies
--   Feature 4  Discord & Teams alerts                  -> notification_channels, notification_deliveries
--
-- Conventions follow the rest of the schema: the FastAPI backend is the only
-- Supabase client and uses the service-role key, so RLS stays OFF here.
-- Webhook URLs are stored ENCRYPTED (Fernet, TOKEN_ENCRYPTION_KEY) and are
-- never returned in full by the API.
-- Every statement is idempotent: safe to re-run.
-- ============================================================================

-- ---------------------------------------------------------------------------
-- Feature 4: notification channels (Discord / Microsoft Teams)
-- ---------------------------------------------------------------------------
create table if not exists notification_channels (
  id            uuid primary key default gen_random_uuid(),
  user_id       uuid not null references users(id) on delete cascade,
  channel       text not null check (channel in ('discord', 'teams')),
  webhook_url   text not null,                 -- Fernet-encrypted, never plaintext
  min_severity  text not null default 'warning'
                check (min_severity in ('info', 'warning', 'critical')),
  enabled       boolean not null default true,
  created_at    timestamptz not null default now(),
  updated_at    timestamptz not null default now(),
  unique (user_id, channel)
);

create index if not exists idx_notification_channels_user
  on notification_channels(user_id);

-- Delivery history: one row per attempt group. The partial unique index makes
-- a retried alert idempotent per (user, channel, event).
create table if not exists notification_deliveries (
  id           uuid primary key default gen_random_uuid(),
  user_id      uuid not null,
  channel      text not null,
  event_key    text,
  severity     text,
  status       text not null,                 -- sent | failed | skipped | duplicate
  attempts     integer not null default 1,
  http_status  integer,
  error        text,
  created_at   timestamptz not null default now()
);

create index if not exists idx_notification_deliveries_user_time
  on notification_deliveries(user_id, created_at desc);

create unique index if not exists uq_notification_deliveries_sent_event
  on notification_deliveries(user_id, channel, event_key)
  where status = 'sent' and event_key is not null;

-- ---------------------------------------------------------------------------
-- Feature 2: GitHub webhook idempotency + per-repo PR policy
-- ---------------------------------------------------------------------------
create table if not exists github_webhook_deliveries (
  delivery_id     text primary key,            -- X-GitHub-Delivery
  event           text not null default '',
  action          text not null default '',
  repo_full_name  text not null default '',
  created_at      timestamptz not null default now()
);

create index if not exists idx_github_webhook_deliveries_time
  on github_webhook_deliveries(created_at desc);

create table if not exists repo_pr_policies (
  repo_id           uuid primary key references repos(id) on delete cascade,
  fail_on           text not null default 'breaking'
                    check (fail_on in ('none', 'any', 'sdk', 'notice', 'breaking')),
  comment_enabled   boolean not null default true,
  status_enabled    boolean not null default true,
  updated_at        timestamptz not null default now()
);

-- ---------------------------------------------------------------------------
-- Retention helper (optional, run by an operator or cron):
--   delete from github_webhook_deliveries where created_at < now() - interval '30 days';
--   delete from notification_deliveries  where created_at < now() - interval '90 days';
-- ---------------------------------------------------------------------------
