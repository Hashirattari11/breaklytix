---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://developers.notion.com/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://developers.notion.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Changelog

**December 15, 2026**

### Dates Notion can't store are saved as text in page markdown writes

When a page markdown write adds a date mention Notion can't store, such as `<date start="2026-02-30" />` or a time with an unknown time zone, Notion now saves its value as plain text instead of storing a date mention. An empty mention such as `<date start="" />` is removed instead. `notion-create-pages`, `notion-update-page`, and synchronous [Update page markdown](https://developers.notion.com/reference/update-page-markdown.md) requests return an `invalid_date_mention` warning. [Create a page](https://developers.notion.com/reference/post-page.md) with markdown applies the same fallback without a warning. See [Update warnings](https://developers.notion.com/guides/data-apis/working-with-markdown-content.md#update-warnings).

### Read files with `notion-get-file-content` in Notion MCP

The new [`notion-get-file-content`](https://developers.notion.com/guides/mcp/tools-files-reference#read-a-file) tool returns the contents of a file on a Notion page. Pass a `notion-file-block://` reference from `notion-fetch` or a link from `notion-get-file-download-urls`. The result is one MCP content block: text for UTF-8 text files (including SVG), an image block for binary images, and a base64 `blob` for other files. Files are limited to 5 MiB. The tool is available in OAuth connections.

[`notion-get-file-download-urls`](https://developers.notion.com/guides/mcp/tools-files-reference#get-file-download-urls) now returns Notion links instead of signed URLs. A link is the same on every call and doesn't expire. A link to a private file opens only for a user who's signed in to Notion and can access it. The response no longer includes `expiry_time`. To read a file yourself, use `notion-get-file-content`.

**December 14, 2026**

### Pass query parameters separately in the JavaScript SDK

Starting in [`@notionhq/client` v5.35.2](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.35.2), the SDK throws `InvalidPathParameterError` if a request path contains a raw `?` or `#`. This prevents an ID from changing which endpoint receives your request.

If you use `notion.request()`, replace `path: "users?page_size=10"` with `path: "users", query: { page_size: 10 }`. If an ID contains `?` or `#`, encode them as `%3F` or `%23`, respectively.

**December 10, 2026**

### Permission groups in people properties

You can now filter `people` properties by permission group UUID with `contains` and `does_not_contain` in [data source queries](https://developers.notion.com/reference/filter-data-source-entries.md#people) and [views](https://developers.notion.com/guides/data-apis/working-with-views.md#quick-filters), including quick filters. `created_by` and `last_edited_by` filters still match users and bots only. Permission groups also work when reading and writing `people` [page property values](https://developers.notion.com/reference/page-property-values.md#people).

[Retrieve a page property item](https://developers.notion.com/reference/retrieve-a-page-property.md) returns `{ "object": "group", "id": "...", "name": "..." }` in `results[].people` for permission groups assigned to a `people` property. The endpoint already returned groups at runtime, and the OpenAPI schema now includes `groupObjectResponse` to match. Check `people.object === "group"` on property items (or `object === "group"` on entries in a page's `people` array) before reading user-only fields.

**SDK support**: [`@notionhq/client` v5.35.0](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.35.0) adds `GroupObjectResponse` to `PeoplePropertyItemObjectResponse.people` and updates `isFullUser` to accept group objects and return `false`. In TypeScript, call `isFullUser(item.people)` before reading full-user fields, and check `item.people.object === "group"` to handle groups.

### Related-page formulas and `formulaCode://` fetch

Formula properties created or updated through the Public API and Notion MCP can now reference properties on related data sources in the same workspace (up to two hops deep and 10 data sources total) when the connection or user can read them. In Notion MCP, `notion-fetch` also accepts `formulaCode://` URLs from database and data source responses to return a formula property's expression. See [Formula](https://developers.notion.com/reference/property-object.md#formula) and [Fetch Notion content](https://developers.notion.com/guides/mcp/tools-search-reference.md#fetch-notion-content).

### Formula grouping, group order, and hidden groups in Notion MCP views

`notion-fetch` on `view://` URLs now returns `groupBy` for formula, rollup, location, and metadata properties, along with saved manual `groupOrder` and `hiddenGroups`. `notion-create-view` and `notion-update-view` also support `ORDER` and `HIDE GROUPS` in `GROUP BY` and `SUB GROUP BY`. See [Create a view](https://developers.notion.com/guides/mcp/tools-databases-reference.md#create-a-view) and [Fetch Notion content](https://developers.notion.com/guides/mcp/tools-search-reference.md#fetch-notion-content).

**December 4, 2026**

### Deprecating the multiple data source query tool in Notion MCP

`notion-query-multiple-data-sources` is deprecated and no longer listed. Call `notion-query-data-sources` instead, and pass the same values as `{"data": {"mode": "sql", "data_source_urls": [...], "query": "...", "params": [...]}}`. SQL mode takes one or more data source URLs, so it handles the same joins, unions, and totals. Calls to the old tool name still work for now. They run as SQL mode in `notion-query-data-sources` and the result names that tool.

**December 2, 2026**

### Merged table cells

Table blocks now include a read-only `merged_cells` array. Each entry gives the row and column of a merge's top-left cell and how many rows and columns it covers. Tables without merged cells return an empty array. See [Table](https://developers.notion.com/reference/block.md#table).

**December 1, 2026**

### Token rotation for internal connections

Internal connections can now replace their own API tokens on a schedule. Choose a token expiration in the Developer portal, register a signing key, and exchange the current token for a new one with the token exchange grant on [Create a token](https://developers.notion.com/reference/create-a-token.md). Each exchange is signed with a `private_key_jwt` client assertion, so a token alone can't create another. See [Rotate an internal connection's API token](https://developers.notion.com/guides/connections-and-tokens/rotate-internal-connection-tokens.md).

Internal connections without a signing key can turn on **Rotate automatically** instead. Notion then creates a new token 7 days before the current one expires and tells the connection's owners to switch to it. See [Automatic rotation](https://developers.notion.com/guides/connections-and-tokens/token-rotation.md#automatic-rotation).

**SDK support**: [`@notionhq/client` v5.34.0](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.34.0) adds `oauth.exchangeToken`, which builds the client assertion and exchanges the token in one call. See [Use the JavaScript SDK](https://developers.notion.com/guides/connections-and-tokens/rotate-internal-connection-tokens.md#use-the-javascript-sdk).

**CLI support**: `ntn tokens rotate` in the Notion CLI 0.23.33 rotates a token that's stored in a file. See [Use the CLI](https://developers.notion.com/guides/connections-and-tokens/rotate-internal-connection-tokens.md#use-the-cli).

**November 30, 2026**

### New API version: `2026-12-01`

Notion API version `2026-12-01` is out, and it's now the latest version. It has seven breaking changes:

* [Search and Query a data source](https://developers.notion.com/guides/get-started/upgrade-guide-2026-12-01.md#request-only-the-page-properties-you-read) return only each page's title property unless you pass `filter_properties`.
* [Status filters](https://developers.notion.com/guides/get-started/upgrade-guide-2026-12-01.md#use-group-operators-for-status-groups) `equals` and `does_not_equal` match only option names. Use `group_equals` and `group_does_not_equal` for groups.
* [Notion-flavored Markdown](https://developers.notion.com/guides/get-started/upgrade-guide-2026-12-01.md#send-notion-flavored-markdown) (`v2`) is the default, and `markdown_version: "v1"` returns a `validation_error`.
* [Update page markdown](https://developers.notion.com/guides/get-started/upgrade-guide-2026-12-01.md#replace-replace_content_range-with-update_content) rejects `replace_content_range`. Use `update_content`.
* [`insert_content.after`](https://developers.notion.com/guides/get-started/upgrade-guide-2026-12-01#replace-after-with-an-anchored-position) is read as an `after_content` anchor that must match the start of one block.
* [A person's `name`](https://developers.notion.com/guides/get-started/upgrade-guide-2026-12-01#handle-a-null-person-name) is `null` when they have no name, instead of their email or "Anonymous".
* [Files and people properties limited to one entry](https://developers.notion.com/guides/get-started/upgrade-guide-2026-12-01.md#write-one-entry-to-a-property-limited-to-one) return a `validation_error` when a page write sends more than one.

You can make each change on `2026-03-11` first, then switch the `Notion-Version` header. Connection webhook subscriptions can also use `2026-12-01`, and their payloads don't change. See the [upgrade guide](https://developers.notion.com/guides/get-started/upgrade-guide-2026-12-01.md) for steps.

**SDK support**: [`@notionhq/client` v5.33.0](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.33.0) accepts `2026-12-01` in webhook payload types. Its default version stays `2025-09-03`, so pass `notionVersion: "2026-12-01"` to the `Client` to use the new version.

**November 25, 2026**

### Page permissions webhook

The new [`page.permissions_updated`](https://developers.notion.com/reference/webhooks/page-permissions-updated) webhook event fires when a page's sharing or access settings change, such as when someone shares it to the web. It's off by default: select **Page permissions updated** in your subscription to get it. The event doesn't say what changed, so [retrieve the page](https://developers.notion.com/reference/retrieve-a-page.md) and check `public_url` to see whether it's shared to the web.

**November 24, 2026**

### Insert markdown next to a block

[Update page markdown](https://developers.notion.com/reference/update-page-markdown.md#inserting-content) now accepts `after_content` and `before_content` positions on `insert_content`. Set `position: { "type": "after_content", "anchor": "## Action items" }` to insert next to the block the anchor matches, at that block's nesting level. Anchored positions require `markdown_version: "v2"`.

The ellipsis-based `insert_content.after` parameter is now deprecated. Use `position` with `after_content` instead. `insert_content` itself is no longer marked as legacy.

**SDK support**: [`@notionhq/client` v5.32.0](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.32.0) types the anchored positions and marks `after` as deprecated.

**November 18, 2026**

### Admin API analytics reports in beta

The [Admin API](https://developers.notion.com/reference/admin/intro.md) can now create and download [analytics reports](https://developers.notion.com/reference/admin/analytics-reports.md) for user activity, content pages, AI usage, and skills. Each report type needs its own scope: `user-analytics:read`, `content-analytics:read`, `ai-analytics:read`, or `skills-analytics:read`.

**November 16, 2026**

### Create full-page meeting notes

[`POST /v1/meeting_notes`](https://developers.notion.com/reference/create-meeting-note-page) creates a full-page meeting note. With `calendar_event`, it returns the event's existing meeting note or creates one. [`PATCH /v1/meeting_notes/:meeting_note_id`](https://developers.notion.com/reference/update-meeting-note-page) links a full-page meeting note to a calendar event. Both endpoints accept personal access tokens and Workers with a connected calendar. See [Using Notion API from a worker](https://developers.notion.com/workers/guides/api-client.md#create-a-meeting-note-for-a-calendar-event) for the Worker flow.

### Full-page meeting notes in block responses

The block endpoints return full-page meeting notes as [`meeting_notes` blocks](https://developers.notion.com/reference/block#meeting-notes). Meeting notes blocks now include `is_full_page`, and `calendar_event` includes the event's `event_id`.

### Meeting note tools in Notion MCP

`notion-create-meeting-note` creates a full-page meeting note, optionally for a calendar event. `notion-link-meeting-note-to-calendar-event` links an existing meeting note to an event, and `notion-convert-to-meetings-database` turns a regular database into a Meetings database. See [Create a meeting note](https://developers.notion.com/guides/mcp/tools-pages-reference.md#create-a-meeting-note).

**November 11, 2026**

### Faster page webhooks

[`page.created`](https://developers.notion.com/reference/webhooks/page-created) webhook events now arrive right away, usually within a few seconds. Before, they waited about a minute so later changes could be combined into them. The first [`page.properties_updated`](https://developers.notion.com/reference/webhooks/page-properties-updated) event for a page also arrives right away, and later property edits in the next minute are combined into one event. See [Event aggregation](https://developers.notion.com/reference/webhooks-events-delivery.md#event-aggregation) for details. If you apply templates when creating pages, check the updated steps in [Creating pages from templates](https://developers.notion.com/guides/data-apis/creating-pages-from-templates.md#how-aggregated-events-work).

### Notion MCP is retiring its legacy SSE endpoint

If your client connects to `https://mcp.notion.com/sse`, switch its transport to Streamable HTTP and its URL to `https://mcp.notion.com/mcp`. The legacy endpoint shuts down on **February 23, 2027**. See [Migrate from the legacy SSE endpoint](https://developers.notion.com/guides/mcp/get-started-with-mcp#migrate-from-the-legacy-sse-endpoint).

**November 10, 2026**

### Mention or assign a Custom Agent by ID

With the [View sessions and interact with agents](https://developers.notion.com/reference/capabilities.md#agent-capabilities) capability, you can now mention a shared Custom Agent in [rich text](https://developers.notion.com/reference/rich-text.md#user-mention-type-object). Use its agent ID or bot user ID for a mention or a [people property](https://developers.notion.com/reference/page-property-values.md#people) assignment. Either action can start an agent run.

When you read a mention or assignment, the [bot user object](https://developers.notion.com/reference/user.md#bots) gives you the agent ID in `agent_id` and the bot user ID in `id`.

### Small session credit usage

`credits_used` in [Retrieve a session](https://developers.notion.com/reference/notion-agent-apis/retrieve-session.md) and [Query sessions](https://developers.notion.com/reference/notion-agent-apis/query-sessions.md) no longer reads as `0` for sessions that used less than 0.01 credits. Below 0.01, it has at most two significant figures, so 0.004567 credits reads as `0.0045`. From 0.01 up, it still has at most two decimal places. Both rules round down.

**November 9, 2026**

### Custom Agents in people properties

You can now assign a Custom Agent to a `people` [page property value](https://developers.notion.com/reference/page-property-values.md#people) when you [create a page](https://developers.notion.com/reference/post-page.md) or [update page properties](https://developers.notion.com/reference/patch-page.md). The connection needs the [View sessions and interact with agents](https://developers.notion.com/reference/capabilities.md#agent-capabilities) capability, and the agent must be selected in the connection's **Agent access** tab. Assigning an agent can start a run, the same as assigning it in Notion.

Page responses now include assigned Custom Agents as [bot user objects](https://developers.notion.com/reference/user.md#bots). Before, they were left out of `people` arrays. A bot's `avatar_url` is now `null` when its icon isn't an image URL.

At launch, assignments required the agent's bot user ID, and rich text mentions returned a `validation_error`. The [November 10 update](https://developers.notion.com/page/changelog.md#mention-or-assign-a-custom-agent-by-id) adds support for agent IDs and mentions. [List all users](https://developers.notion.com/reference/get-users.md) still omits Custom Agents.

**November 5, 2026**

### Sync health on data source reads

Data source list and retrieval responses now include live `sync_metadata.health` for data sources synced by Notion's sync platform. [Retrieve a database](https://developers.notion.com/reference/retrieve-database.md) also includes health for each readable data source. When available, metadata includes `owner_user_id`, `resource`, and UTC ISO 8601 timestamps in `health.checks`.

If the health lookup fails or times out, the read still succeeds with `health: null`. Null means health is unavailable, not that the sync is unhealthy. Legacy and worker sync metadata stays unchanged. See [sync metadata](https://developers.notion.com/reference/data-source.md#sync-metadata) for the response fields and health states.

**November 4, 2026**

### Beta flags and typed view filters in the JavaScript SDK

Pass `betas` to a typed SDK method to opt one request into an [API beta](https://developers.notion.com/reference/versioning.md#beta-versions). TypeScript now accepts filters, sorts, and quick filters when you [create a view](https://developers.notion.com/reference/create-view.md). It also checks filters and quick filters on `views.update`.

**SDK support**: [`@notionhq/client` v5.31.0](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.31.0).

**November 3, 2026**

### Restore past versions in Notion MCP

`notion-restore-version` restores a page or database to how it looked at a past time. See [Restore a past version](https://developers.notion.com/guides/mcp/tools-comments-reference.md#restore-a-past-version).

**November 2, 2026**

### Notion Agent APIs are generally available

The [Notion Agent APIs](https://developers.notion.com/guides/notion-agent-apis/overview.md) are out of beta. If you still use the private alpha routes, they're deprecated. See [Upgrading from the alpha routes](https://developers.notion.com/guides/notion-agent-apis/upgrading-to-public-beta.md) for their replacements.

### Personal agent in the Notion Agent APIs

You can now chat with and manage the personal agent (Notion AI) through the Notion Agent APIs with a personal access token. Use `notion_ai` as the `agent_id` to start sessions, retrieve the agent, read its insights, and change its name and model. See [The personal agent](https://developers.notion.com/guides/notion-agent-apis/overview.md#authentication-and-access) for what it supports.

### Update an agent

[Update an agent](https://developers.notion.com/reference/notion-agent-apis/update-agent.md) (`PATCH /v1/agents/{agent_id}`) changes an agent's name, description, model, status, or favorite state in one request.

[Update agent status](https://developers.notion.com/reference/notion-agent-apis/update-agent-status.md) is now deprecated. Send `status` to Update an agent instead.

**October 30, 2026**

### Stored sync metadata on data sources

Data source list and retrieval responses now include optional [stored sync metadata](https://developers.notion.com/reference/data-source.md#sync-metadata), with documented provider values and ISO 8601 timestamps. [Retrieve a database](https://developers.notion.com/reference/retrieve-database.md) also includes this metadata for each readable data source.

### Notion-flavored Markdown becomes the default in the next Notion-Version

The next Notion-Version will make Notion-flavored Markdown (`markdown_version: "v2"`) the default on the markdown endpoints: [`POST /v1/pages`](https://developers.notion.com/reference/post-page), [`GET /v1/pages/:page_id/markdown`](https://developers.notion.com/reference/retrieve-page-markdown), [`PATCH /v1/pages/:page_id/markdown`](https://developers.notion.com/reference/update-page-markdown), [`POST /v1/comments`](https://developers.notion.com/reference/create-a-comment), and [`PATCH /v1/comments/:comment_id`](https://developers.notion.com/reference/update-a-comment). On that version, requests without `markdown_version` will use `v2`. Requests that set `markdown_version` to `v1` will return a `400` `validation_error`.

For now, nothing changes for requests that send a current `Notion-Version`. They keep enhanced markdown (`v1`) as the default, and you can still opt in to `v2` with the parameter.

Enhanced markdown (`v1`) is now deprecated. We'll post the new version's name and release date in this changelog before it ships. We plan to retire `v1` on every Notion-Version about three months after that, and we'll post the retirement date here at least three months ahead.

To get ready, set `markdown_version` to `v2` on your markdown requests now and test the results. See [Markdown versions](https://developers.notion.com/guides/data-apis/working-with-markdown-content.md#markdown-versions) for where to send the parameter, and the [Notion-flavored Markdown format reference](https://developers.notion.com/guides/data-apis/notion-flavored-markdown.md) for the syntax.

**SDK support**: `@notionhq/client` [`v5.29.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.29.0) adds `markdown_version` to the page markdown and comment methods.

### Fractional credit usage in the Notion Agent APIs

Credit usage fields in the Notion Agent APIs now report fractional credits, and each field rounds the same way every time. Both rules below round down.

`credits_used` in [Retrieve a session](https://developers.notion.com/reference/notion-agent-apis/retrieve-session.md) and [Query sessions](https://developers.notion.com/reference/notion-agent-apis/query-sessions.md) has at most two decimal places, so 12.456789 credits reads as `12.45`.

`total_credits_used` in [Retrieve agent insights](https://developers.notion.com/reference/notion-agent-apis/retrieve-agent-insights.md) is a whole number from 1 up, so 12.7 credits reads as `12`. Below 1, it has at most two significant figures, so 0.456789 credits reads as `0.45`.

These fields were already typed as numbers. If your code assumes they're integers, update it to handle decimals.

**October 29, 2026**

### Property IDs on property comments

Comments on a database page property now include `property_id`, the ID of that property. It matches the property's `id` in the [page object](https://developers.notion.com/reference/page-property-values.md). The [Comment object](https://developers.notion.com/reference/comment-object.md) and the [`comment.created`](https://developers.notion.com/reference/webhooks/comment-created), [`comment.updated`](https://developers.notion.com/reference/webhooks/comment-updated), and [`comment.deleted`](https://developers.notion.com/reference/webhooks/comment-deleted) webhook payloads carry it. Other comments omit it.

**SDK support**: `@notionhq/client` [`v5.29.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.29.0) adds `property_id` to the comment response and comment webhook types.

### See version changes in Notion MCP

`notion-get-version-changes` lists what changed in a page or database between two times and who changed it. See [Get version changes](https://developers.notion.com/guides/mcp/tools-comments-reference.md#get-version-changes).

**October 27, 2026**

### Suggest edits in Notion MCP

Three new Notion MCP tools let an assistant propose changes that a person reviews in Notion. `notion-create-suggested-edit` adds a suggested edit to a page without changing its accepted content. `notion-get-suggested-edit` shows a pending suggestion's before-and-after diff, and `notion-resolve-suggested-edit` accepts or rejects it. `notion-get-comments` now lists pending suggestions too. The tools need a Business or Enterprise plan. See [Suggest edits](https://developers.notion.com/guides/mcp/tools-comments-reference.md#suggest-edits).

### View past versions in Notion MCP

`notion-view-version` shows a page or database as it looked at a past time. See [View a past version](https://developers.notion.com/guides/mcp/tools-comments-reference.md#view-a-past-version).

**October 26, 2026**

### See connection health in the Developer portal

Internal and public connections now have a **Health** tab in the Developer portal. It shows the connection's API requests from the last 24 hours, including how many failed and why. A warning also appears when a connection's requests are blocked or receive a lot of client errors or rate-limit responses. See [Connection health](https://developers.notion.com/guides/developer-tools/connection-health.md).

### Open connected-source results with `notion-fetch`

`notion-fetch` now opens results from `notion-connector-search` in hosted Notion MCP sessions. Pass a result's `id` or `url` to read the full item, such as a Slack thread, Google Drive file, or GitHub issue. The response has the item's `title`, `url`, and `text`, and `metadata.type` is `connector`. Fetch reads the item through the user's own connection to that source, so it returns only what that connection can see. It works for Notion MCP OAuth connections and personal access tokens when the user has the same AI access as `notion-connector-search`. Outlook, Google Calendar, and Confluence results still can't be fetched. See [Search connected sources](https://developers.notion.com/guides/mcp/tools-search-reference.md#search-connected-sources).

### Page markdown ignores pending suggested edits

[Retrieve a page as markdown](https://developers.notion.com/reference/retrieve-page-markdown.md) and the `notion-fetch` MCP tool now show only accepted page content. Suggested edits that nobody has accepted yet no longer show up as page text. [Update a page's content as markdown](https://developers.notion.com/reference/update-page-markdown.md) and the `notion-update-page` MCP tool match `old_str` against that same view, so text you copy from a retrieved page still matches, and an edit can't target a proposal as if it were page text.

**October 22, 2026**

### Status properties show their default option

[Status](https://developers.notion.com/reference/property-object.md#status) property schemas now include a read-only `default_option`. It is the name of the option a page shows when it has no explicit Status value, or `null` when no default is configured. Look it up in `options` rather than assuming the first option is the default. It appears wherever the API returns a data source's properties, such as [Retrieve a data source](https://developers.notion.com/reference/retrieve-a-data-source.md). In Notion MCP, [`notion-fetch`](https://developers.notion.com/guides/mcp/tools-search-reference#fetch-notion-content) also shows the default in each data source's schema.

**SDK support**: `@notionhq/client` [`v5.28.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.28.0) adds `default_option` to the Status property response type.

**October 20, 2026**

### Show or hide a database's data source title

[Create a database](https://developers.notion.com/reference/create-database.md), [Update a database](https://developers.notion.com/reference/update-database.md), and `create_database` on [Create a view](https://developers.notion.com/reference/create-view.md) now accept `show_data_source_title`. It controls the **Show data source title** setting in the Notion app, which shows or hides the title above a database's views. Database objects now include the current value. The `notion-create-view` MCP tool also accepts `show_data_source_title` when it adds a linked view to a page. See [Creating a linked database view](https://developers.notion.com/guides/data-apis/working-with-views.md#creating-a-linked-database-view).

### Separate Notion and connected-source search in Notion MCP

`notion-search` now searches only Notion pages and databases in hosted Notion MCP sessions. The new `notion-connector-search` tool searches connected sources such as Slack, Google Drive, GitHub, mail, and calendar. Sessions list it when the user has AI search and the workspace has a connected source. Pass `sources` to search only some sources. The response lists the sources it searched and warns about any source that failed or timed out. `notion-ai-search` no longer appears in `tools/list`, but it stays callable by name. Workspace-owned connections keep their selected tools. If `notion-connector-search` doesn't appear, refresh the client's tool list or reconnect Notion MCP. In ChatGPT, it appears after OpenAI reviews the updated Notion app. See [Supported tools](https://developers.notion.com/guides/mcp/tools-search-reference.md).

**October 16, 2026**

### Partial `update_content` edits return warnings

When some `update_content` edits match and others don't, [Update page markdown](https://developers.notion.com/reference/update-page-markdown.md) and the `notion-update-page` MCP tool now apply the edits that match and list each miss in `warnings` with code `no_match`, or `indentation_mismatch` when the text is on the page with different indentation. This works for both markdown versions. The request fails only when no content-changing edit matches. Before, REST skipped misses without saying so, and MCP failed the whole call. See [Update warnings](https://developers.notion.com/guides/data-apis/working-with-markdown-content.md#update-warnings).

### Property auto-fixes return warnings instead of errors in Notion MCP

`notion-create-pages` and `notion-update-page` used to fail with `validation_error` when they auto-fixed a property, even though the fix was safe. Examples are writing `URL` under its data-source key `userDefined:URL` and coercing `is_datetime` to 0 or 1. Both tools now write the page and report each fix in the optional `warnings` array. Each `notion-create-pages` warning has an `index` that points to the page in the input. A property value that can't be written still fails the call. Each page's `properties` in the `notion-create-pages` result now shows what was saved, under the keys it was saved to, such as `userDefined:URL`, and leaves out keys the tool skipped, such as `id`. See [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools).

### Calendar tools in Notion MCP

You can now read schedules and manage Calendar events through user-authorized Notion MCP connections on all Notion plans. See [Supported tools](https://developers.notion.com/guides/mcp/tools-calendars).

### Icon-only and cover-only page updates in Notion MCP

[`notion-update-page`](https://developers.notion.com/guides/mcp/mcp-supported-tools) now accepts `"command": "update_properties"` with only `icon`, `cover`, or `is_skill`, so you can change a page's icon or cover without sending `properties`. Before, the call returned a `validation_error` that said `properties` was required.

**October 15, 2026**

### Comment-only connections can retrieve their own bot user

[Retrieve your token's bot user](https://developers.notion.com/reference/get-self.md) now works for connections that have only comment capabilities. Before this change, those connections got a `403` `restricted_resource` error, so they had no direct way to look up their own bot ID.

**October 14, 2026**

### Return fewer page properties from search

[Search](https://developers.notion.com/reference/post-search.md#return-fewer-page-properties) now accepts the `filter_properties` query parameter, so you can return only the page properties you need. It works like it does on data source queries, except that search skips names or IDs that don't exist on a page.

### List page backlinks in Notion MCP

The new `notion-list-page-backlinks` tool lists the pages in the same workspace that link to or mention a page or database. It returns IDs, titles, and URLs, and only for pages the user can open. See [List page backlinks](https://developers.notion.com/guides/mcp/tools-search-reference.md#list-page-backlinks).

### Look up permission groups in Notion MCP

The new `notion-get-groups` tool lists the permission groups a user can see, with their IDs and names. People properties show a group only as `space_permission_group-<id>`, so assistants can now turn that ID into a name, or find a group by name before setting it. See [Get groups](https://developers.notion.com/guides/mcp/tools-search-reference.md#get-groups).

**October 13, 2026**

### Delete pages and databases in Notion MCP

Two new Notion MCP tools move content to Trash after the user confirms. `notion-delete-pages` moves up to 20 pages, and `notion-delete-databases` moves up to 20 databases with their rows. Both need the update content capability. Locked pages and databases can't be moved to Trash. To undo a deletion, use `notion-restore-pages` or restore the item from Trash in Notion. See [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools).

### Edit, delete, and react to comments in Notion MCP

Four new Notion MCP tools change existing comments. `notion-update-comment` replaces the text of a comment the user wrote, and `notion-delete-comment` deletes one. `notion-set-discussion-resolved` resolves or reopens a discussion. `notion-set-comment-reaction` adds or removes the user's emoji reaction. The tools need a Business or Enterprise plan. Get comment and discussion IDs from `notion-get-comments` or `notion-create-comment`. See [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools).

**October 9, 2026**

### Data source schema update fixes

[Update a data source](https://developers.notion.com/reference/update-a-data-source.md) now changes the `color` of an existing `select`, `multi_select`, or `status` option instead of returning a `validation_error`. Option names also match existing options without regard to case, so sending `high` keeps the existing `High` option and its ID instead of replacing it. See [Existing select options](https://developers.notion.com/reference/update-data-source-properties.md#existing-select-options).

Property updates now keep the existing `description` when you omit it, for every property type and when you change a type. Send `null` to clear it. The same rule applies to an option’s own `description`. Omitting `options` on a `select` or `multi_select` update now keeps the current options. See [Update data source properties](https://developers.notion.com/reference/update-data-source-properties.md).

### Admin API list endpoints accept `start_cursor`

[List MCP client connections](https://developers.notion.com/reference/admin/list-mcp-client-connections.md) and [List personal access tokens](https://developers.notion.com/reference/admin/list-personal-access-tokens.md) now accept `start_cursor`, like other Admin API list endpoints. Before this change, these endpoints ignored `start_cursor` and returned the first page again. The `cursor` parameter still works but is deprecated. If you send both with different values, the request fails with a `400` error.

### `notion-download-skill` returns markdown for Skills without files

When a Skill has no supporting files, `notion-download-skill` in Notion MCP now returns `markdown`, the full `SKILL.md` text with its frontmatter, instead of a `url` to an archive. Skills with supporting files still return a signed `url`. See [Use Notion Skills with MCP](https://developers.notion.com/guides/mcp/notion-skills.md#download-a-complete-skill).

**October 8, 2026**

### Control notifications from page writes

Page write endpoints now accept `notifications.mode`. Set it to `silent` to skip page update, @mention, and Person property notifications for the change. Database automations, reminders, and connection webhooks still work as usual. See [Create a page](https://developers.notion.com/reference/post-page.md), [Update a page](https://developers.notion.com/reference/patch-page.md), and [Append block children](https://developers.notion.com/reference/patch-block-children.md) for details.

**October 7, 2026**

### One search tool in Notion MCP

Hosted Notion MCP sessions now list one content-search tool, [`notion-search`](https://developers.notion.com/guides/mcp/mcp-supported-tools) (`search` for OpenAI clients). Its description matches the user's AI search access. It describes AI search when the user has it, and keyword search otherwise, with a one-line upgrade note when the plan lacks AI search. `notion-ai-search` no longer appears in `tools/list`, but it stays callable by name, so clients with a cached tool list keep working. Workspace-owned MCP connections, which have a selected tool list, keep the earlier tool list and descriptions. In the other sessions, the server instructions also tell clients to use the Notion search tool for every content search.

### `notion-get-tool-access` is optional

Except on workspace-owned connections, tool descriptions no longer tell clients to call `notion-get-tool-access` before they use a tool. Tools apply access limits themselves and report them in their results. Call [`notion-get-tool-access`](https://developers.notion.com/guides/mcp/mcp-supported-tools) only when you want plan or parameter details up front. This replaces the September 17, 2026 advice to call it first.

### OpenAI's search and fetch shape for ChatGPT

For ChatGPT connections, a content search with `search` returns `{ results: [{ id, title, url }] }` and `fetch` returns `{ id, title, text, url, metadata }`, as both `structuredContent` and JSON text. This is the shape that [OpenAI's MCP requirements](https://developers.openai.com/api/docs/mcp) set for company knowledge and deep research. ChatGPT search results no longer include highlights, `path`, timestamps, or `notices`. When `fetch` gets `include_file_urls: true`, file download URLs are under `metadata.references`. User lookups and other clients don't change; see [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools).

### Status group filters beta

Status filters can now match groups with `group_equals` and `group_does_not_equal`. These operators remove option and group name ambiguity.

Send `Notion-Beta: status-group-filters-2026-10-06` to opt in. With the header, `equals` and `does_not_equal` match only option names. [Views](https://developers.notion.com/reference/view.md) return saved group filters with group operators. Without the header, nothing changes. See [Status group filters beta](https://developers.notion.com/reference/filter-data-source-entries.md#status-group-filters-beta).

### Warnings from `notion-update-page`

`notion-update-page` now returns an optional `warnings` array, for direct and queued updates, when it changed or ignored part of the input, such as lines dropped for incorrect indentation or text auto-corrected to match the page. Each warning has a `code` and a `message`, and Markdown parser warnings also carry `category` and `autofix`. Each message is at most 500 characters; a longer one is cut and ends with a note giving its original length. A clean update has no `warnings` key; see [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools).

**October 6, 2026**

### Personal memories in Notion MCP

Connected AI clients can now save and retrieve personal memories in Notion across sessions. Use `notion-memory-search` to find relevant context and the existing page tools to read, create, or update memories; see [Memories in Notion MCP](https://developers.notion.com/guides/mcp/tools-skills-agents#personal-memories).

### No more tool-specific Notion MCP rate limits

`notion-search` and `notion-query-data-sources` no longer have their own rate limits. Calls to these tools now count toward the standard [request limits](https://developers.notion.com/reference/request-limits.md), like other Notion MCP tools. See [Supported tools](https://developers.notion.com/guides/mcp/rate-limits.md).

### Create teamspace root pages with Notion MCP

`notion-create-pages` now supports creating pages directly in a teamspace with `parent.teamspace_id`. Use a user-backed connection with permission to add top-level pages; see [Teamspace root pages](https://developers.notion.com/guides/mcp/tools-pages-reference.md#teamspace-root-pages) for details and an example.

**October 5, 2026**

### `notion-fetch` no longer signs file URLs by default

Page markdown from `notion-fetch` in Notion MCP now cites files in page blocks by stable `notion-file-block://` references, without signed URLs. Files in database properties are still signed inline. To get download URLs, call the new `notion-get-file-download-urls` tool with up to 25 references, or pass `include_file_urls: true` to `notion-fetch`. Keep the references, not the URLs, when you edit or copy page markdown. See [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools).

**October 2, 2026**

### Page edits return 400 when a page is too large to load

[Update a page's content as markdown](https://developers.notion.com/reference/update-page-markdown.md) and the `notion-update-page` MCP tool now return HTTP 400 `validation_error` when a page is too large to load in full (about 20,000 records, most of them blocks) and the edit targets a block that wasn't loaded or would remove content that wasn't loaded. Before, they returned HTTP 500 `internal_server_error`. Retrying the same request fails the same way. Content that wasn't loaded appears as `<unknown>` tags when you retrieve the page as markdown, so edit only content outside those tags. The response's `additional_data.limit_kind` is `page_record_count`, and `additional_data.limit` holds the limit.

**September 30, 2026**

### Custom blocks in markdown

The markdown content API and Notion MCP now read custom blocks with inherited bindings as `<custom-block definition-id="…" url="…" />` instead of `<unknown>`. You can place existing definitions and preserve unchanged instances during page edits; see [Working with markdown content](https://developers.notion.com/guides/data-apis/working-with-markdown-content.md#custom-blocks). Definition creation remains in private alpha.

### New SIEM event for the AI meeting notes consent setting

The SIEM and DLP event stream now sends `workspace.settings.meeting_notes_consent_setting_updated` when an admin changes whether a workspace requires consent before AI meeting notes transcription. The payload carries the final state, either `enabled` or `disabled`. See [SIEM events](https://developers.notion.com/compliance/siem-events.md).

This is separate from the existing audit log entry for a person confirming consent in a meeting. The new event records a change to the requirement, not an instance of consent.

### Preview: Notion-flavored Markdown with `markdown_version`

The markdown endpoints accept a new optional `markdown_version` parameter. Set it to `v2` to read and write Notion-flavored Markdown. This is an opt-in preview: `v1` (enhanced markdown) stays the default, and requests without the parameter work as before. Synchronous `v2` updates return parser `warnings`. Sending `markdown_version` without `markdown` on `POST /v1/pages` or the comment endpoints returns a `400` `validation_error`. See [Markdown versions](https://developers.notion.com/guides/data-apis/working-with-markdown-content.md#markdown-versions) and the [Notion-flavored Markdown format reference](https://developers.notion.com/guides/data-apis/notion-flavored-markdown.md).

**September 29, 2026**

### Completing the query tool update in Notion MCP

`notion-query-database-view` is no longer available. Call `notion-query-data-sources` instead, and pass the same `view_url` as `{"data": {"mode": "view", "view_url": "..."}}`. Calls to the old tool name now return a tool error that names this replacement.

**September 28, 2026**

### Higher Notion MCP search and query limits

Notion MCP now allows 20 search calls and 20 data source query calls per connection every 10 seconds. Rate-limit tool errors also include their structured JSON in the text response for clients that read only text. See [Supported tools](https://developers.notion.com/guides/mcp/rate-limits.md).

**September 25, 2026**

### Custom emoji icons are validated

A `custom_emoji` icon on a page, database, data source, or callout must now name a custom emoji in the integration's workspace. Otherwise the request returns a `validation_error` instead of saving an icon that reads back as `null`. See [Emoji and icon](https://developers.notion.com/reference/emoji-and-icon.md). Notion MCP applies the same check to `custom_emoji:<id>` page icons in [`notion-create-pages` and `notion-update-page`](https://developers.notion.com/guides/mcp/mcp-supported-tools).

**September 24, 2026**

### Rate limit waits in the response body

Any 429 or 529 response that includes a `Retry-After` header now repeats the wait in the body as `additional_data.retry_after`, so clients that can't read headers, such as MCP clients, can still see how long to wait. Two new `rate_limit_reason` values identify an endpoint's own limit (`public_api_endpoint_rate_limit`) and a connection whose API access has been restricted (`public_api_request_blocked`). A workspace-limit 429 now says that the limit is shared by all of the workspace's connections. See [Request limits](https://developers.notion.com/reference/request-limits.md#rate-limit-responses).

### Page writes return 504 when a request times out

[Update a page's content as markdown](https://developers.notion.com/reference/update-page-markdown.md) and the `notion-update-page` MCP tool now return HTTP 504 `gateway_timeout` when a request runs past its deadline. Before, they returned HTTP 500 `internal_server_error`. The `notion-create-pages` and `notion-convert-page-to-skill` MCP tools already returned 504 in this case. A 504 does not mean the write was undone, so check whether the change was saved before you retry it. A write that runs out of its time budget still returns 503 `service_unavailable`, with `additional_data.retry_guidance`. See [Request limits](https://developers.notion.com/reference/request-limits.md) for when to retry each status.

**September 23, 2026**

### Notion icon URLs are validated

An `external` icon URL that points at Notion's built-in icon set, such as `https://www.notion.so/icons/pizza_blue.svg`, sets a [native icon](https://developers.notion.com/reference/emoji-and-icon.md#icon) and reads back as `type: "icon"`. A URL that names no real icon or color now returns a `validation_error` instead of saving a broken icon. In Notion MCP, the page `icon` parameter on [`notion-create-pages` and `notion-update-page`](https://developers.notion.com/guides/mcp/mcp-supported-tools) now accepts the `icons/pizza_blue` identifier that `notion-fetch` returns, so an icon can be copied from one page to another.

**September 22, 2026**

### File uploads accept CAD and 3D model formats

The [File Upload API](https://developers.notion.com/guides/data-apis/working-with-files-and-media.md#supported-file-types) now accepts common CAD and 3D model formats, including `.dwg`, `.dxf`, `.dwf`, `.rvt`, `.rfa`, `.3dm`, `.step`, `.stl`, `.obj`, and `.glb`. They attach to pages as `file` blocks.

### `application/octet-stream` resolves from the file extension

Many HTTP clients label files with `application/octet-stream` when they can't infer a MIME type from the extension. [Create a file upload](https://developers.notion.com/reference/create-file.md) and [Send a file upload](https://developers.notion.com/reference/upload-file.md) now treat that generic type as unspecified and resolve the real type from the `filename` extension, or from the content type set at creation. Files with unsupported extensions are still rejected.

**September 17, 2026**

### Check tool access with `notion-get-tool-access`

Notion MCP has a new [`notion-get-tool-access`](https://developers.notion.com/guides/mcp/mcp-supported-tools) tool. Call it with `{}` to get the full connection-scoped `current_tool_access` map. It takes an optional `tool_names` array such as `["search", "ai_search"]` to narrow the result. Call it before you use a tool whose availability depends on the plan: to choose between `notion-search` and `notion-ai-search`, for example, or to see which parameters the workspace's plan restricts. Those tools now say so in their descriptions, and each points to one call for the whole map that you can reuse across them. It doesn't grant access or change the workspace.

Entries in the map can now include `restricted_parameters`, which maps a parameter path such as `filters.title_only` to the reason it's unavailable. A restriction applies even when the entry's `status` is `available`, so check it before sending the parameter. Read the reason against your requested value: a single teamspace remains supported even when `filters.teamspace_ids` lists a restriction on multiple teamspaces.

When `ai_search` is exposed and `available`, the map omits `search`, even when requested by name. Otherwise, the map can include both an available `search` entry and an unavailable `ai_search` entry, depending on the connection's selected tools. Choose only an exposed tool. If only `notion-ai-search` is exposed, plan restrictions still allow its Notion-only keyword fallback; billing restrictions don't.

### Search drops unavailable options instead of failing

A [`notion-search`](https://developers.notion.com/guides/mcp/mcp-supported-tools) or `notion-ai-search` call that asks for a filter or sort the workspace's plan doesn't include now runs the supported part of the search. These calls previously returned a `validation_error`. The response adds a `notices` array naming the dropped fields, with an upgrade link when available, and results can be broader than requested and use relevance sorting. On a plan without multiple-teamspace search, when `teamspace_id` and `filters.teamspace_ids` select different teamspaces, both are dropped. If dropping the options leaves an empty query with no supported constraint, the response returns no results and a notice asking for a non-empty query or a supported filter.

`notion-ai-search` content search on a plan without AI access now runs a keyword search in Notion only rather than returning an upgrade error. It still reports `type: "ai_search"` and explains in `notices` that connected sources weren't searched. A workspace with a billing restriction, such as an unpaid invoice, still gets a permission error asking a workspace owner to manage billing.

### `notion-ai-search` handles user lookup

[`notion-ai-search`](https://developers.notion.com/guides/mcp/mcp-supported-tools) now takes `query_type`. Set it to `user` with a name or email to look up a workspace user, and the response reports `type: "user_search"`, the same as `notion-search`. Omit `query_type`, or set it to `internal`, for a content search. Content filters and sorting aren't valid with a user lookup and return a `validation_error`. A user lookup doesn't need AI access, but both search tools need user information [capabilities](https://developers.notion.com/reference/capabilities.md). Workspace-owned MCP connections must also expose `notion-get-users`. Choose an exposed search tool; switching tools doesn't bypass these permissions.

**September 10, 2026**

### AI search accepts filters, and `notion-search` routes content queries to it

[`notion-ai-search`](https://developers.notion.com/guides/mcp/mcp-supported-tools) now accepts the exact filters and sort options that `notion-search` accepts, and it accepts an empty query for filter-only browsing. These options return Notion-only workspace results so the constraints are enforced exactly, and the response still reports `type: "ai_search"`. Omit them to search Notion and connected sources together. Filtering by editor, last-edited date, multiple teamspaces, title only, or content status, and sorting by date, still require Business or Enterprise. User lookup remains on `notion-search` with `query_type: "user"`.

Content searches sent to `notion-search` now run AI search when the connection can use it. When `notion-fetch` with the id `self` reports `current_tool_access.ai_search.status` as `available`, a keyword content query sent to `notion-search` searches Notion and connected sources and reports `type: "ai_search"`, so clients that haven't adopted `notion-ai-search` keep getting unified results. A call that passes an exact filter, an empty query, or a sort other than `relevance` stays on Notion workspace search. Routing respects the connection's tool list: a connection that can't use `notion-ai-search` keeps its content searches on workspace search, and the legacy `content_search_mode: "ai_search"` parameter returns a permission error for that connection. The 30-requests-per-minute limit on `notion-search` counts these calls either way.

### Session URL shorthand for Custom Agent session tools

Notion MCP's [Custom Agent session tools](https://developers.notion.com/guides/mcp/mcp-supported-tools) now accept the shorthand `session://<sessionId>` and `thread://<sessionId>` for `session_url`, resolving both in the connected workspace. The full form `session://<spaceId>/<sessionId>` that session tools return still works, and a full URL whose workspace ID differs from the connected workspace still returns HTTP 400 `validation_error`.

### Validation and conflict errors from Custom Agent session tools

Notion MCP's [Custom Agent session tools](https://developers.notion.com/guides/mcp/mcp-supported-tools) now return HTTP 400 `validation_error` for malformed URLs, URLs for a resource other than a session, or full URLs naming another workspace, and `notion-send-message-to-session` returns a conflict error when the session already has a run in progress. Both cases previously returned a generic failure. Valid URLs for missing, inaccessible, or unsupported sessions return HTTP 404 `object_not_found`. Wait for the run to finish with `notion-wait-session` before sending another message.

**September 9, 2026**

### Faster retries and plan-based rate limits

The per-connection rate limit is now enforced over a fixed 60-second window: 600 requests per minute on Business and Enterprise plans, and 180 requests per minute on all other plans. `Retry-After` for this limit never exceeds 60 seconds, down from up to 15 minutes, and per-connection 429 responses now also include the wait as `additional_data.retry_after` in the body. See [Request limits](https://developers.notion.com/reference/request-limits.md).

**September 2, 2026**

### Notion MCP splits keyword search and AI search

[`notion-search`](https://developers.notion.com/guides/mcp/mcp-supported-tools) is now keyword-only. It matches short, specific terms in Notion and no longer searches connected apps like Slack, Google Drive, and Jira. Use it for content search only when `notion-fetch` with the id `self` reports that `current_tool_access.ai_search.status` is not `available`. It remains the tool for user lookup by name or email.

Semantic search moved to a new `notion-ai-search` tool. Use it for every content search when `current_tool_access.ai_search.status` is `available`, including searches that include specific terms. It takes one concise natural-language query and searches sources connected to the workspace, such as Slack, Mail, and Calendar, when they are available to the caller. Using it requires Notion AI; without it, calls return a prompt with a recovery link, and `notion-fetch` with the id `self` reports `ai_search` in `current_tool_access` so clients can route to `notion-search`. `notion-ai-search` does not accept the exact filters, the sort options, or the user lookup that `notion-search` accepts.

Clients that still send the old `content_search_mode` parameter on `notion-search` keep working: `workspace_search` behaves like `notion-search`, and `ai_search` behaves like `notion-ai-search`. The parameter is no longer advertised, so call the tool you want directly.

### Page covers and icons in `notion-fetch` responses

The [`notion-fetch`](https://developers.notion.com/guides/mcp/mcp-supported-tools) MCP tool now returns `cover` and `icon` metadata for pages and database items. Both use the same shapes as the REST API, so clients can inspect the current cover or icon before deciding whether to replace it.

### Rich text in data source queries

The [`notion-query-data-sources`](https://developers.notion.com/guides/mcp/mcp-supported-tools) MCP tool now supports `mode: "rows"` to keep rich text in data source results. This mode preserves mentions and link targets that SQL output can omit.

### Typed databases in the REST API

[Create a database](https://developers.notion.com/reference/create-database.md) now accepts an optional `database_type` of `tasks`, `projects`, or `skills`. Notion builds the database from its canonical schema and metadata for that type, so the result matches a database of that type created in the Notion app. `database_type` can't be combined with `initial_data_source`, and when `title` is omitted the database is named after its type. See [Typed databases](https://developers.notion.com/reference/create-database.md#typed-databases) for the properties each type creates. [Database](https://developers.notion.com/reference/database.md) and [data source](https://developers.notion.com/reference/data-source.md) objects now include a read-only `database_type` field.

**September 1, 2026**

### Free workspace block limits now apply to the REST API

Starting today, the REST API enforces the [existing Free workspace block limit](https://www.notion.com/help/understanding-block-usage) for internal connections and OAuth connections restricted to selected workspaces. This is not a new workspace limit. See [Workspace block limits](https://developers.notion.com/reference/workspace-block-limits.md) for the grace period, HTTP 403 response, and background template behavior.

### Upgrade prompts for Custom Agent tools in Notion MCP

Notion MCP's [Custom Agent tools](https://developers.notion.com/guides/mcp/mcp-supported-tools) — `notion-list-agents`, `notion-search-agents`, and the session tools — now return a prompt with a recovery link when the workspace doesn't have access to Notion AI and Custom Agents. They previously returned a generic permission error with no recovery link. `notion-fetch` with the id `self` also reports these tools as `upgrade_required` with an `upgrade_url`, or as `plan_required` with a `landing_page_url` and `landing_page_action` when Notion routes the user through a plan landing page. Clients can use this status to route around unavailable tools before calling.

Workspaces with a billing restriction, such as an unpaid invoice, are treated separately: the tools return a permission error that asks a workspace owner to manage billing, and `current_tool_access` reports them as `not_enabled` rather than `upgrade_required`.

A connection that lacks the "View sessions and interact with agents" capability does not advertise these tools and must reconnect or re-authorize.

**August 31, 2026**

### Capture ideas and draft content in Notion

Your agent can now capture ideas and draft content in Notion without choosing where the page belongs first. The page starts as a private draft, so you can review it and organize it later.

### Save and reuse your preferred workflows with Notion Skills

When you ask your AI to save a workflow you want to reuse, it can now create a [Notion Skill](https://developers.notion.com/guides/mcp/notion-skills.md) or turn an existing page into one. Skills are reusable instructions stored as Notion pages that you own and can edit.

When you ask for that workflow later, your AI can find the right Skill and read its instructions before starting.

### Find the right page more easily

Your AI can now narrow [Notion searches](https://developers.notion.com/guides/mcp/mcp-supported-tools) by where a page lives, who created or edited it, when it changed, whether the title matches, and the page's status. It can also sort results and look through up to 50 matches.

Search results now show more context, including where a page lives and whether Notion has verified it. This helps your AI choose between similar or conflicting pages before reading the full content.

Every plan includes filters for creator, creation date, and a single page, data source, or teamspace. On Business and Enterprise plans, your AI can also filter by editor, last-edited date, multiple teamspaces, title, or content status, and sort by date.

**August 27, 2026**

### Fetch saved database views in Notion MCP

Notion MCP's [`notion-fetch`](https://developers.notion.com/guides/mcp/mcp-supported-tools) now accepts `view://` URLs to read saved view settings. Tool response text now names `fetch` instead of `view`, without changing page content.

### Custom Agent session tools in Notion MCP

Notion MCP now supports finding and working with Custom Agent sessions. The new tools can query or search sessions, start a session, send a follow-up message, check or wait for its status, stop a run, and list or read session events. See [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools) for the full tool list and examples.

**August 25, 2026**

### Atomic batched content updates in Notion MCP

`notion-update-page` calls that use the `update_content` command now apply every content-changing replacement in the batch or none of them. Previously, when one `old_str` matched no page content and another one in the same call did, the matching replacements were saved and the call returned success — so a batch that removed content in one operation and reinserted it in another could drop that content. These calls now return a [`validation_error`](https://developers.notion.com/reference/errors) naming the `old_str` that wasn't found, and the page is left unchanged. Operations whose `old_str` and `new_str` are identical are ignored without checking for a match. See [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools) for the tool's matching rules.

`old_str` must also be a non-empty string. Empty values were previously ignored, which silently skipped the replacement; they now fail validation on both `notion-update-page` and [Update a page's content as markdown](https://developers.notion.com/reference/update-page-markdown.md).

**August 24, 2026**

### Admin API reference for users and permission groups

The [Admin API](https://developers.notion.com/reference/admin/intro.md) reference now covers [listing workspace users](https://developers.notion.com/reference/admin/list-users.md) and managing workspace permission groups and direct memberships. These endpoints require the new `user:read`, `permission-group:read`, and `permission-group:write` scopes and are available to eligible Enterprise organizations.

**August 20, 2026**

### Notion Agent APIs in public beta

The [Notion Agent APIs](https://developers.notion.com/guides/notion-agent-apis/overview.md) are now in public beta. Use sessions to start a chat with a Custom Agent, stream its reply, submit an action, and page through a session's event history, so you can bring Custom Agents into a Slack bot, an internal tool, or a mobile client. The [quickstart](https://developers.notion.com/guides/notion-agent-apis/quickstart.md) walks through a first request end to end with a personal access token.

The beta also covers managing Custom Agents programmatically: find the agents a token can reach with [Query agents](https://developers.notion.com/reference/notion-agent-apis/query-agents.md), read per-agent usage with [Retrieve agent insights](https://developers.notion.com/reference/notion-agent-apis/retrieve-agent-insights.md), and set credit limits, enable, disable, or delete agents — individually or in an [asynchronous batch](https://developers.notion.com/reference/notion-agent-apis/batch-manage-agent.md).

If you built against the private alpha routes for agents, threads, messages, or chat, see [Upgrading to public beta](https://developers.notion.com/guides/notion-agent-apis/upgrading-to-public-beta.md). The replacements take JSON request bodies instead of query parameters and return sessions and events instead of threads and messages. Migrate off the alpha routes by September 30, 2026.

**August 13, 2026**

### More filters in Notion MCP view tools

The `notion-create-view` and `notion-update-view` tools now apply relation, person, status, created by, last edited by, unique ID, last visited, verification, and place filters. Previously, some calls succeeded but saved a view without the requested filter.

Use a page URL or ID for relation filters and a user ID or `"me"` for person filters. Invalid values now return an error. See [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools) for accepted values, and read the `notion://docs/view-dsl-spec` resource for the full configuration syntax.

Verification filters now round-trip through view responses for both matching (`status`) and non-matching (`does_not_equal`) conditions. Data source queries accept the same conditions.

### Updating the query tool list in Notion MCP

New tool-list responses no longer include `notion-query-database-view`. Use `notion-query-data-sources` with `mode: "view"` for saved views. Clients with a cached tool list can still call `notion-query-database-view`; those calls continue to work and return migration guidance.

The `current_tool_access` map returned by `notion-fetch` with the id `self` no longer has a `query_database_view` entry, since the map describes the tools that a current tool list advertises. See [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools) for the tool list.

### Multi-source SQL on Business plans in Notion MCP

`notion-query-data-sources` SQL queries that span multiple data sources now work on Business plans with Notion AI, which previously required an Enterprise plan. SQL is unlimited on Business and Enterprise plans with Notion AI; other plans keep the metered single-data-source allowance, and saved-view mode stays free on every plan.

### JS SDK updates

`@notionhq/client` [`v5.25.1`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.25.1) fixes the `isFullDataSource` and `isFullDatabase` type guards, which previously accepted partial responses and narrowed them to the full type. Both now require the `title` field, the same structural check the other full-object guards use. `isFullPageOrDataSource` picks up the fix.

[`v5.25.2`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.25.2) adds the `does_not_equal` condition to `verification` property filters in data source and database query request types, alongside the existing `status` condition.

**August 12, 2026**

### `prop()` references in formula property writes

Formula expressions submitted through [Update a data source](https://developers.notion.com/reference/update-a-data-source.md) now store `prop("Property Name")` references exactly as written. Previously, the API accepted some expressions but silently rewrote them — most visibly, a reference to a unique ID property dropped the ID's prefix from computed values, and a `prop()` reference inside an array literal emptied the array. Expressions the API can't store now return a [`validation_error`](https://developers.notion.com/reference/errors) instead. Formulas saved before this fix keep their old stored expression until you resubmit the update.

Formula properties created through the API also now keep their result type, so number formatting options stay available in Notion and other formulas can reference them with `prop()`.

### Readable formula expressions in data source schemas

[Retrieve a data source](https://developers.notion.com/reference/retrieve-a-data-source.md) now returns formula expressions using the same `prop("Property Name")` syntax you write. Expressions that can't be rendered faithfully in this syntax continue to use the internal property reference syntax.

### Admin API reference for agents

The [Admin API](https://developers.notion.com/reference/admin/intro.md) reference now covers the endpoints for managing agents in a workspace: credit usage and limits, permissions, status, creation policy, and workflow metadata.

### Filter properties on page writes

[Create a page](https://developers.notion.com/reference/post-page.md) and [Update page properties](https://developers.notion.com/reference/patch-page.md) now accept the same `filter_properties` query parameter as [Retrieve a page](https://developers.notion.com/reference/retrieve-a-page.md). Pass the IDs of the properties you want, and the write response includes only those properties. This keeps responses small and fast for pages with many properties.

**SDK support**: `@notionhq/client` [`v5.25.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.25.0) adds `filter_properties` to `pages.create()` and `pages.update()`.

**August 10, 2026**

### Reorganizing query tools in Notion MCP

Use `notion-query-data-sources` for both SQL queries and saved database views. To query a saved view, set `mode` to `"view"` and pass the same `view_url`.

Existing `notion-query-database-view` calls continue to work and now include migration guidance. We plan to remove this older tool in a follow-up change.

**August 7, 2026**

### Truncation metadata on `notion-fetch`

The [`notion-fetch`](https://developers.notion.com/guides/mcp/mcp-supported-tools) MCP tool response now includes `truncated`, `unknown_block_ids`, and `unknown_block_count` when a page is large enough that some subtrees could not be loaded. `unknown_block_ids` lists up to 50 omitted subtree root IDs, and `unknown_block_count` reports the total number of omitted subtree roots. Pass a returned ID back to `notion-fetch` to retrieve that subtree directly; treat an `object_not_found` error on retry as a signal that the caller does not have access to the subtree.

**August 5, 2026**

### `unsupported` formula and rollup property values

The API can now return formula and rollup [page property values](https://developers.notion.com/reference/page-property-values.md) and [property item values](https://developers.notion.com/reference/property-item-object.md) with `type` set to `"unsupported"` and an empty `unsupported` object. This happens when a value depends on too many related pages or nested formulas and rollups. The response doesn't include a partial value. Treat the property as unavailable. Rollups still include the `function` field. To make the value available, reduce the number of related pages or simplify the nested formulas and rollups.

### JavaScript SDK 5.24.0

We released [`@notionhq/client` v5.24.0](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.24.0). It adds `client.blocks.meetingNotes.create()` for [creating a meeting note](https://developers.notion.com/reference/create-meeting-note.md), typed `unsupported` formula and rollup values, and `APIErrorCode.InvalidBeta` for handling `invalid_beta` responses.

**August 3, 2026**

### Notion MCP supports MCP protocol version 2026-07-28

The Notion MCP Streamable HTTP endpoint at [`https://mcp.notion.com/mcp`](https://mcp.notion.com/mcp) now supports [MCP protocol version 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). Existing MCP clients that negotiate the earlier 2025-era protocol on the same endpoint continue to work unchanged, so no client updates are required.

**July 27, 2026**

### Clearer per-tool access status

The `current_tool_access` status previously called `limited_free_trial` is now `available_with_limit`. The new name makes clear that a tool is available until the usage limit included with the workspace's plan is reached. This is a naming and description update only; it does not change tool availability or usage limits.

### Fetch documentation resources with the fetch tool

The Notion MCP `fetch` tool now accepts `notion://docs/*` URIs (for example, `notion://docs/enhanced-markdown-spec`) and returns the same content as the MCP resource of the same URI. This gives MCP clients that cannot read MCP resources a way to load the specs referenced in tool descriptions.

**July 17, 2026**

### Per-tool access map in `notion-fetch` `self`

The [`notion-fetch`](https://developers.notion.com/guides/mcp/mcp-supported-tools) MCP tool's `self` response now includes a `current_tool_access` map, so clients can tell before making a call which tools will actually run on the connected workspace's plan and which would only return an upgrade prompt. Each entry's `status` is `available`, `limited_free_trial` (calls succeed via a free or metered trial allowance), `upgrade_required` (the entry also carries an `upgrade_url` into the workspace's upgrade flow), or `not_enabled`. See [Integrating your own MCP client](https://developers.notion.com/guides/mcp/build-mcp-client.md#identify-the-connected-workspace).

**July 15, 2026**

### New identity fields in OAuth token responses

[User objects](https://developers.notion.com/reference/user.md) now include an `email_verified` boolean next to `person.email`, indicating whether Notion has verified that email address. The field appears anywhere person emails do, including the `owner` in [OAuth token responses](https://developers.notion.com/guides/authorization/overview) and [List all users](https://developers.notion.com/reference/get-users.md) results.

Notion MCP token responses now include top-level `user_id`, `workspace_id`, and `email_domain` fields on successful authorization-code exchanges, so MCP clients can associate a connection with a Notion user and workspace without an extra call. See [Integrating your own MCP client](https://developers.notion.com/guides/mcp/build-mcp-client.md#step-6-exchange-authorization-code-for-tokens).

New response fields like these are [backwards-compatible additions](https://developers.notion.com/reference/versioning.md#what-we-consider-backwards-compatible) and appear on every API version. Parse responses leniently: ignore fields you don't recognize rather than rejecting them.

### Notion app links in API responses use the new app domain

As part of Notion's move from `notion.so` to `notion.com`, the links Notion generates for its own records changed in early June 2026: the `url` values returned for [pages](https://developers.notion.com/reference/page.md), [databases](https://developers.notion.com/reference/database.md), and [data sources](https://developers.notion.com/reference/data-source.md), and the `href` values for page and database [mentions](https://developers.notion.com/reference/rich-text.md), now point at the Notion app domain with a page path prefix, `https://app.notion.com/p/{page-id}`, instead of `https://www.notion.so/{page-id}`. Existing `notion.so` links continue to open correctly.

These values are links for people to open in Notion, not stable identifiers: their domain and path format may change again. To reference a record, use its `id` field rather than parsing the URL, and use a page's [`public_url`](https://developers.notion.com/reference/page) to link to its published site. Links authored by users, such as `link.url` in rich text and URL property values, and links to sites published on `notion.site` or custom domains are unchanged.

### Search the trash and query archived pages

[Search](https://developers.notion.com/reference/post-search.md) accepts a new `filter.in_trash` option to list trashed pages and data sources (databases on API versions before `2025-09-03`). [Query a data source](https://developers.notion.com/reference/query-a-data-source.md#archived-pages) accepts a top-level `is_archived` body parameter to return archived pages instead of the default non-archived set.

**SDK support**: `@notionhq/client` [`v5.23.2`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.23.2) adds `filter.in_trash` support to `client.search()`. [`v5.23.1`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.23.1) exports rich text annotation types and fixes pagination helper type compatibility with endpoint methods under `strictNullChecks`.

**July 14, 2026**

### Longer-lived Notion MCP access tokens

Notion MCP access tokens now last about eight hours, up from one hour. Clients
must continue to rely on the token response's `expires_in` value, but the longer
lifetime reduces refresh frequency and makes connections more resilient to
client-side refresh failures.

**July 8, 2026**

We released [`v5.23.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.23.0) of `@notionhq/client`, our SDK for JavaScript and TypeScript. Here's what's new:

### Verify webhook signatures with one call

The new `verifyWebhookSignature()` helper confirms that a [webhook](https://developers.notion.com/reference/webhooks.md) event really came from Notion, so you no longer need to hand-write the HMAC check. Pass the raw request body, the `X-Notion-Signature` header, and your subscription's `verification_token`; the helper compares signatures in constant time and returns `false` instead of throwing on malformed input. It works without configuration in Node.js 18+, Bun, Deno, Cloudflare Workers, Vercel Edge Functions, and browsers. A companion `signWebhookPayload()` generates signatures for testing your handler.

### Read every row in a large data source

A single [data source query](https://developers.notion.com/reference/query-a-data-source.md) returns at most 10,000 results, so plain pagination can silently miss rows. The new `iterateAllDataSourceRows()` and `collectAllDataSourceRows()` helpers page past the limit using the windowing approach from the [Query large data sources](https://developers.notion.com/guides/data-apis/query-large-data-sources.md) guide, de-duplicating rows along the way. Stream rows with the iterator, or collect them into an array when the full result fits in memory.

### Start and poll async page writes

`notion.asyncTasks.retrieve({ task_id })` adds typed support for the [Retrieve an async task](https://developers.notion.com/reference/retrieve-async-task.md) endpoint, and the page create and markdown update methods now accept `allow_async: true`. Together they let you [run large markdown writes asynchronously](https://developers.notion.com/guides/data-apis/working-with-markdown-content.md#running-large-markdown-writes-asynchronously): start the write without holding a request open, then poll until the task succeeds or fails.

### Reliability and fixes

* The client now automatically retries `service_overload` (HTTP 529) responses, respecting the `Retry-After` header as described in [Request limits](https://developers.notion.com/reference/request-limits.md). Thanks to @RyanBillard for contributing this.
* The relevance sort in search parameters now has the correct type, `{ property: "relevance" }`.
* Pagination parameters accept `start_cursor: null`, so you can pass a response's `next_cursor` straight through without a null check.

**July 3, 2026**

### HTML blocks via the API

You can now create [HTML blocks](https://developers.notion.com/reference/block.md#html-blocks) with the API. Upload an `.html` file with the [File Upload API](https://developers.notion.com/reference/file-upload.md) and attach it to an embed block via `embed.file_upload` when [appending block children](https://developers.notion.com/reference/patch-block-children.md), [creating a page](https://developers.notion.com/reference/post-page.md), or [updating a block](https://developers.notion.com/reference/update-a-block.md). The Notion app renders the file's contents interactively in a sandboxed iframe — the same HTML block the app creates with the `/html` command and that agents create through [Notion MCP](https://developers.notion.com/guides/mcp/mcp-supported-tools).

**July 2, 2026**

### Choose an expiration when creating a personal access token

When creating a [personal access token](https://developers.notion.com/guides/connections-and-tokens/personal-access-tokens.md) in the [Developer portal](https://www.notion.so/developers), you can now pick an **Expiration** of 7 days, 30 days, 90 days, 180 days, or 1 year. The default stays at 1 year, matching the previous behavior. The create dialog previews the exact expiration date, and the reveal step shows the same date next to the token value.

The workspace admin view under **Settings & members → Connections** now also surfaces an **Expired** status and filter for PATs whose expiration has passed. Expired tokens stop authenticating and return an `unauthorized` error, and can still be revoked from the admin view or the Developer portal.

**July 1, 2026**

### Icon names and database icons

When setting a native icon, `name` now also accepts the icon picker name, so values like `"token"` and `"star circle"` can set the same Notion icon.

`databases.retrieve` now returns the icon set in the Notion UI, matching the icon surfaced by `dataSources.retrieve`.

**June 29, 2026**

### Async page markdown writes

You can now opt into async responses for large page markdown create and update requests. Set `allow_async: true` when creating a page with `POST /v1/pages` and the `markdown` body parameter, or when updating page content with `PATCH /v1/pages/:page_id/markdown`. Notion returns an `async_task` handle with `status_url` and `poll_after_seconds`, which you can poll until the task succeeds or fails.

Notion MCP also supports async page create and update flows through `allow_async: true` on `notion-create-pages` and `notion-update-page`, plus the `notion-get-async-task` polling tool. See [Working with markdown content](https://developers.notion.com/guides/data-apis/working-with-markdown-content.md#running-large-markdown-writes-asynchronously) for examples.

**June 25, 2026**

### Get workspace and user identity with `notion-fetch`

The [`notion-fetch`](https://developers.notion.com/guides/mcp/mcp-supported-tools) MCP tool now accepts the special id `self`, returning the connected workspace and user identity instead of an entity. The response includes a `self` object with the workspace's ID and name and the authenticated user's ID, name, type, and email, letting MCP clients label a connection after OAuth without the public REST API. See [Integrating your own MCP client](https://developers.notion.com/guides/mcp/build-mcp-client.md#identify-the-connected-workspace).

**June 22, 2026**

### Your AI assistant now has a complete, consistent view of Notion

We've expanded which Notion features are available when using AI assistants like Claude, ChatGPT, or any third-party agent connected to Notion via MCP.

**Expanded access for Business + Notion AI plans**

Teams on a Business plan with Notion AI can now query a single database or view directly from their AI assistant. This previously required Enterprise + Notion AI. Querying across multiple databases in a single query still requires Enterprise + Notion AI.

**Your assistant always knows what's possible**

Previously, if a Notion feature wasn't included in your plan, your AI assistant simply didn't know it existed. This sometimes led to bad outcomes. For example, your assistant might repeatedly try to search for database properties, unaware that the right tool simply wasn't visible to it.

Now your assistant has a complete picture of what Notion can do. If a feature requires a higher plan, it will say so and point you toward an upgrade rather than silently attempting the wrong approach.

### Status option groups

Status property option objects now accept an optional `group` field when creating or updating a database or data source schema. Use `group` to assign a custom status option to `To-do`, `In progress`, or `Complete`. When `group` is omitted on update, existing options keep their current group, and new options use `To-do` when present or the first existing group otherwise.

**June 16, 2026**

### Workspace-level rate limits

The Notion API now applies a rate limit per workspace, in addition to the existing [per-connection limit](https://developers.notion.com/reference/request-limits.md). This limit is shared across all of a workspace's connections and scaled to the workspace's plan, so requests can be rate limited even when a single connection is within the per-connection limit. As with other rate limits, respect the `Retry-After` header on HTTP 429 responses. See [Request limits](https://developers.notion.com/reference/request-limits.md).

**June 10, 2026**

### Bots in people properties and user mentions

Bots that appear as [user objects](https://developers.notion.com/reference/user.md) in API responses can now be assigned to `people` [page property values](https://developers.notion.com/reference/page-property-values.md#people) and referenced in `user` [rich text mentions](https://developers.notion.com/reference/rich-text.md#user-mention-type-object). You can set a `people` property when you [create a page](https://developers.notion.com/reference/post-page.md) or [update page properties](https://developers.notion.com/reference/patch-page.md). Previously these writes returned a `validation_error`, even though the same bots were already returned when reading those fields. Some bots never appear as user objects, including integrations Notion uses internally to power features like database automations and Custom Agents. Assigning one of those still returns a `validation_error`.

**June 8, 2026**

### Unique access tokens per OAuth authorization

New public connections now mint a fresh `access_token` and `refresh_token` for each successful OAuth authorization instead of returning the existing active token. Existing connections keep their previous behavior. Store the token pair from every successful response — including re-authorizations of the same connection — as described in the [Authorization guide](https://developers.notion.com/guides/authorization/overview#step-5-the-connection-stores-the-access_token-and-refresh_token-for-future-requests).

**May 15, 2026**

### Markdown page insertion positions

The [Update page markdown](https://developers.notion.com/reference/update-page-markdown.md) endpoint now supports `insert_content.position`, letting integrations prepend markdown to the start of a page or explicitly append it to the end without rewriting the full page. See [Working with markdown content](https://developers.notion.com/guides/data-apis/working-with-markdown-content.md#insert-and-range-commands) for examples.

**May 12, 2026**

### Developer portal and personal access tokens

The new [Developer portal](https://www.notion.so/developers) is now available as a single place to manage developer tools for Notion, including connections, Workers, and personal access tokens.

[Personal access tokens](https://developers.notion.com/guides/connections-and-tokens/personal-access-tokens.md) (PATs) are user-scoped tokens for scripts, CLI workflows, Workers, and trusted tools that should act with one Notion user's permissions. PATs can be granted Notion API access, Workers access, or both.

Workspace admins can now view and revoke PATs created in their workspace. On supported plans, admins can also configure who may create PATs with Notion API access. Defaults vary by plan: Free workspaces default to workspace owners only, Plus workspaces default to all workspace members, Business workspaces default to workspace owners only, and Enterprise workspaces default to workspace owners and selected groups.

**May 11, 2026**

### Query meeting notes endpoint

The new [Query meeting notes](https://developers.notion.com/reference/query-meeting-notes.md) endpoint (`POST /v1/blocks/meeting_notes/query`) returns AI meeting notes for the integration's user with optional filter, sort, and limit. The `attendees` alias is normalized server-side so filters round-trip cleanly.

### `agent_id` parent type

Pages and blocks parented by an agent now serialize their `parent` as `{ "type": "agent_id", "agent_id": "..." }` instead of being rejected or rewritten. See [Parent object](https://developers.notion.com/reference/parent-object.md) for the full list of parent types.

**SDK support**: `@notionhq/client` [`v5.21.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.21.0) adds typed support for `notion.blocks.meetingNotes.query()` and the `agent_id` parent variant.

**April 22, 2026**

Improvements to pagination reliability for the [Query a data source](https://developers.notion.com/reference/post-database-query.md) endpoint:

* Pagination cursors now embed a session identifier, eliminating intermittent `400 validation_error` ("The start\_cursor provided is invalid") errors that could occur when multiple pagination sessions for the same query overlapped.
* The `start_cursor` parameter now accepts opaque string values in addition to UUIDs. Existing UUID-based cursors continue to work. As documented in our [versioning policy](https://developers.notion.com/reference/versioning.md), cursors should always be treated as opaque — pass `next_cursor` values back as `start_cursor` without parsing or validating their format.

**April 20, 2026**

### Data source and view query pagination limit

The [Query a data source](https://developers.notion.com/reference/query-a-data-source.md), [Create a view query](https://developers.notion.com/reference/create-view-query.md), and [Get view query results](https://developers.notion.com/reference/get-view-query-results.md) endpoints now enforce a maximum pagination depth of 10,000 results per query. When a query matches more rows than this limit, the response includes a new `request_status` field:

```json theme={null}
{
  "request_status": {
    "type": "incomplete",
    "incomplete_reason": "query_result_limit_reached"
  }
}
```

Integrations that polled these endpoints to iterate through all matching rows in a large data source should check for `request_status.type === "incomplete"` and adapt accordingly. The limit improves reliability for all API users by bounding the server-side resources consumed by each query.

If your integration needs to process all pages in a large data source, we recommend:

* Using [data source filters](https://developers.notion.com/reference/filter-data-source-entries.md) or narrowing the [view's filter/sort configuration](https://developers.notion.com/reference/update-a-view.md) to reduce the result set (for example, filter by `last_edited_time` to only fetch recently changed pages).
* Setting up [integration webhooks](https://developers.notion.com/reference/webhooks.md) for incremental sync instead of polling the full data source on a schedule.
* Dividing large data sources into multiple smaller ones.

**SDK support**: `@notionhq/client` [`v5.20.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.20.0) adds typed support for the `request_status` field on affected list responses.

**April 17, 2026**

### Update and delete comment endpoints

The [Update a comment](https://developers.notion.com/reference/update-a-comment.md) (`PATCH /v1/comments/:comment_id`) and [Delete a comment](https://developers.notion.com/reference/delete-a-comment.md) (`DELETE /v1/comments/:comment_id`) endpoints are now generally available. Non-DLP integrations can only modify or delete comments they created.

### Multi-value filters for select, status, and multi\_select properties

[Database](https://developers.notion.com/reference/post-database-query-filter.md) and [data source](https://developers.notion.com/reference/filter-data-source-entries.md) filters now accept an array of values for `equals` / `does_not_equal` on select and status properties, and for `contains` / `does_not_contain` on multi\_select properties, matching the multi-value conditions available in the Notion UI. The same schema is used by [view filters and quick filters](https://developers.notion.com/guides/data-apis/working-with-views.md#quick-filters). Person filters set via the API also now round-trip cleanly on read without extra combinator nesting.

### Notion MCP improvements

* The [`search`](https://developers.notion.com/guides/mcp/mcp) tool no longer drops Slack DMs and private channel results when the connected workspace has the Slack integration enabled.
* The [`fetch`](https://developers.notion.com/guides/mcp/mcp) tool now accepts any first-party Notion domain for the current environment (both `notion.so` and `notion.com`), fixing cases where pasted links fell through as generic webpages.
* Page resources returned by the `fetch` tool now include `is_archived` so agents can tell when a page is in the trash.
* The enhanced Markdown guidance the MCP presents to LLMs now documents `<br>` as the correct way to break lines inside inline code, preventing retry loops when agents write multi-line inline code via `update_page`.
* The Notion MCP OAuth server adds [Client ID Metadata Document (CIMD)](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document) support per [MCP spec 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25), letting clients use an HTTPS URL as their `client_id` instead of going through Dynamic Client Registration.

### Comment markdown formatting clarification

The [Create a comment](https://developers.notion.com/reference/create-a-comment.md) and [Update a comment](https://developers.notion.com/reference/update-a-comment.md) references now explicitly document that the `markdown` body parameter supports inline formatting only — fenced code blocks, headings, lists, tables, and blockquotes do not render as structured blocks in comments.

**SDK support**: `@notionhq/client` [`v5.18.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.18.0) adds typed support for multi-value select, status, and multi\_select filters. [`v5.19.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.19.0) adds `notion.comments.update()` and `notion.comments.delete()`.

**April 7, 2026**

### Markdown body parameter for comments

The [Create comment](https://developers.notion.com/reference/create-a-comment.md) endpoint now accepts an optional `markdown` string body parameter as an alternative to `rich_text`. Exactly one of `rich_text` or `markdown` must be provided. See the [endpoint reference](https://developers.notion.com/reference/create-a-comment.md#comment-body-format) for supported formatting and usage details.

**SDK support**: `@notionhq/client` [`v5.17.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.17.0) includes typed support for the `markdown` comment body parameter.

**April 2, 2026**

### What's new

The [Developer Terms](https://www.notion.so/notion/Developer-Terms-ba4131408d0844e08330da2cbb225c20) have been updated with clarifications to scope, revisions to the Feedback provision, and other minor revisions.

**March 30, 2026**

### Heading 4 block type

[`heading_4`](https://developers.notion.com/reference/block#headings) is now a supported block type. You can create, read, and update heading 4 blocks through the [Append block children](https://developers.notion.com/reference/patch-block-children.md), [Retrieve a block](https://developers.notion.com/reference/retrieve-a-block.md), and [Update a block](https://developers.notion.com/reference/update-a-block.md) endpoints, matching the existing `heading_1`, `heading_2`, and `heading_3` block types.

### Tab item icons

[Paragraph blocks](https://developers.notion.com/reference/block.md#paragraph) that are direct children of [tab blocks](https://developers.notion.com/reference/block.md#tab) now support an optional [`icon`](https://developers.notion.com/reference/emoji-and-icon) field. You can set icons on tab items when creating tabs via [Append block children](https://developers.notion.com/reference/patch-block-children.md) or [Create a page](https://developers.notion.com/reference/post-page.md), and update them via [Update a block](https://developers.notion.com/reference/update-a-block.md). Icons on paragraphs that are not tab items are rejected with a validation error.

### "me" relative filter for people properties

[People filter conditions](https://developers.notion.com/reference/filter-data-source-entries.md#people) now accept `"me"` as a value for `contains` and `does_not_contain`, in addition to user UUIDs. For [public integrations](https://developers.notion.com/guides/connections-and-tokens/overview#connection-types), `"me"` resolves to the user who authorized the connection. For [internal integrations](https://developers.notion.com/guides/connections-and-tokens/overview#connection-types), `"me"` does not resolve to a user — a `contains: "me"` filter will return no results and a `does_not_contain: "me"` filter will match all entries. Works across [database queries](https://developers.notion.com/reference/post-database-query-filter.md#people), [data source queries](https://developers.notion.com/reference/filter-data-source-entries.md#people), [view filters, and quick filters](https://developers.notion.com/guides/data-apis/working-with-views.md#quick-filters).

### Relative date filter values

Date filter conditions that accept an [ISO 8601 date](https://en.wikipedia.org/wiki/ISO_8601) string (`equals`, `before`, `after`, `on_or_before`, `on_or_after`) now also accept the following relative date values: `"today"`, `"tomorrow"`, `"yesterday"`, `"one_week_ago"`, `"one_week_from_now"`, `"one_month_ago"`, `"one_month_from_now"`. These are resolved at query time relative to the current date. See the [date filter reference](https://developers.notion.com/reference/filter-data-source-entries.md#date) for details.

### View API fixes

Several fixes to the [views API](https://developers.notion.com/guides/data-apis/working-with-views.md):

* **Percent-encoded property IDs**: Property IDs returned by the API (e.g. `%7DUlu`) are now correctly resolved when used in view filters, sorts, group-by, and other property references.
* **`width: 0` rejected**: Column widths must now be at least `1`. A width of `0` was previously accepted but had no effect.
* **Partial `properties` list**: Specifying a subset of properties in a view now correctly hides unlisted properties instead of showing all properties.

**SDK support**: `@notionhq/client` [`v5.16.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.16.0) includes typed support for heading 4, tab item icons, and the `"me"` person filter value.

**March 25, 2026**

### Tab block support

[Tab blocks](https://developers.notion.com/reference/block.md#tab) are now a supported block type in the API. Use tabs to organize content into labeled sections within a page.

* **Read**: [Retrieve a block](https://developers.notion.com/reference/retrieve-a-block.md) and [Retrieve block children](https://developers.notion.com/reference/get-block-children.md) return tab blocks with `type: "tab"` and an empty `tab: {}` object. Each tab within the container is a [paragraph](https://developers.notion.com/reference/block.md#paragraph) block — the `rich_text` is the tab label, the `icon` is the tab icon, and the `children` contain the tab's content.
* **Create**: [Append block children](https://developers.notion.com/reference/patch-block-children.md) accepts `type: "tab"` blocks. Each tab is a paragraph block with nested children and an optional `icon`. Only paragraph blocks can be direct children of a tab block.

### Writable verification property

The [`verification`](https://developers.notion.com/reference/page-property-values#verification) property on wiki database pages can now be set and updated via the [Create page](https://developers.notion.com/reference/post-page.md) and [Update page](https://developers.notion.com/reference/patch-page.md) endpoints. Set `state` to `"verified"` or `"unverified"`, with an optional `date` object for expiration. The `verified_by` field is automatically set to the acting integration and cannot be overridden.

### Native icons and custom emoji listing

Two icon-related improvements:

* **Native Notion icons**: A new `type: "icon"` variant is available on all [`icon`](https://developers.notion.com/reference/emoji-and-icon#icon) fields (pages, databases, callout blocks). Specify an icon by `name` and optional `color` (defaults to `"gray"`). Previously, native icons were returned as `type: "external"` with SVG URLs — they are now returned in the structured `icon` format.
* **Custom emoji listing**: A new [List custom emojis](https://developers.notion.com/reference/list-custom-emojis.md) endpoint (`GET /v1/custom_emojis`) retrieves workspace custom emojis with cursor pagination and an optional `name` filter for exact-match lookups.

**SDK support**: `@notionhq/client` [`v5.15.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.15.0) adds `notion.customEmojis.list()` and typed support for tab blocks, verification writes, and native icons.

**March 19, 2026**

### Views API

We've launched the [`/v1/views` API](https://developers.notion.com/guides/data-apis/working-with-views). Eight new endpoints let integrations programmatically manage database views — the same view presets that users create in the Notion UI:

* [Create](https://developers.notion.com/reference/create-view.md), [retrieve](https://developers.notion.com/reference/retrieve-a-view.md), [update](https://developers.notion.com/reference/update-a-view.md), and [delete](https://developers.notion.com/reference/delete-view.md) views on any database.
* [List views](https://developers.notion.com/reference/list-views.md) for a database or across the workspace by data source.
* [Query a view](https://developers.notion.com/reference/create-view-query.md) to fetch pages using the view's saved filter and sort configuration, with [pagination](https://developers.notion.com/reference/get-view-query-results.md) support.

[Supported view types](https://developers.notion.com/guides/data-apis/working-with-views.md#view-configuration) include table, board, calendar, timeline, gallery, list, form, chart, map, and dashboard. Views can be configured with filters, sorts, [quick filters](https://developers.notion.com/guides/data-apis/working-with-views.md#quick-filters), and type-specific layout settings like grouping, cover images, subtasks, and chart options.

Dashboard views support a full grid layout with [widget placement](https://developers.notion.com/guides/data-apis/working-with-views.md#widget-placement) — add, position, and remove widget views within rows.

Three new [webhook events](https://developers.notion.com/reference/webhooks/view-created.md) (`view.created`, `view.updated`, `view.deleted`) are available on API version `2025-09-03` and later.

**SDK support**: `@notionhq/client` [`v5.14.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.14.0) adds `notion.views.*` and `notion.views.queries.*` methods.

### Status property support

You can now [create and update status properties](https://developers.notion.com/reference/property-object.md#status) through the Notion API and [Notion MCP](https://developers.notion.com/guides/mcp/mcp.md). Previously, status properties were read-only — they could be queried but not created or modified via the API.

* **Create**: pass `{ status: {} }` in a [Create database](https://developers.notion.com/reference/create-database.md) or [Create data source](https://developers.notion.com/reference/create-a-data-source.md) request to add a status property with default options (Not started, In progress, Done). Custom initial options are also supported.
* **Update**: add new options to an existing status property via [Update data source](https://developers.notion.com/reference/update-a-data-source.md), following the same pattern as select and multi\_select.
* **MCP**: the `notion-create-database` and `notion-update-data-source` tools now support the `STATUS` column type in their schema definitions.

**March 11, 2026**

### New API version: `2026-03-11`

We've released **Notion API version `2026-03-11`** with three breaking changes that simplify and modernize the API surface:

* **`after` replaced by `position`**: The [Append block children](https://developers.notion.com/reference/patch-block-children.md) endpoint now uses a `position` object instead of a flat `after` string parameter, enabling more flexible block placement (including `start` and `end` positioning).
* **`archived` replaced by `in_trash`**: All endpoints now use `in_trash` instead of `archived` in both request parameters and response bodies. The `archived` field was [deprecated in April 2024](https://developers.notion.com/page/changelog.md#changes-for-april-2024) and is now fully removed in this version.
* **`transcription` renamed to `meeting_notes`**: The `transcription` block type has been renamed to `meeting_notes` across all block endpoints.

Most integrations only need simple find-and-replace updates. See the [upgrade guide](https://developers.notion.com/guides/get-started/upgrade-guide-2026-03-11.md) for step-by-step instructions.

**SDK support**: `@notionhq/client` [`v5.12.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.12.0) adds support for `2026-03-11`. Upgrade the SDK and set `notionVersion: "2026-03-11"` to opt in.

### Notion MCP: new view tools

Two new tools are available in [Notion MCP](https://developers.notion.com/guides/mcp/mcp.md):

* **`notion-create-view`** — Create new database views with filters, sorts, grouping, display properties, and layout-specific settings (calendar, timeline, etc.).
* **`notion-update-view`** — Update an existing view's configuration. Accepts `view://` URIs, Notion URLs with `?v=`, or bare UUIDs.

See [Supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools) for details and example prompts.

### Markdown content API improvements

The [Update page markdown](https://developers.notion.com/reference/update-page-markdown.md) endpoint now supports two additional command types:

* **`update_content`** — Make targeted edits with an array of search-and-replace operations (`old_str` / `new_str`). Recommended for precise, multi-site edits.
* **`replace_content`** — Replace the entire page content with new markdown in a single operation.

We recommend `update_content` and `replace_content` over the older `insert_content` and `replace_content_range` commands. See [Working with markdown content](https://developers.notion.com/guides/data-apis/working-with-markdown-content.md) for usage examples.

### Template timezone parameter

The [Create page](https://developers.notion.com/reference/post-page.md) and [Update page](https://developers.notion.com/reference/patch-page.md) endpoints now accept an optional `timezone` field inside the `template` parameter. This controls how template variables like `@now` and `@today` resolve — for example, `"America/New_York"` ensures dates reflect Eastern Time instead of defaulting to UTC. See the [Creating pages from templates](https://developers.notion.com/guides/data-apis/creating-pages-from-templates.md) guide for details.

**March 2, 2026**

* The [`GET /v1/pages/:page_id/markdown`](https://developers.notion.com/reference/retrieve-page-markdown) endpoint is now available to **internal integrations** (workspace-level bots), in addition to public integrations.
* Released [`v5.11.1`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.11.1) of our TS/JS SDK. `UnsupportedBlockObjectResponse` now includes a `block_type` string field indicating the underlying block type.

**February 26, 2026**

We released [`v5.10.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.10.0) and [`v5.11.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.11.0) of our SDK for JavaScript and TypeScript. Here's what's new in the Notion API:

### Markdown content API

Three new endpoints let you create, read, and update page content using [enhanced markdown](https://developers.notion.com/guides/data-apis/enhanced-markdown.md) instead of the block-based API:

* [`POST /v1/pages`](https://developers.notion.com/reference/post-page) now accepts a `markdown` parameter as an alternative to `children`.
* [`GET /v1/pages/:page_id/markdown`](https://developers.notion.com/reference/retrieve-page-markdown) retrieves a page's full content as enhanced markdown.
* [`PATCH /v1/pages/:page_id/markdown`](https://developers.notion.com/reference/update-page-markdown) inserts or replaces content using enhanced markdown with ellipsis-based selections.

See [Working with markdown content](https://developers.notion.com/guides/data-apis/working-with-markdown-content.md) and the [Enhanced markdown format reference](https://developers.notion.com/guides/data-apis/enhanced-markdown.md) for details.

### AI meeting notes

* The `GET /v1/pages/:page_id/markdown` endpoint supports an `include_transcript` query parameter to include full meeting note transcripts in the response.
* Added support for the [`transcription` block type](https://developers.notion.com/reference/block#transcription), enabling integrations to read AI meeting notes metadata — including title, status, calendar event details, and pointers to summary, notes, and transcript content blocks.

### SDK improvements

* **Automatic retry with exponential backoff** — the SDK now retries failed requests automatically with configurable backoff ([v5.10.0](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.10.0)).
* **Markdown endpoint methods** — `pages.retrieveMarkdown()` and `pages.updateMarkdown()` ([v5.11.0](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.11.0)).

### Notion MCP improvements

Highlighting recent changes to [Notion MCP](https://developers.notion.com/docs/mcp.md):

* Create and fetch **comments on blocks**, not just pages.
* View **Notion Sites** pages via the fetch tool.
* Fetch AI **meeting transcripts** and query meeting notes efficiently with the new `notion-query-meeting-notes` tool.
* Fetch an **individual data source** by ID or URL within a database.
* **\~91% context token reduction** in `notion-create-database` and `notion-update-data-source` tools by switching to SQL DDL-based schemas.
* Added `update_verification` command to the `notion-update-page` tool.
* Flattened `notion-update-page` tool parameters and fixed schema issues for improved compatibility with MCP clients.
* **Enterprise governance**: audit logging for MCP tool usage and admin tool allowlisting.

We recommend reconnecting Notion MCP in your third-party AI assistants to ensure you have the most up-to-date tools and resources.

**January 15, 2026**

We [released `v5.7.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.7.0) of our SDK for JavaScript and TypeScript. Since the last changelog entry, we've added the following fixes and improvements to the Notion API:

* Introduce [Move page](https://developers.notion.com/reference/move-page.md) API to change the `parent` of an existing page.
* TS/JS example projects extracted to a new open-source project: [`notion-cookbook`](https://github.com/makenotion/notion-cookbook/tree/main/examples).
* Add support for [customizing the `position` of a new page](https://developers.notion.com/reference/post-page#choosing-a-parent) within the parent page.
* New APIs to power the flow described in our [Creating pages from templates](https://developers.notion.com/guides/data-apis/creating-pages-from-templates.md) guide:
  * Introduce [List data source templates](https://developers.notion.com/reference/list-data-source-templates.md) endpoint.
  * Introduce [`template` parameter](https://developers.notion.com/reference/post-page#setting-up-page-content) to Create Page API.
  * Introduce [`template`](https://developers.notion.com/reference/patch-page#applying-a-page-template) and [`erase_content` parameters](https://developers.notion.com/reference/patch-page#erasing-content-from-a-page) to Update Page API.

Highlighting recent LLM-facing changes to [Notion MCP](https://developers.notion.com/docs/mcp.md), our remote Model Context Protocol (MCP) server for AI assistants:

* Released `notion-query-data-sources` tool to Enterprise Notion workspaces with access to Notion AI.
* Tool consolidation: `notion-get-user` has been removed & its functionality has been rolled into `notion-get-users`.
* Fixed a bug causing child content to be deleted by the `notion-update-page` tool when using `replace_content` and `replace_content_range` modes.
* Removed Notion-flavored Markdown specification from `notion-create-pages` tool to conserve context tokens, since it exists behind a dedicated MCP Resource as well.

We recommend reconnecting Notion MCP in your third-party AI assistants to ensure you have the most up-to-date tools and resources.

**September 13, 2025**

We [released `v5.1.0`](https://github.com/makenotion/notion-sdk-js/releases/tag/v5.1.0) of `@notionhq/client`, our SDK for JavaScript and TypeScript. This includes the following fixes and improvements:

* Add support for `is_locked` boolean parameter on update page and database APIs (to update whether a page is locked in the Notion app UI)
* `dataSource.update`: add support for changing a data source's `parent` database
* Remove `page_id` as a possible `parent` for `CreateDataSourceBodyParameters`
* Add `request_id` to Client log lines

As noted in the [library's README](https://github.com/makenotion/notion-sdk-js?tab=readme-ov-file#requirements-and-compatibility), v5 and above of the SDK isn't compatible with API versions older than `2025-09-03`. See the [upgrade guide](https://developers.notion.com/guides/get-started/upgrade-guide-2025-09-03.md) to learn more.

**August 26, 2025**

### Important API update coming September 3rd

We're introducing multi-source databases to Notion! Our new API version `2025-09-03` separates "**databases**" (containers) from "**data sources**" (tables), unlocking powerful new organizational capabilities.

### What you need to know:

* Current integrations continue working with single-source databases
* Update to the new API version to support multi-source databases
* We're introducing the concept of API versioning to [integration webhooks](https://developers.notion.com/reference/webhooks.md) as well

Start upgrading your integrations now to ensure a smooth transition when users begin creating additional data sources starting from September 3rd.

**Full details and migration guide**: [Upgrading to 2025-09-03](https://developers.notion.com/guides/get-started/upgrade-guide-2025-09-03.md)

**General information about API versioning**: [Versioning](https://developers.notion.com/reference/versioning.md)

**December 20, 2024**

### What's new

* Revised **Section 1.1** to refine the scope of application of the [Developer Terms](https://www.notion.so/Developer-Terms-ba4131408d0844e08330da2cbb225c20).
* Revised **Section 3.1** to clarify prohibited uses of the API and created a new **Section 3.2** for formatting purposes

**September 11, 2024**

### What's new

We are excited to announce an update to our Notion Public API token format.

Starting September 25, 2024, newly generated Public API tokens will automatically use the **`ntn_`** prefix instead of the\*\*`secret_`\*\* prefix.

### Why the change?

This change is part of our ongoing efforts to improve the security of our API. By introducing the **`ntn_`** prefix, we aim to:

* Enhance compatibility with secret scanners and other security tools, making it easier to identify and manage Notion API tokens.
* Provide a clearer distinction between Notion API tokens and other types of secrets, reducing the risk of misconfiguration and improving overall security.

### What do you need to do?

* New Integrations: For any new integrations, the tokens will be automatically generated with the **`ntn_`** prefix. Simply generate your tokens as usual through the Notion API settings page.
* Existing Tokens: All existing tokens with the secret\_ prefix will continue to work without any changes. There is no immediate need to update your existing integrations.
* Token Format: We strongly advise against using regular expressions (regex) to identify or validate Notion Public API tokens. The token format may change over time, and relying on regex patterns could lead to false positives or negatives. Instead, treat the token as an opaque string and use it as provided.
* Best Practices: To handle Notion API tokens securely:
  * Store tokens securely using appropriate encryption methods.
  * Use Notion's official SDKs or libraries when available, as they handle token management correctly.
  * Validate tokens by making authenticated requests to Notion's API rather than parsing the token itself.

### Questions or concerns?

If you have any questions or need assistance with this transition, please feel free to reach out to our support team or visit our docs.

**September 9, 2024**

### What's new

Revised **Section 3.1** of the [Developer Terms](https://www.notion.so/Developer-Terms-ba4131408d0844e08330da2cbb225c20) to include additional security and data use restrictions.

**Changes for April 2024**

### What's new

* Added: New property `in_trash` to indicate whether a page/block/database has been deleted or placed in "Trash".
* `in_trash` is the preferred field going forward. The `archived` property is a deprecated alias for `in_trash` and may be removed in a future API version. New integrations should use `in_trash` exclusively.

**Changes for November 27 - December 10, 2023**

### What's new

* We added support for reading and writing names to `file` blocks in the public API. Read more here.
* We fixed the types in the SDK to support appending `table` and `column` blocks as children of `toggle` blocks.
* We updated the emoji and timezones available in the SDK.
* We added support for `australian_dollar` in the `format` field of number database properties.

**September 8 - September 21, 2023**

### What's new

* The [Examples](https://developers.notion.com/page/examples.md) page was updated with all our most recent demo code. We've organized these sample integrations by level of experience with the Public API to help developers who are newer to the Public API find introductory code more easily.
* A note was added to all API endpoint documentation directing developers to review the [Status codes](https://developers.notion.com/reference/status-codes.md#error-codes) page for a complete list of error codes that can be returned by API requests.
* A clarification was added to the [Request limits](https://developers.notion.com/reference/request-limits.md) page and [Append block children endpoint](https://developers.notion.com/reference/patch-block-children.md) documentation to indicate the current limit for appending a list of block children per API request. Up to 100 block children can be appended at a time.

**September 6 - September 7, 2023**

### What's new

* The [updates](https://developers.notion.com/page/changelog.md) related to the [Formulas 2.0 launch](https://twitter.com/NotionHQ/status/1699828805408550971?s=20) are now live in the Public API. These changes will not impact most developers using the Public API; however, please note that the formatting of [`formula.expression`](https://developers.notion.com/reference/property-object#formula), which is returned when [retrieving a database](https://developers.notion.com/reference/retrieve-a-database.md) with a [Formula property](https://developers.notion.com/reference/property-object.md#formula), has changed. See Notion's Help Center articles for more information on the Formula 2.0 changes:
  * [Formulas 2.0: How to use Notion's new and improved formulas with your existing setups](https://www.notion.so/help/guides/new-formulas-whats-changed)
  * [How to write Notion formulas that extend the capabilities of your databases](https://www.notion.so/help/guides/write-formulas-that-extend-capabilities-of-databases)
* The example for the [Formula database property](https://developers.notion.com/reference/property-object.md#formula) was updated to align with the new Formula 2.0 launch.
* [New sample code](https://github.com/makenotion/notion-cookbook/tree/main/examples/intro-to-notion-api) was added to the [Notion SDK for JavaScript's `examples`](https://github.com/makenotion/notion-cookbook/tree/main/examples) directory. This new example demonstrates how to use the Public API with basic and intermediate levels of difficulty.

> [!NOTE]
>
> **Looking for older updates?**
>
> Changelog entries from before September 2023 are now kept in a separate page: [Historical changelog](https://developers.notion.com/guides/resources/historical-changelog.md).
