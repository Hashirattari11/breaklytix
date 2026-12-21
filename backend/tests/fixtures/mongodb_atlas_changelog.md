> This page location: /docs.md > /docs/development.md > /docs/atlas/release-notes.md

> For the complete MongoDB documentation index, see www.mongodb.com/docs/llms.txt

# Atlas Changelog

## 2026 Releases

### December 2026

- General Availability: Introduces the [MongoDB integration for MLflow](https://www.mongodb.com/docs/atlas/ai-integrations/mlflow.md#std-label-mlflow-get-started), which lets you store your MLflow experiments, runs, traces, model registry data, and prompts in MongoDB instead of SQL databases.

- Atlas Infinite: Adds a 99.995% uptime SLA and standard MongoDB support during Public Preview. The SLA applies to clusters that meet its eligibility requirements. To learn more, see [MongoDB Atlas Infinite Public Preview Considerations](https://www.mongodb.com/docs/atlas/infinite/atlas-infinite-preview-considerations.md#std-label-atlas-infinite-public-preview) and the [MongoDB Atlas Service Level Agreement.](https://www.mongodb.com/legal/sla/cloud/atlas-database/)

- Increases the default limit of database users per project from 100 to 500. To learn more, see [Atlas Service Limits.](https://www.mongodb.com/docs/atlas/reference/atlas-limits.md#std-label-atlas-limits)

### November 2026

- Public Preview: Adds MongoDB Search and MongoDB Vector Search support to Atlas Infinite clusters. Atlas adds Search Nodes automatically when the co-located MongoDB Search and MongoDB Vector Search indexes exceed 8 GB, and you can remove them only after you drop all search indexes. To learn more, see [Workload Isolation on Atlas Infinite clusters.](https://www.mongodb.com/docs/atlas/cluster-config/multi-cloud-distribution.md#std-label-atlas-infinite-workload-isolation)

- Adds the `Encryption at Rest configuration update stalled` alert, which notifies you when an encryption at rest configuration change remains pending beyond a configurable threshold. To learn more, see [Encryption at Rest Alerts.](https://www.mongodb.com/docs/atlas/reference/alert-conditions.md#std-label-alert-conditions-encryption-at-rest)

- Lets you switch customer-managed key providers or encryption keys through the Atlas UI or Atlas Administration API while keeping [Encryption at Rest](https://www.mongodb.com/docs/atlas/security-kms-encryption.md#std-label-security-kms-encryption) enabled.

- Updates the shard-count threshold for [Atlas-Managed Config Servers](https://www.mongodb.com/docs/atlas/cluster-additional-settings.md#std-label-config-server-management) from five to 10. Atlas now uses an embedded config server for sharded clusters with up to 10 shards and transitions to a dedicated config server when the shard count exceeds 10.

- Adds support for [config server type transitions](https://www.mongodb.com/docs/atlas/transition-to-dedicated-config-servers.md#std-label-transition-to-dedicated-config-servers) in sharded clusters with unsharded time series collections on MongoDB 8.0.10 or later.

- Adds [Sharding Recommendations](https://www.mongodb.com/docs/atlas/sharding-advisor.md#std-label-sharding-advisor) to Sharding Insights, which provide guidance on when to shard a cluster and how to optimize your shard key.

- Adds support for integrating MongoDB with [Google ADK](https://www.mongodb.com/docs/atlas/ai-integrations/google-adk.md#std-label-google-adk), which provides MongoDB-backed search tools, persistent sessions, and long-term memory for Python agents.

- Introduces the [Vercel AI SDK](https://www.mongodb.com/docs/atlas/ai-integrations/vercel-ai.md#std-label-vercel-ai) integration for TypeScript, which adds persistent memory to the AI agents and conversational applications you build, stored in MongoDB.

- Improves common password detection for new Atlas passwords. Passwords that contain product-related terms, such as `mongopassword`, are now rejected. See [password requirements.](https://www.mongodb.com/docs/atlas/reference/faq/access.md#std-label-atlas-faq-access)

- Introduces the [Strands Harness SDK Integration](https://www.mongodb.com/docs/atlas/ai-integrations/strands.md#std-label-strands), which gives AI agents persistent memory and session continuity. The integration stores agent sessions in MongoDB and uses MongoDB Vector Search to recall past interactions, so agents can resume complex tasks without losing context.

- Adds support for [multi-cloud](https://www.mongodb.com/docs/atlas/cluster-config/multi-cloud-distribution.md#std-label-deploy-across-multiple-cloud-providers) Gen2 Dedicated clusters that span AWS (Amazon Web Services) and Google Cloud, giving you better price-performance and higher availability.

- Adds support for [adaptive capacity](https://www.mongodb.com/docs/atlas/reference/google-gcp.md#std-label-google-gcp-adaptive-capacity) for both Gen1 and Gen2 clusters in Google Cloud. When the preferred instance type is temporarily out of capacity, Atlas attempts to provision an alternative instance type when capacity is available, or to move your existing cluster to one, to help keep your clusters available.

- General Availability: Introduces configurable [private endpoint connection strings](https://www.mongodb.com/docs/atlas/security-private-endpoint.md#std-label-private-endpoint-connection-strings-resource) for Atlas clusters. After you opt in your project, you can use multiple private endpoints across regions, helping your applications stay reachable through regional changes and failover.

### October 2026

- Adds user settings to the Atlas UI Data Explorer. You can now configure the time zone for date display, read-only mode, the default `maxTimeMS` for queries, and the display format for legacy UUID values. Your settings persist across all of your Data Explorer sessions. To learn more, see [Atlas UI User Settings.](https://www.mongodb.com/docs/atlas/atlas-ui.md#std-label-data-explorer-settings)

- Adds invited federated users directly to your organization as active members when you use SAML federation and their email domain matches a verified domain in your identity provider configuration, so they no longer need to accept an invitation. To learn more, see [Inviting Federated Users.](https://www.mongodb.com/docs/atlas/invitations.md#std-label-inviting-federated-users)

- Adds the [MongoDB session store adapter](https://www.mongodb.com/docs/atlas/ai-integrations/claude-agent-sdk.md#std-label-claude-agent-sdk) for the Claude Agent SDK, which persists agent session transcripts in MongoDB and lets you resume sessions across processes and hosts.

- Adds support for [OAuth 2.0](https://oauth.net/2/) authentication when you export metrics to [OpenTelemetry](https://www.mongodb.com/docs/atlas/tutorial/otel-integration.md#std-label-otel-integration), so you can use short-lived credentials instead of long-lived static headers.

### September 2026

- Public Preview: Releases Atlas Infinite, an Atlas database edition that separates compute from storage into independent layers. To learn more, see [MongoDB Atlas Infinite: Overview.](https://www.mongodb.com/docs/atlas/infinite/atlas-infinite-landing.md#std-label-atlas-infinite-edition)

- General Availability: Adds [Intelligent Workload Management](https://www.mongodb.com/docs/atlas/intelligent-workload-management.md#std-label-intelligent-workload-management), which protects cluster availability during overload by queuing operations, prioritizing critical work, and shedding excess operations as a last resort. To adjust the protections that apply to your cluster, see [Configure Load Shedding.](https://www.mongodb.com/docs/atlas/intelligent-workload-management.md#std-label-configure-iwm)

- General Availability: Adds support for connecting [Atlas SQL](https://www.mongodb.com/docs/sql-interface/) directly to a Dedicated cluster, so you can use the SQL interface without configuring Atlas Data Federation.

- Adds support for streaming [Activity Feed events](https://www.mongodb.com/docs/atlas/export-events.md#std-label-export-events) to external tools. You can export events from the Project Activity Feed to AWS (Amazon Web Services) S3 (Simple Storage Service), Azure Blob Storage, Datadog, Google Cloud Storage, Splunk, or any OpenTelemetry-compatible destination, and events from the Organization Activity Feed to OpenTelemetry-compatible destinations.

- Adds support for write operations in [Query Shape Insights](https://www.mongodb.com/docs/atlas/query-shape-insights.md#std-label-query-shape-insights), which previously covered only `find` and `aggregate` commands. You can now diagnose the performance of `update`, `insert`, and `delete` commands.

- Improves throughput for operations that require an optimized initial sync on AWS (Amazon Web Services), such as adding or replacing nodes, adding regions, and creating or rebuilding shards. To learn more, see [Enable or Disable Fast Disk Pre-Warming.](https://www.mongodb.com/docs/atlas/cluster-additional-settings.md#std-label-disk-pre-warming)

- General Availability: Adds Gen2 support for `M30+` Dedicated clusters on Google Cloud, allowing you to scale disk storage capacity and storage performance (IOPS (Input/Output Operations per Second) and throughput) independently for improved cost optimization. To learn more, see [Gen2 Dedicated clusters.](https://www.mongodb.com/docs/atlas/manage-clusters.md#std-label-gen2-clusters)

- Allows you to sign in to Atlas from MongoDB Compass and approve delegated access, so the [intelligent assistant](https://www.mongodb.com/docs/compass/current/query-with-natural-language/compass-ai-assistant.md#std-label-compass-ai-assistant) can use your existing Atlas permissions to inspect Atlas metadata and provide targeted troubleshooting when a MongoDB Compass connection fails.

- Adds a [Shell Syntax Mode](https://www.mongodb.com/docs/atlas/atlas-ui/documents.md#std-label-atlas-ui-insert-documents) for inserting and editing documents in the Atlas UI and MongoDB Compass, so you can use consistent MongoDB shell syntax with unquoted field names and type constructors such as `ObjectId()` and `ISODate()` instead of switching between shell and EJSON syntax.

- Removes the option to enable the BI Connector for new and existing clusters ahead of its end of life. To query your data with SQL, use [Atlas SQL](https://www.mongodb.com/docs/sql-interface/) instead.

- Publishes the [end-of-life plan](https://www.mongodb.com/docs/atlas/push-logs.md#std-label-pble-eol) for [Push-Based Log Export](https://www.mongodb.com/docs/atlas/push-logs.md#std-label-mongodb-logs-push), which reaches end of life on February 4, 2027 and stops accepting new configurations on October 30, 2026. To migrate to external log sinks, see [Export Logs to AWS (Amazon Web Services) S3 (Simple Storage Service) Buckets.](https://www.mongodb.com/docs/atlas/export-logs-external-sinks.md#std-label-export-logs-external-sinks)

- Improves the metrics experience in the Atlas UI with a uniform interface and consistent controls for metrics charts across all dedicated cluster architectures, so you can correlate metrics with events and alerts when you monitor your deployment. To learn more, see [cluster metrics.](https://www.mongodb.com/docs/atlas/review-all-cluster-metrics.md#std-label-review-all-cluster-metrics)

- General Availability: Adds support for Voyage AI embedding and reranking inference in the Europe Geography, so you can keep inference traffic within the EU for data residency. To learn more, see [Voyage AI Geographies.](https://www.mongodb.com/docs/voyageai/geographies/)

- Enables you to use [LDAP authorization](https://www.mongodb.com/docs/atlas/security-ldaps.md#std-label-security-ldaps) alongside other external authentication mechanisms, including AWS (Amazon Web Services) IAM, X.509, and OIDC, so you can combine authentication mechanisms in a single deployment.

### August 2026

- General Availability: Adds a [FOCUS Cost and Usage Report](https://www.mongodb.com/docs/atlas/billing/focus-report.md#std-label-focus-report-overview) that presents your billing cost and usage data in the industry-standard FinOps Open Cost and Usage Specification (FOCUS) 1.3 format, so you can reconcile and integrate your billing data with FinOps and cross-vendor cost-management tools.

- Allows you to manage indexes in [Data Explorer](https://www.mongodb.com/docs/atlas/atlas-ui/indexes.md#std-label-atlas-ui-indexes) when you have the [Project Index Manager role](https://www.mongodb.com/docs/atlas/reference/user-roles.md#std-label-project-roles) combined with the Project Data Access Read Only or Project Data Access Read/Write role, so you can grant granular access to index controls without granting access to data.

- Updates the default number of [cross-region network permissions](https://www.mongodb.com/docs/atlas/reference/faq/networking.md#std-label-faq-cross-region) for new projects from 40 to 100. Existing projects are unchanged.

- Adds alerts that notify you when your cluster is impacted by [connection rate limits](https://www.mongodb.com/docs/atlas/reference/atlas-limits.md#std-label-connection-rate-limits), so you can identify when your clients are offering more new connections than your cluster can process and act before connections are dropped.

### July 2026

- Reverts the Atlas UI read preference back to reading from the primary unless the primary is unavailable. This restores the behavior that was in place before March 2026.

- Improves Atlas resiliency during cloud provider regional outages. When you start a scaling or region-change operation that requires tearing down resources in an unhealthy region, Atlas now bypasses that teardown safely instead of stalling, so your operation completes without manual intervention. To learn more, see [Reconfigure a Replica Set During a Regional Outage.](https://www.mongodb.com/docs/atlas/reconfigure-replica-set-during-regional-outage.md#std-label-reconfigure-rs-during-regional-outage)

- Extends [data validation](https://www.mongodb.com/docs/atlas/data-validation.md#std-label-data-validation) coverage to clusters that use CMK (customer-managed key). Atlas runs data validation automatically as a background job to detect silent data corruption, so this requires no action from you.

- General Availability: Adds support for additional payment methods in [Atlas billing](https://www.mongodb.com/docs/atlas/billing.md#std-label-atlas-billing), including Link, ACH, SEPA Direct Debit, Google Pay, and Revolut, in addition to existing credit card and PayPal options.

- General Availability: Adds support for Collection- and Database-Level Restore, allowing you to restore an individual database or collection directly into a live cluster through the Atlas UI or the [Atlas Administration API](https://www.mongodb.com/docs/atlas/backup/cloud-backup/restore-from-db-coll.md#std-label-restore-from-db-coll). This gives you fine-grained control over recovery workflows, so you can fix isolated data issues without affecting the rest of your application.

- Improves performance of the [Projects page](https://www.mongodb.com/docs/atlas/tutorial/manage-projects.md#std-label-manage-projects) by adding pagination, helping you load and navigate large lists of projects more quickly.

- Adds support for setting an operations contact for your Atlas organization, similar to existing security and billing contacts. This contact, which does not need to be an Atlas user, receives operational notifications from MongoDB.

- Adds support for downloading cloud backup snapshots through a private endpoint for Google Cloud, matching existing AWS (Amazon Web Services) and Azure (Microsoft Azure) support. This enhances security by keeping backup download traffic off the public internet.

- Adds automatic scaling of the maximum oplog size on dedicated clusters that use EBS (non-NVMe) storage. When you change the storage size, Atlas now resizes the oplog to match the new disk size, even if you never set a custom oplog size. To learn more, see [Oplog Size Behavior.](https://www.mongodb.com/docs/atlas/customize-storage.md#std-label-oplog-size-behavior)

### June 2026

- Adds cross-region support for AWS PrivateLink when you [export backup snapshots to Amazon S3](https://www.mongodb.com/docs/atlas/backup/cloud-backup/export.md#std-label-cloud-provider-snapshot-export), so you can distribute snapshots to S3 (Simple Storage Service) buckets in other AWS (Amazon Web Services) regions while keeping all export traffic on private endpoints and private IP (Internet Protocol)s.

- Adds cost-effective [Extended Standard IOPS](https://www.mongodb.com/docs/atlas/customize-storage.md#std-label-extended-iops-gen2) for AWS (Amazon Web Services) Gen2 Dedicated clusters. You can provision IOPS (Input/Output Operations per Second) above the baseline your disk storage already includes, without moving to a higher-cost IOPS (Input/Output Operations per Second) option.

- Updates the storage capacity display for Gen2 Dedicated clusters with local [NVMe SSDs](https://www.mongodb.com/docs/atlas/nvme-storage.md#std-label-nvme-storage) to use GiB instead of GB, matching the unit that other cluster tiers already use. Existing AWS Gen1 clusters continue to display storage in GB.

### May 2026

- Adds support for AWS PrivateLink cross-region connectivity. You can now [configure which regions can connect to your private endpoint service](https://www.mongodb.com/docs/atlas/security-private-endpoint.md#std-label-manage-accepted-endpoint-regions). Applications in different AWS (Amazon Web Services) regions can now connect to your Atlas clusters through private endpoints.

- Improves the performance of Data Explorer connection experience.

- Adds support for retrieving expired and rejected organization and project invitations through the API (Application Programming Interface).

- General Availability: Stores source fields in the [Atlas Vector Search](https://www.mongodb.com/docs/search/query/operators-collectors/vectorSearch.md#std-label-fts-vectorSearch-ref) index to reduce query latency, which eliminates unnecessary document fetches during query execution.

- Public Preview: Adds `$similarityCosine`, `$similarityDotProduct`, and `$similarityEuclidean` aggregation expressions that compute exact vector similarity between two vectors within an aggregation pipeline, without requiring a vector search index.

- Public Preview: Extends the `$similarityCosine`, `$similarityDotProduct`, and `$similarityEuclidean` aggregation expressions to accept BinData vectors directly, improving performance by eliminating array conversion.

- Adds a [`$meta`](https://www.mongodb.com/docs/manual/reference/operator/aggregation/meta.md#mongodb-expression-exp.-meta) keyword `searchRootDocumentId` field when you use the [Atlas Search](https://www.mongodb.com/docs/search.md#std-label-atlas-search) `returnScope` operator for searching nested data.

- Public Preview: Enables automated text embedding in [Atlas Vector Search](https://www.mongodb.com/docs/search/query/operators-collectors/vectorSearch.md#std-label-fts-vectorSearch-ref) using Voyage AI models, which eliminates the need for a separate embedding pipeline when performing semantic search on text data.

- General Availability: Improves [Hierarchical Navigable Small Worlds](https://arxiv.org/abs/1603.09320) index correctness in [Atlas Vector Search](https://www.mongodb.com/docs/search/query/operators-collectors/vectorSearch.md#std-label-fts-vectorSearch-ref) by adding new `hnswOptions` index configurations (`maxEdges`, `numEdgeCandidates`) that let advanced users tune graph construction for higher recall.

- Adds Atlas Stream Processing support in four new cloud regions: Microsoft Azure Brazil South (`brazilsouth`), Microsoft Azure Australia East (`australiaeast`), AWS (Amazon Web Services) EU West 3 (`eu-west-3`), and Google Cloud US East 4 (`us-east4`).

- General Availability: Routes identical queries to the same search node using consistent hashing, which produces deterministic results, to improve the consistency of MongoDB Vector Search query results on search nodes.

- Adds support for customer-managed key encryption on dedicated MongoDB Search nodes in Microsoft Azure, which enables you to use your own encryption keys to protect search node data at rest. To learn more, see [Encryption at Rest using Customer Key Management.](https://www.mongodb.com/docs/atlas/security-kms-encryption.md#std-label-security-kms-encryption)

### April 2026

- Adds support for Google Cloud Pub/Sub as a sink in [Atlas Stream Processing](https://www.mongodb.com/docs/atlas/atlas-sp/overview/), allowing you to stream data with GCP Private Service Connect for private network connectivity.

- Public Preview: Adds support for the `$rerank` operator in [Atlas Search](https://www.mongodb.com/docs/search.md#std-label-atlas-search), enabling semantic re-ranking of search results to improve relevance.

- Adds additional metrics to the [third-party DataDog integration](https://www.mongodb.com/docs/atlas/tutorial/datadog-integration.md#std-label-datadog-integration), including database and namespace-level metrics for enhanced observability.

- Public Preview: Adds support for [vector field type](https://www.mongodb.com/docs/search/indexes/field-types/vector-type.md#std-label-bson-data-types-vector) on arrays of embeddings, enabling semantic search across nested subdocuments containing multiple embedding vectors.

- Adds support for automated Voyage AI embeddings in the LangChainJS framework, enabling you to use MongoDB [auto-embedded vector search indexes](https://www.mongodb.com/docs/search/indexes/field-types/embedded-documents-type.md#std-label-bson-data-types-embedded-documents) with JavaScript applications.

- Enables [cloud backup](https://www.mongodb.com/docs/atlas/backup/cloud-backup/overview.md#std-label-backup-cloud-provider) support for clusters deployed in the Microsoft Azure government environment.

- Enables configurable sampling for data model inference in [Compass](https://www.mongodb.com/try/download/compass) and Data Explorer. Specify the number of documents Atlas samples when inferring a collection's schema. To learn more, see [Data Modeling in Atlas.](https://www.mongodb.com/docs/atlas/atlas-ui/data-modeling.md#std-label-atlas-ui-data-modeling)

- Adds the uncompressed data size alongside compressed storage size for each collection in Data Explorer. Compare these sizes to identify collections with the most potential for space reclamation after compression. To learn more, see [View Collections.](https://www.mongodb.com/docs/atlas/atlas-ui/collections.md#std-label-atlas-ui-view-collections)

- Adds CPU time to [Query Shape Insights](https://www.mongodb.com/docs/atlas/query-shape-insights.md#std-label-query-shape-insights), allowing you to identify and optimize resource-intensive operations and prioritize queries for cluster resource optimization.

- Improves [independent shard scaling](https://www.mongodb.com/docs/atlas/cluster-sharding.md#std-label-atlas-cluster-sharding) by removing the two-tier zone gap limitation at the cluster level and adding support for asymmetric auto-scaling range configurations.

### March 2026

- Introduces MongoDB Agent Skills, a package that injects MongoDB-specific engineering standards into AI agent development environments. The package provides six specialized capabilities covering schema design, query optimization, indexing, aggregation pipelines, data modeling, and Atlas configuration. To learn more, see [Build AI Agents with MongoDB.](https://www.mongodb.com/docs/vector-search/about/ai-agents.md#std-label-ai-agents)

- Adds support for high CPU (Central Processing Unit), low CPU (Central Processing Unit), and storage-optimized instance types for [Search nodes](https://www.mongodb.com/docs/search/deployment/deployment-options.md#std-label-what-is-search-node) in additional AWS (Amazon Web Services) regions, including `AP_SOUTHEAST_5`, `AP_SOUTHEAST_1`, `EU_WEST_3`, `EU_SOUTH_2`, `AF_SOUTH_1`, `AP_EAST_1`, `AP_SOUTH_2`, `AP_SOUTHEAST_3`, `AP_SOUTHEAST_7`, `EU_SOUTH_1`, `EU_CENTRAL_2`, `IL_CENTRAL_1`, `MX_CENTRAL_1`, `ME_CENTRAL_1`, and `AP_SOUTHEAST_2`.

- Improves [disk auto-scaling](https://www.mongodb.com/docs/atlas/cluster-autoscaling.md#std-label-cluster-autoscaling) to trigger during long-running operations such as shard drain operations, preventing clusters from running out of disk space without requiring manual intervention.

- Adds support for sending all [Atlas logs](https://www.mongodb.com/docs/atlas/export-logs-external-sinks.md#std-label-export-logs-external-sinks), including MongoDB Search and Atlas Stream Processing logs, directly to Datadog, Splunk, Google Cloud Cloud Storage, Microsoft Azure Blob Storage, and any OpenTelemetry-compatible vendor, making it easier to analyze MongoDB logs alongside other telemetry in your existing observability platform.

- Introduces a new alert that fires when a potentially dangerous [database profiler](https://www.mongodb.com/docs/manual/reference/database-profiler.md#std-label-profiler) configuration is detected on your cluster, such as profiling all operations or profiling with a zero-millisecond threshold. This alert helps prevent unintended performance degradation on production workloads.

- Adds an automatic copy region option for [snapshot distribution](https://www.mongodb.com/docs/atlas/backup/cloud-backup/snapshot-distribution.md#std-label-snapshot-distribution), allowing Atlas to automatically copy backups to all regions in your cluster and keep copy destinations in sync as your cluster topology changes, reducing the risk of gaps in regional backup coverage.

- Removes the Search Query Analytics feature from Atlas. Related developer content and documentation have been retired.

- Improves Intelligent Workload Management [write blocking](https://www.mongodb.com/docs/atlas/intelligent-workload-management.md#std-label-iwm-always-on-protections) to use dynamic range-based thresholds instead of static values, reducing unnecessary write blocking during disk scaling operations.

- Enables backup support for Dedicated clusters deployed in Microsoft Azure that have data exfiltration prevention policies enabled, allowing you to take backups while enforcing preventative controls against data exfiltration.

- Updates the Atlas UI read preference to default to [`secondaryPreferred`](https://www.mongodb.com/docs/manual/core/read-preference.md#mongodb-readmode-secondaryPreferred). This change was reverted in July 2026.

### February 2026

- Improves performance of Microsoft Azure clusters larger than 512 GB.

- Adds support for [lexical prefilters](https://www.mongodb.com/docs/vector-search/query/aggregation-stages/vector-search-stage.md#std-label-vectorSearch-agg-pipeline-filter) in MongoDB Vector Search, enabling accelerated queries by reducing unnecessary computational load during query time.

- Standardizes Atlas Administration API [rate limiting](https://www.mongodb.com/docs/atlas/api/api-rate-limit.md#std-label-api-rate-limiting) to use the Token Bucket Algorithm. Rate limits vary by endpoint set and scope (organization, project, user, or IP address). This approach provides predictable performance with burst capability and adds response headers that offer visibility into rate limit quotas, current usage, and reset times.

- Adds port mapping support for [Google Private Service Connect (PSC)](https://www.mongodb.com/docs/atlas/security-private-endpoint.md#std-label-private-endpoint-concepts), enabling more flexible network configurations for clusters using GCP private endpoints.

- Introduces new granular [built-in roles](https://www.mongodb.com/docs/atlas/reference/user-roles.md#std-label-user-roles) for improved security posture, allowing finer control over user permissions.

- Adds `twoPhaseCommitCoordinator` metrics to the [Datadog integration](https://www.mongodb.com/docs/atlas/tutorial/third-party-service-integrations.md#std-label-third-party-integrations), providing visibility into two-phase commit operations.

- Adds support for secretless authentication when using Microsoft Azure Key Vault with [Encryption at Rest](https://www.mongodb.com/docs/atlas/security-kms-encryption.md#std-label-security-kms-encryption). Instead of providing static credentials, you authorize an Atlas-managed Microsoft Azure Service Principal that authenticates using short-lived OAuth 2.0 tokens. This eliminates the need to create, store, and rotate client secrets.

  This update also introduces support for unversioned Key Vault key URIs (`/keys/<key-name>`), which automatically resolve to the latest enabled key version.

  To learn more, see [Manage Customer Keys with Azure Key Vault (Secretless).](https://www.mongodb.com/docs/atlas/security/azure-kms-secretless.md#std-label-security-azure-kms-secretless)

- Improves cluster scaling operations by allowing disk upscaling to proceed even when unrelated capacity constraints exist, reducing unnecessary delays during cluster updates.

- Adds quality and usability improvements to the [Data Model Visualization](https://www.mongodb.com/docs/atlas/atlas-ui/data-modeling.md#std-label-atlas-ui-data-modeling) feature, making it easier to understand your data structures.

- Adds support for SSE-KMS encryption when [exporting Atlas logs to Amazon S3](https://www.mongodb.com/docs/atlas/export-logs-external-sinks.md#std-label-export-logs-external-sinks), allowing you to use your own AWS KMS keys for log encryption.

- Enables sending database and audit logs directly to Amazon S3 for long-term storage and compliance requirements.

- Adds reCAPTCHA Breached Password Detection to help prevent use of compromised passwords during account creation and password changes.

### January 2026

- Adds visibility into alert severity levels with the ability to override default severity settings for individual alert types.

- Reduces network transfer costs for [MongoDB Search](https://www.mongodb.com/docs/search.md#std-label-atlas-search) nodes by optimizing data replication between search node instances.

- Adds new alerting for clusters using [Encryption at Rest](https://www.mongodb.com/docs/atlas/security-kms-encryption.md#std-label-security-kms-encryption) when nodes cannot start due to KMS network access issues. This helps identify misconfigured KMS IP access lists that prevent cluster nodes from starting successfully.

- Improves automatic recovery for clusters using [Encryption at Rest](https://www.mongodb.com/docs/atlas/security-kms-encryption.md#std-label-security-kms-encryption). Clusters can now automatically recover after a KMS key becomes available again, even when cluster processes are disabled.

- Updates index build completion notifications to clearly identify MongoDB Vector Search indexes and provide relevant documentation links for running your first vector search query.

- Adds the ability to view plan details, including trigger information, when reviewing cluster configurations.

- Introduces experimental solution modals in [Query Profiler](https://www.mongodb.com/docs/atlas/tutorial/query-profiler.md#std-label-query-profiler) that suggest indexing solutions for unindexed queries.

- Allows you to retain existing [cloud backups](https://www.mongodb.com/docs/atlas/backup-restore-cluster.md#std-label-cloud-backup-overview) when disabling cloud backup on a cluster.

- General Availability: [MongoDB Assistant for Cluster Builder](https://www.mongodb.com/docs/atlas/ai-cluster-assistant.md#std-label-atlas-ai-cluster-assistant) helps you configure optimal cluster settings using natural language.

- Adds [cloud backup](https://www.mongodb.com/docs/atlas/backup-restore-cluster.md#std-label-cloud-backup-overview) support for GCP clusters with data exfiltration prevention policies enabled.

## 2025 Releases

### 10 December 2025 Release

- Updates Cloud Backup to automatically take an on-demand snapshot when you change the Highest Priority provider or region in a cluster with Cloud Backup enabled. Atlas stores this snapshot in the new primary region. To learn more, see [Change the Highest Priority Provider or Region.](https://www.mongodb.com/docs/atlas/cluster-config/multi-cloud-distribution.md#std-label-change-highest-priority-provider-region)

- Adds support for changing your cluster's [highest priority region](https://www.mongodb.com/docs/manual/reference/glossary.md#std-term-highest-priority-region) to a region configured for [copy snapshot distribution](https://www.mongodb.com/docs/atlas/backup/cloud-backup/snapshot-distribution.md#std-label-snapshot-distribution). Atlas automatically updates your Cloud Backup snapshot copy policy to distribute snapshot copies to the original primary region (now a secondary region).

- Adds support for enforcing cluster topology (replica set, sharded cluster, or Global cluster), disk size, and number of shards with [Atlas Resource Policies.](https://www.mongodb.com/docs/atlas/atlas-resource-policies.md#std-label-atlas-resource-policies-overview)

### 05 December 2025 Release

- Deprecates `$search.tracking` and Query Analytics UI. The official end-of-life and complete removal of support will occur in February 2026. Therefore, Atlas will no longer collect query data for display in the Atlas UI for all `$search.tracking` requests. If you have any questions or need further assistance, reach out to our support team from the MongoDB Support Portal or contact your Account Executive.

### 19 November 2025 Release

- Adds support for deploying Atlas clusters on AWS (Amazon Web Services) regions `ap-east-2` and `ap-southeast-6`, and Microsoft Azure regions `chilecentral`, `indonesiacentral`, and `malaysiawest`.

- Reduces the inactivity policy for pausing inactive Atlas Free clusters from 60 to 30 days. You'll receive an email notification 7 days before Atlas pauses your cluster. To resume a paused cluster, see [Resume One Cluster](https://www.mongodb.com/docs/atlas/pause-terminate-cluster.md#std-label-resume-cluster). If you don't plan on using your cluster in the next few weeks, we recommend [exporting](https://www.mongodb.com/docs/database-tools/mongodump.md#std-label-mongodump) the data and [terminating](https://www.mongodb.com/docs/atlas/pause-terminate-cluster.md#std-label-terminate-cluster) the cluster.

- Adds a configurable expiration duration for regional outage simulations to solve stuck simulations. You can select a duration of 1 day, 3 days (default), or 7 days, after which the simulation automatically ends.

  Atlas checks for expired simulations in 24-hour intervals so it may take up to an additional day after the expiration date for the simulation to fully resolve.

- Adds a `Maintenance window completed` event to the [Project Activity Feed](https://www.mongodb.com/docs/atlas/tutorial/activity-feed.md#std-label-activity-feed) to confirm when maintenance operations finish.

- Adds support for cross-region [cloud-based initial sync](https://www.mongodb.com/docs/atlas/scale-cluster.md#std-label-cloud-based-initial-sync) between AWS (Amazon Web Services) nodes. This allows Atlas to provision new data nodes from existing nodes in a different AWS (Amazon Web Services) region by leveraging AWS (Amazon Web Services) snapshot capabilities. To further speed up data copy across regions, you can [Enable Faster Cross-Region Initial Sync for AWS Clusters.](https://www.mongodb.com/docs/atlas/cluster-additional-settings.md#std-label-enable_time_based_initial_sync_aws)

- Changes [connection rate limits](https://www.mongodb.com/docs/atlas/reference/atlas-limits.md#std-label-connection-rate-limits) for `M10` and `M20` cluster tiers from 20 to 15 connections per second.

### 22 October 2025 Release

- Adds AWS PrivateLink support for the Prometheus integration.

- Removes the ability to create new Serverless instances in Atlas. To learn more, see [Migrate Programmatic Tools to Flex Clusters.](https://www.mongodb.com/docs/atlas/flex-migration.md#std-label-flex-migration)

### 27 August 2025 Release

- Introduces Intelligent Workload Management (IWM), a dynamic resource manager in Atlas. IWM (Intelligent Workload Management) enables real-time workload monitoring and automated safeguards to maintain high availability under load. Write-blocking, now active for eligible clusters, blocks user writes when disk space is nearly full to prevent node crashes and maintain read availability. To learn more, see [Write-Blocking](https://www.mongodb.com/docs/atlas/intelligent-workload-management.md#std-label-iwm-always-on-protections). If you enable auto-scaling, your cluster has the opportunity to scale up before write-blocking behavior activates.

- Applies [connection rate limits](https://www.mongodb.com/docs/atlas/reference/atlas-limits.md#std-label-connection-limits) to `M10` and `M20` cluster tiers to protect cluster availability. These limits restrict the number of new connections each node processes to 20 connections per second. Connections exceeding these limits are queued, and if the period of overload is sustained, some connections are dropped.

### 6 August 2025 Release

- Adds a total namespaces count to the Catalog cluster metric that displays the total number of collections and indexes across all non-system databases, and adds a new [default alert](https://www.mongodb.com/docs/atlas/configure-alerts.md#std-label-default-alert-settings) that warns users when [`Total Namespaces is`](https://www.mongodb.com/docs/atlas/reference/alert-conditions.md#mongodb-alert-Total-Namespaces-is) over 10,000.

- Makes the ability to [send resource tags to Prometheus](https://www.mongodb.com/docs/atlas/tutorial/prometheus-integration.md#std-label-prometheus-integration) an opt-in feature.

### 16 July 2025 Release

- Makes the ability to [send resource tags to Datadog](https://www.mongodb.com/docs/atlas/tutorial/datadog-integration.md#std-label-datadog-tags) an opt-in feature.

### 4 June 2025 Release

- Adds line items detailing [support subscription charges](https://www.mongodb.com/docs/atlas/billing/subscriptions.md#std-label-view-subscription-charges), per project simplifying cost visualization for customers with multiple projects and reducing manual effort.

### 7 May 2025 Release

- Adds shareable URL support for the [Query Profiler](https://www.mongodb.com/docs/atlas/tutorial/query-profiler.md#std-label-query-profiler), enabling copying and pasting Query Profiler URLs for an easier workflow when working with slow logs.

- Implements General UX fixes and improvements to Query Profiler, including:

  - Increased log retention from five to seven days.

  - Improved available filter selections.

### 23 April 2025 Release

- Adds a preview of a redesigned navigation experience in Atlas. The redesigned navigation provides a composable and scalable Atlas UI structure, improves the self-discovery of Atlas services, and offers clear navigation across services and resources. To learn more, see [FAQ: Atlas Navigation Improvements.](https://www.mongodb.com/docs/atlas/reference/faq/nav-improvements.md#std-label-faq-nav)

- In preparation for the mongomirror End of Life (EOL) on July 31, 2025, lifts the limitation that source and destination cluster versions must be the same and allows you to live migrate source clusters running MongoDB versions 4.4 and 5.0 to destination Atlas clusters running MongoDB versions 6.0 and 7.0. To learn more, see [Migrate or Import Data.](https://www.mongodb.com/docs/atlas/import.md#std-label-import-strategies)

### 2 April 2025 Release

- Adds service accounts that allow you to manage projects in all your organizations by granting each organization programmatic access to the projects. You can use service accounts or API (Application Programming Interface) keys. To learn about service accounts versus API (Application Programming Interface) keys, see [Get Started with the Atlas Administration API.](https://www.mongodb.com/docs/atlas/configure-api-access.md#std-label-programmatic-access)

- Improves information you see in your invoices, including your current invoice, and allows you to view the total costs separately from the total credit usage. You can also export invoices to PDF or CSV, pay invoices for a [subscription](https://www.mongodb.com/docs/atlas/billing/subscriptions.md#std-label-activate-subscription) and explore [invoice cost charts](https://www.mongodb.com/docs/atlas/billing.md#std-label-invoice-charts). To learn more, see [Billing.](https://www.mongodb.com/docs/atlas/app-services/billing.md#std-label-billing)

- Allows you to filter and view the cluster type, such as Dedicated or Flex, on the [All Clusters](https://cloud.mongodb.com/v2#/clusters) page in the Atlas UI.

- Adds new sharding metrics, Orphan Count, which is the number of orphaned documents in the shard, and Orphan Data Size, which is the size in bytes of orphaned documents in the shard when uncompressed. To learn more, see [Review Available Metrics.](https://www.mongodb.com/docs/atlas/review-available-metrics.md#std-label-review-available-metrics)

- Adds the [`autoCompact`](https://www.mongodb.com/docs/manual/reference/command/autoCompact.md#mongodb-dbcommand-dbcmd.autoCompact) privilege action in Atlas that allows database users with the [`atlasAdmin`](https://www.mongodb.com/docs/manual/reference/built-in-roles.md#mongodb-atlasrole-atlasAdmin) role to enable background compaction. This privilege action is supported only on dedicated clusters running MongoDB 8.0+. To learn more, see [How can I reduce storage usage on a cluster?](https://www.mongodb.com/docs/atlas/reference/faq/storage.md#std-label-faq-reduce-storage-usage)

### 12 March 2025 Release

- Sends cluster [resource tags](https://www.mongodb.com/docs/atlas/tags.md#std-label-configure-resource-tags) to [DataDog](https://www.mongodb.com/docs/atlas/tutorial/datadog-integration.md#std-label-datadog-integration) and [Prometheus](https://www.mongodb.com/docs/atlas/tutorial/prometheus-integration.md#std-label-prometheus-integration) metrics integrations.

- Removes support for SMS authentication. Only existing SMS users can continue to use this method with their current phone numbers. Atlas does not accept new SMS registrations. To learn more about recommended authentication methods, see [Manage Your Multi-Factor Authentication Options.](https://www.mongodb.com/docs/atlas/security-multi-factor-authentication.md#std-label-atlas-enable-mfa)

### 20 February 2025 Release

- Adds support in the following new regions:

  - [Amazon Web Services (AWS) regions:](https://www.mongodb.com/docs/atlas/reference/amazon-aws.md#std-label-amazon-aws)

    - `MX_CENTRAL_1`, Querétaro, Mexico

    - `AP_SOUTHEAST_5`, Malaysia

    - `AP_SOUTHEAST_7`, Thailand

    In the second half of 2025, the IP addresses of nodes deployed to `AP-SOUTHEAST-7` and  `MX-CENTRAL-1` might change to accommodate future growth of Atlas in these geographies.

  - [Google Cloud Platform (GCP) regions:](https://www.mongodb.com/docs/atlas/reference/google-gcp.md#std-label-google-gcp)

    - `NORTH_AMERICA_SOUTH_1`, Querétaro, Mexico

    - `AFRICA_SOUTH_1`, Johannesburg, South Africa

  - [Microsoft Azure regions:](https://www.mongodb.com/docs/atlas/reference/microsoft-azure.md#std-label-microsoft-azure)

    - `MEXICO_CENTRAL`, Querétaro State, Mexico

    - `SPAIN_CENTRAL`, Madrid, Spain

    - `SOUTH_AFRICA_NORTH`, Johannesburg, South Africa

    - `SOUTH_AFRICA_WEST`, Cape Town, South Africa

    - `NEW_ZEALAND_NORTH`, Auckland, New Zealand

### 5 February 2025 Release

- Adds [disk throughput](https://www.mongodb.com/docs/atlas/reference/alert-conditions.md#std-label-alert-conditions-disk-throughput) and [push-based log export](https://www.mongodb.com/docs/atlas/reference/alert-conditions.md#std-label-alert-conditions-push-based-log-export) alert conditions.

- Improves [cluster auto-scaling](https://www.mongodb.com/docs/atlas/cluster-autoscaling.md#std-label-cluster-autoscaling) and elasticity for `M10` and `M20` clusters, responding to resource demands up to five times faster. Optimizes workload performance and availability, potentially lowering costs.

- Allows you to set protected hours for your project, during which Atlas avoids performing standard updates to the clusters. To learn more, see [Configure Your Maintenance Management Settings.](https://www.mongodb.com/docs/atlas/tutorial/configure-maintenance-window-settings.md#std-label-maintenance-window-protected-hours)

- Introduces [Atlas resource policies](https://www.mongodb.com/docs/atlas/atlas-resource-policies.md#std-label-atlas-resource-policies-overview) in public preview. Atlas resource policies define configuration standards for MongoDB clusters across your organization, with options to limit cloud providers, regions, and wildcard IPs.

### 8 January 2025 Release

- Adds the [`Project Database Access Admin`](https://www.mongodb.com/docs/atlas/reference/user-roles.md#mongodb-authrole-Project-Database-Access-Admin), [`Project Backup Manager`](https://www.mongodb.com/docs/atlas/reference/user-roles.md#mongodb-authrole-Project-Backup-Manager), and [`Project Observability Viewer`](https://www.mongodb.com/docs/atlas/reference/user-roles.md#mongodb-authrole-Project-Observability-Viewer) roles that allow for more granular access within Atlas projects.

**Important:**

Atlas began replacing the public IPv4 addresses of dedicated clusters deployed in AWS starting January 21, 2025. If you use standard connection strings (`mongodb://`) and have hardcoded IPs, you must update your firewall or security group configurations to allow the new addresses.

This change affects only public IP access. [VPC peering](https://www.mongodb.com/docs/atlas/atlas-stream-processing/manage-vpc-peering-connections.md#std-label-atlas-sp-manage-vpc-peering) and [Private Endpoints](https://www.mongodb.com/docs/atlas/data-federation/admin/manage-private-endpoint.md#std-label-manage-private-endpoint) are not impacted, as they rely on private networking and not public IPs. The change will be applied in a rolling manner with no downtime, and Atlas will provide guidance before updates take effect.

If you are using SRV-based connection strings (`mongodb+srv://`), no changes are required as DNS will resolve the new IPs automatically.

## 2024 Releases

### 18 December 2024 Release

- Allows you to [save a cluster draft](https://www.mongodb.com/docs/atlas/scale-cluster.md#std-label-scale-cluster-payment) and sends you an email with a cluster link so that you can return to the cluster to continue making changes.

- Supports configuring [custom ciphers](https://www.mongodb.com/docs/atlas/cluster-additional-settings.md#std-label-set-custom-cipher-suite-configuration) for conducting all node-to-node and client-to-client communications in your Atlas clusters.

- Improves handling of Backup Compliance Policy where disabling Backup Compliance Policy becomes a two-person process that requires approvals by MongoDB Support. To learn more, see [Configure a Backup Compliance Policy.](https://www.mongodb.com/docs/atlas/backup/cloud-backup/backup-compliance-policy.md#std-label-backup-compliance-policy)

- Adds a message asking you to increase the oplog size on the source and destination clusters to prevent errors during the [data verification stage](https://www.mongodb.com/docs/atlas/import/live-migration-verification.md#std-label-verify-migrations) of live migration. To learn more, see [Oplog Requirements.](https://www.mongodb.com/docs/atlas/live-migration.md#std-label-oplog-reqs-live-migration)

- Adds a spill to disk during sort Atlas UI performance metric and a `Spill to disk during sort is` [sort alert condition](https://www.mongodb.com/docs/atlas/reference/alert-conditions.md#std-label-alert-conditions-sort) that reflect the total number of writes to disk caused by [`$sort`](https://www.mongodb.com/docs/manual/reference/operator/aggregation/sort.md#mongodb-pipeline-pipe.-sort) stages. This metric is also added to the [Datadog integration](https://www.mongodb.com/docs/atlas/tutorial/datadog-integration.md#std-label-datadog-integration). To learn more, see [Review Available Metrics](https://www.mongodb.com/docs/atlas/review-available-metrics.md#std-label-review-available-metrics) and search for Sort.

### 4 December 2024 Release

- Supports [Flex clusters.](https://www.mongodb.com/docs/atlas/flex-migration.md#std-label-flex-migration)

- Allows you to [verify your data during live migrations to Atlas.](https://www.mongodb.com/docs/atlas/import/live-migration-verification.md#std-label-verify-migrations)

- Updates the [createThirdPartyIntegration](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-creategroupintegration) API resource for the [Datadog integration](https://www.mongodb.com/docs/atlas/tutorial/datadog-integration.md#std-label-datadog-integration) with `sendCollectionLatencyMetrics` and `sendDatabaseMetrics` options for sending data from your Atlas cluster to Datadog.

- Sends the `availability_zone`, `provider`, and `region` replica set tags as part of the metrics payload to Prometheus. Adding these tags allows you to aggregate data by region, provider, and availability zone. To learn more, see [Return the Latest Targets for Prometheus.](https://www.mongodb.com/docs/atlas/reference/third-party-integration-settings-discovery.md#std-label-prometheus-discovery-endpoint)

- Supports filtering the results in the [Performance Advisor](https://www.mongodb.com/docs/atlas/performance-advisor.md#std-label-performance-advisor) by shards and hosts, namespace, time range, and date and time.

### 13 November 2024 Release

- Adds [`checkMetadataConsistency`](https://www.mongodb.com/docs/manual/reference/privilege-actions.md#mongodb-authaction-checkMetadataConsistency) to the list of supported privilege actions for the Atlas administrators under the [built-in roles.](https://www.mongodb.com/docs/manual/reference/built-in-roles.md#std-label-atlas-user-privileges)

- Starting from October 31, 2024, stops support for MongoDB 5.0, which is EOL. To learn more, see [What happens to Atlas clusters using a MongoDB version nearing end of life?](https://www.mongodb.com/docs/atlas/reference/faq/database.md#std-label-atlas-eol-upgrade)

### 31 October 2024 Release

- Supports filtering the results in the [Query Profiler](https://www.mongodb.com/docs/atlas/tutorial/query-profiler.md#std-label-query-profiler) by hosts.

### 23 October 2024 Release

- Supports MongoDB 8.0 and upgrades `M0` and `M2/M5` clusters to MongoDB 8.0. To learn more, see [MongoDB 8.0 Release Notes.](https://www.mongodb.com/docs/manual/release-notes/8.0/)

- Adds an option to specify a designated Atlas [security contact](https://www.mongodb.com/docs/atlas/tutorial/manage-organization-settings.md#std-label-organization-settings) to receive security-related notifications.

- Improves [auto-scaling and elasticity](https://www.mongodb.com/docs/atlas/cluster-autoscaling.md#std-label-cluster-autoscaling) for Atlas clusters to allow you to scale Atlas clusters up to 50% faster, respond to resource demands 5X faster in real-time, and optimize performance, while reducing operational costs.

- For Atlas clusters deployed on AWS (Amazon Web Services) and Azure (Microsoft Azure), allows you to download the snapshot over the private endpoints in the same region as the snapshot. To learn more, see [Restore from a Locally-Downloaded Snapshot.](https://www.mongodb.com/docs/atlas/backup/cloud-backup/restore-from-local-file.md#std-label-restore-from-local-file)

- Adds the `PAGES_REQUESTED_FROM_CACHE` and the `DISK_QUEUE_DEPTH` metrics to the list of metrics you can send from your Atlas cluster to Datadog. To learn more, see [Integrate with Datadog.](https://www.mongodb.com/docs/atlas/tutorial/datadog-integration.md#std-label-datadog-integration)

- Adds the `ttldeleted` metric to the `Opcounters` hardware metric. To learn more, [review available metrics](https://www.mongodb.com/docs/atlas/review-available-metrics.md#std-label-review-available-metrics) and search for `ttldeleted`.

### 2 October 2024 Release

- Adds `M10` cluster tier support for the [Azure](https://www.mongodb.com/docs/atlas/reference/microsoft-azure.md#std-label-microsoft-azure-supported-regions) `SWEDEN_CENTRAL` and `SWEDEN_SOUTH` regions.

### 11 September 2024 Release

- Adds the Disk Throughput read and write [metric.](https://www.mongodb.com/docs/atlas/review-available-metrics.md#std-label-review-available-metrics)

- Adds the Cache Ratio [metric](https://www.mongodb.com/docs/atlas/review-available-metrics.md#std-label-review-available-metrics). A high cache fill ratio indicates that most data requests are being served from memory, leading to faster query performance and reduced disk I/O.

- Sends an email if your live migration process is successful, pending 12 hours after the cutover, or has failed.

- Adds a [Private Preview program](https://www.mongodb.com/products/platform/atlas-online-archive#promo) for [Online Archive](https://www.mongodb.com/docs/atlas/online-archive/overview.md#std-label-online-archive-overview) for Atlas clusters deployed on Google Cloud.

- Supports using a customer-managed key (CMK) from Azure Key Vault (AKV) to further encrypt your data at rest in Atlas. To learn more, see [Manage Customer Keys with Azure Key Vault.](https://www.mongodb.com/docs/atlas/security/azure-kms-over-private-endpoint.md#std-label-security-azure-kms-pvt-endpoint)

### 21 August 2024 Release

- Supports Azure (Microsoft Azure) Extended Standard IOPS (Input/Output Operations per Second) and Extended Storage to limited regions. For Low CPU or General clusters deployed on Azure (Microsoft Azure) in one of the [regions that support extended storage](https://www.mongodb.com/docs/atlas/reference/microsoft-azure.md#std-label-microsoft-azure-storage-supported-regions), you can extend IOPS (Input/Output Operations per Second) and the data volumes' storage capacity in the Atlas UI. To learn more, see [Extend Storage Capacity and IOPS on Azure.](https://www.mongodb.com/docs/atlas/customize-storage.md#std-label-change-storage-capacity-azure)

### 31 July 2024 Release

- Supports cluster snapshots on Azure (Microsoft Azure). To learn more, see [Export Cloud Backup Snapshot.](https://www.mongodb.com/docs/atlas/backup/cloud-backup/export.md#std-label-cloud-provider-snapshot-export)

- Converts auto-scaling notifications into configurable alerts. To learn more, see [Configure Alerts for Auto-scaling Events.](https://www.mongodb.com/docs/atlas/cluster-autoscaling-operations.md#std-label-custom-alerts-auto-scaling-events)

### 10 July 2024 Release

- Allows you to [export your cloud backup snapshots](https://www.mongodb.com/docs/atlas/backup/cloud-backup/export.md#std-label-cloud-provider-snapshot-export) to an Azure Blob Storage Container.

- Provides efficient [cross-project restores](https://www.mongodb.com/docs/atlas/backup/cloud-backup/restore-from-snapshot.md#std-label-restore-time-optimizations) for clusters that have AWS (Amazon Web Services) nodes created before March 27, 2024.

- Allows you to enable faster restores for AWS (Amazon Web Services).

### 20 June 2024 Release

- Adds resource tags [defined in projects](https://www.mongodb.com/docs/atlas/project-tags.md#std-label-project-tags) to customer invoice CSV (Comma-Separated Values) exports and invoice API (Application Programming Interface) responses.

### 30 May 2024 Release

- Increases shard limit for an Atlas cluster from 50 to 70.

- Adds the ability to unlink organizations from your paying organization from the Atlas UI. To learn more, see [Unlink Organizations.](https://www.mongodb.com/docs/atlas/billing.md#std-label-unlink-with-cross-org-billing)

- Removes support for legacy two-factor authentication. Use [multi-factor authentication](https://www.mongodb.com/docs/atlas/security-multi-factor-authentication.md#std-label-atlas-enable-mfa) instead.

### 30 April 2024 Release

- Introduces the general availability of OIDC (OpenID Connect) [Workforce Identity Federation](https://www.mongodb.com/docs/atlas/workforce-oidc.md#std-label-oidc-authentication-workforce) and [Workload Identity Federation.](https://www.mongodb.com/docs/atlas/workload-oidc.md#std-label-oidc-authentication-workload)

### 17 April 2024 Release

- Adds the Migration Hub to Atlas. The Migration Hub displays available migration resources and the status of migrations in progress. To learn more, see [Monitor Migrations.](https://www.mongodb.com/docs/atlas/import/monitor-migrations.md#std-label-monitor-migrations)

- Allows you to add low carbon regions and shows Low Carbon indicators on AWS (Amazon Web Services) and Google Cloud regions when you create a cluster in the Atlas UI.

- Allows you to [monitor collection-level query latency](https://www.mongodb.com/docs/atlas/namespace-insights.md#std-label-namespace-insights) in a new Query Insights tab in the Atlas UI. Atlas supports this metric for `M10+` dedicated clusters.

- When you upgrade a replica set to a multi-sharded cluster, requires that you upgrade to a **single** shard cluster first, by restarting your application, **reconnecting** to the cluster, and then adding additional shards. To learn more, see [Scale your Replica Set to a Sharded Cluster.](https://www.mongodb.com/docs/atlas/scale-cluster.md#std-label-scale-cluster-sharding)

### 27 March 2024 Release

- Adds disk, memory, and CPU utilization metrics to the sharded cluster metrics page UI view.

- Disables a load balancer on source clusters during live migration. To learn more, see [balancers in pull live migration](https://www.mongodb.com/docs/atlas/live-migration.md#std-label-lm-pull-load-balancers) and [balancers in push live migration.](https://www.mongodb.com/docs/atlas/import/c2c-push-live-migration.md#std-label-lm-push-load-balancers)

### 6 March 2024 Release

- Allows you to specify `yearly` option in the [backup policy.](https://www.mongodb.com/docs/atlas/backup/cloud-backup/configure-backup-policy.md#std-label-configure-backup-policy)

- Allows you to use the Atlas UI to [add team members](https://www.mongodb.com/docs/atlas/access/manage-teams-in-orgs.md#std-label-edit-team-members) that are part of the organization or users that previously received an invitation to join the organization.

### 28 February 2024 Release

- Supports archiving data using Online Archive to Azure (Microsoft Azure) storage for Atlas clusters deployed on Azure (Microsoft Azure). To learn more, see [Configure Online Archive.](https://www.mongodb.com/docs/atlas/online-archive/configure-online-archive.md#std-label-config-online-archive)

### 14 February 2024 Release

- Introduces [Atlas Stream Processing](https://www.mongodb.com/docs/atlas/atlas-stream-processing.md#std-label-atlas-sp-overview) in public preview. With Atlas Stream Processing, you can process streaming data in Atlas.

- Supports Atlas deployments in the following new [cloud provider regions:](https://www.mongodb.com/docs/atlas/reference/cloud-providers.md#std-label-cloud-providers-list)

  - AWS (Amazon Web Services)

    - Israel (`il-central-1`)

    - Canada West (`ca-west-1`)

  - Azure (Microsoft Azure)

    - Poland (`polandcentral`)

    - Israel Central (`israelcenttral`)

    - Italy North (`italynorth`)

  - Google Cloud

    - Berlin, Germany (`europe-west10`)

- Supports adding resource tags to projects in Atlas. To learn more, see [Tags on Projects.](https://www.mongodb.com/docs/atlas/project-tags.md#std-label-project-tags)

- Fixes an issue where Atlas inaccurately reported the network bytes out metric that appears in the System Network chart. This release resets this metric and the previous values no longer appear. To learn more, see [Review Available Metrics](https://www.mongodb.com/docs/atlas/review-available-metrics.md#std-label-review-available-metrics) and [`System Network Out is`.](https://www.mongodb.com/docs/atlas/reference/alert-conditions.md#mongodb-alert-System-Network-Out-is)

### 24 January 2024 Release

- Supports MongoDB 7.2.

- Supports Google Cloud for Atlas oplog store. To learn more, see [Continuous Cloud Backups.](https://www.mongodb.com/docs/atlas/backup/cloud-backup/dedicated-cluster-backup.md#std-label-pit-restore)

### 4 January 2024 Release

- Supports replica set to sharded cluster migrations on MongoDB 6.0.8+ with Atlas Live Migration (pull). To learn more, see [Live Migrate (Pull) a Cluster into Atlas.](https://www.mongodb.com/docs/atlas/live-migration.md#std-label-c2c-pull-live-migration)

- Supports cluster node disk pre-warming. To learn more, see [Enable or Disable Fast Disk Pre-Warming.](https://www.mongodb.com/docs/atlas/cluster-additional-settings.md#std-label-disk-pre-warming)

## 2023 Releases

### 13 December 2023 Release

- Supports auto-index creation for Atlas Serverless instances.

- Supports migrations between sharded clusters with a different number of shards for MongoDB 6.0+ with Atlas Live Migration. To learn more, see [Live Migrate (Pull) a Cluster into Atlas.](https://www.mongodb.com/docs/atlas/live-migration.md#std-label-c2c-pull-live-migration)

- Integrates push-based logging with AWS (Amazon Web Services) S3 (Simple Storage Service). To learn more, see [Push Logs to AWS S3 bucket.](https://www.mongodb.com/docs/atlas/push-logs.md#std-label-mongodb-logs-push)

- Supports programmatic IP access list for secure Atlas communication by using customer-managed encryption keys. To learn more, see [Enable Customer Key Management for Search Nodes.](https://www.mongodb.com/docs/atlas/security-kms-encryption.md#std-label-atlas-add-nodes-to-encrypted-cluster)

- Rejects [test failover](https://www.mongodb.com/docs/atlas/tutorial/test-resilience/test-primary-failover.md#std-label-test-failover) if cluster is not fully healthy.

- Adds the [returnAllControlPlaneIpAddresses API endpoint](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-listcontrolplaneipaddresses) that returns a list of inbound and outbound Atlas control plane IP addresses in CIDR (Classless Inter-Domain Routing) categorized by cloud provider and region. To learn more, see [Allow Access From the Atlas Control Plane.](https://www.mongodb.com/docs/atlas/security-kms-encryption.md#std-label-atlas-ear-allow-access-via-control-plane)

### 05 December 2023 Release

- Increases the minimum threshold for archiving data after 7 days from 100 kB to 5 MiB. To learn more, see [Limitations.](https://www.mongodb.com/docs/atlas/online-archive/configure-online-archive.md#std-label-config-online-archive-limitations)

### 27 November 2023 Release

- Makes MongoDB 7.1 generally available for all deployments.

### 15 November 2023 Release

- Provides preview of dark mode for the Atlas UI. To learn more, see [the MongoDB blog.](https://www.mongodb.com/blog/post/dark-mode-for-atlas-now-available-public-preview)

- Supports node availability zones for replica set tags. To learn more, see [Query using Pre-Defined Replica Set Tags.](https://www.mongodb.com/docs/atlas/reference/replica-set-tags.md#std-label-replica-set-tags)

### 18 October 2023 Release

- Adds new regions for Azure (Microsoft Azure) NVMe (non-volatile memory express) clusters.

### 04 October 2023 Release

- Supports Push Live migration through PrivateLink for MongoDB 6.0+ sharded Atlas clusters.

- Decomissions [free monitoring.](https://www.mongodb.com/docs/manual/administration/free-monitoring/)

### 23 August 2023 Release

- Introduces the following billing improvements:

  - Lowers RPU billing for serverless instances with read-heavy workloads.

  - Supports viewing and analyzing Atlas usage with a billing cost explorer. To learn more, see [Billing Cost Explorer.](https://www.mongodb.com/docs/atlas/billing.md#std-label-atlas-billing)

  - Supports viewing resource tags in Atlas billing invoices through the Atlas Administration API and billing invoice CSV (Comma-Separated Values) exports. To learn more, see [Resource Tags on Invoices.](https://www.mongodb.com/docs/atlas/billing/invoices.md#std-label-resource-tags-on-invoices)

- Provides preview of using Terraform Provider v1.11.1 or higher to manage your workforce's access to MongoDB Atlas with OIDC (OpenID Connect). To learn more, see [Authentication and Authorization with OIDC/OAuth 2.0.](https://www.mongodb.com/docs/atlas/security-oidc.md#std-label-oidc-authentication-authorization)

### 2 August 2023 Release

- Supports [online archives](https://www.mongodb.com/docs/atlas/online-archive/overview.md#std-label-online-archive-overview) as a source for Atlas Data Federation. To learn more, see [Online Archives.](https://www.mongodb.com/docs/atlas/data-federation/config/adf-config-file-formats.md#std-label-adf-configuration-file-oa)

- Adds a new [project overview](https://www.mongodb.com/docs/atlas/project-overview.md#std-label-project-overview) that displays modules containing common Atlas actions. You can configure the project overview to display as your project's landing page.

### 12 July 2023 Release

- Provides preview of MongoDB 7.0+ databases support for dedicated clusters.

- Supports cross-organization billing in [Atlas for Government.](https://www.mongodb.com/docs/atlas/government/)

- Releases v2.0 of the [Atlas Admin API](https://www.mongodb.com/docs/atlas/reference/api-resources-spec/). To learn more, see [Versioned Atlas Administration API Overview.](https://www.mongodb.com/docs/atlas/api/versioned-api-overview.md#std-label-api-versioning-overview)

  **Important:**

  This version unifies the API (Application Programming Interface) endpoints for single-cloud clusters and [multi-cloud](https://www.mongodb.com/docs/atlas/cluster-config/multi-cloud-distribution.md#std-label-create-cluster-multi-region) clusters under the [Clusters](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/group/endpoint-clusters) API (Application Programming Interface) resource.

### 14 June 2023 Release

- Supports [tags](https://www.mongodb.com/docs/atlas/database-deployment-tags.md#std-label-database-deployment-tags) for your Atlas clusters through the Atlas UI, Atlas Administration API, and Atlas CLI.

- Provides preview of [federated access](https://www.mongodb.com/docs/atlas/security-oidc.md#std-label-oidc-authentication-authorization) to MongoDB 7.0+ databases on Atlas using an identity provider (IdP) that supports OpenID Connect (OIDC), including Microsoft Entra ID, Okta, and Ping Identity.

- Introduces resource-level [versioning](https://www.mongodb.com/docs/atlas/api/versioned-api-overview.md#std-label-api-versioning-overview) in the Atlas Administration API.

- Provides [Go SDK](https://www.mongodb.com/docs/atlas/sdk.md#std-label-atlas-admin-sdk) to fetch or modify data from the Atlas Administration API.

- Introduces new [`Organization Billing Viewer`](https://www.mongodb.com/docs/atlas/reference/user-roles.md#mongodb-authrole-Organization-Billing-Viewer) [role](https://www.mongodb.com/docs/atlas/reference/user-roles.md#std-label-user-roles) to restrict billing access to authorized users.

- Supports an optional `federationSettingsId` parameter in the [createOneOrganization](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/group/endpoint-clusters) API (Application Programming Interface) endpoint to link an Atlas organization to an existing [federated access](https://www.mongodb.com/docs/atlas/security-oidc.md#std-label-oidc-authentication-authorization) configuration.

- Introduces fine-grained data modification and scalability improvements for time series data.

### 24 May 2023 Release

- Supports one new Azure (Microsoft Azure) [region:](https://www.mongodb.com/docs/atlas/reference/microsoft-azure.md#std-label-microsoft-azure)

  - `qatarcentral` (Doha, Qatar)

- Supports five new Google Cloud [regions:](https://www.mongodb.com/docs/atlas/reference/google-gcp.md#std-label-google-gcp)

  - `me-west1` (Tel Aviv, Israel)

  - `europe-west12` (Turin, Italy)

  - `me-central1` (Doha, Qatar)

  - `us-east5` (Columbus, OH, USA)

  - `us-south1` (Dallas, TX, USA)

- Sets the limit of unique [shard keys for Global Clusters](https://www.mongodb.com/docs/atlas/shard-global-collection.md#std-label-shard-global-collection) per Atlas [project](https://www.mongodb.com/docs/atlas/organizations-projects.md#std-label-projects) to 40. To learn more, see [Atlas Limits.](https://www.mongodb.com/docs/atlas/reference/limitations.md#std-label-atlas-limitations)

### 3 May 2023 Release

- Supports five new AWS (Amazon Web Services) [regions:](https://www.mongodb.com/docs/atlas/reference/amazon-aws.md#std-label-amazon-aws)

  - `ap-south-2` (Hyderabad, India)

  - `ap-southeast-4` (Melbourne, Victoria, Australia)

  - `eu-central-2` (Zurich, Switzerland)

  - `eu-south-2` (Spain)

  - `me-central-1` (UAE)

- Adds the ability to pull a source sharded cluster to an Atlas sharded cluster for source and destination clusters running MongoDB 6.0.5 or later. To learn more, see [Live Migrate a MongoDB 6.0.5 or Later Cluster into Atlas.](https://www.mongodb.com/docs/atlas/live-migration.md#std-label-c2c-pull-live-migration)

- Upgrades each of your clusters that run MongoDB 4.2 to MongoDB 4.4. MongoDB 4.2 reached end of life on 30 April 2023, according to the [MongoDB Support Policy](https://www.mongodb.com/support-policy?tck=docs). The upgrade to MongoDB 4.4 runs within your maintenance window if you [configured one in your project settings.](https://www.mongodb.com/docs/atlas/tutorial/manage-project-settings.md#std-label-atlas-modify-project-settings)

### 12 April 2023 Release

- Updates the default MongoDB version for all new Atlas clusters to MongoDB 6.0.

  - Automatically upgrades all free tier (`M0`) and shared tier (`M2` and `M5`) clusters to MongoDB 6.0.

- Supports enabling a [Backup Compliance Policy](https://www.mongodb.com/docs/atlas/backup/cloud-backup/backup-compliance-policy.md#std-label-backup-compliance-policy) to protect your backup data.

- Improves the [IP Access List](https://www.mongodb.com/docs/atlas/tutorial/manage-organizations.md#std-label-atlas-ui-ip-access-list) for the Atlas UI so that you can use the same IP access list to restrict API access to Atlas, and access to the Atlas UI.

- Supports user-defined metrics labels from Atlas to [Datadog.](https://www.mongodb.com/docs/atlas/tutorial/datadog-integration.md#std-label-datadog-integration)

### 22 March 2023 Release

- Supports the ability to live migrate the source clusters to Atlas destination clusters for replica sets running MongoDB 6.0.5 or later. To learn more, see [Live Migrate a MongoDB 6.0.5 or Later Cluster into Atlas.](https://www.mongodb.com/docs/atlas/live-migration.md#std-label-c2c-pull-live-migration)

### 1 March 2023 Release

- Introduces generally available Atlas integrations for AWS (Amazon Web Services) CloudFormation and the AWS (Amazon Web Services) Cloud Development Kit (CDK). To learn more, see [MongoDB Atlas Integrations for AWS CloudFormation and CDK are now Generally Available.](https://www.mongodb.com/blog/post/atlas-integrations-aws-cloud-formation-cdk-now-generally-available)

### 15 February 2023 Release

- Adds SCRAM-SHA-256 as the default authentication mechanism for database users in Atlas. To learn more, see [Configure Database Users.](https://www.mongodb.com/docs/atlas/security-add-mongodb-users.md#std-label-mongodb-users)

- Supports simulating an outage for Atlas for regions that contain a majority of database nodes, and reconfiguring a cluster from an unhealthy to a healthy state in the event of such an outage.

- Supports connecting to your database behind private endpoints with an optimized SRV connection string for sharded clusters.

- Adds a streamlined experience for users deploying their first Atlas database using templates for best practices.

- Adds EU region support for the PagerDuty integration.

### 25 January 2023 Release

Supports converting Shared clusters (`M0`, `M2`, `M5`) to Serverless instances.

## 2022 Releases

**Important:**

On 17 March 2022, MongoDB Atlas moved to Let's Encrypt as the new Certificate Authority for TLS (Transport Layer Security) certificates for `cloud.mongodb.com`. For more information, see [FAQ: Security.](https://www.mongodb.com/docs/atlas/reference/faq/security.md#std-label-faq-tls-ca)

### 14 December 2022 Release

- Adds the ability to configure some Atlas project limits using the [Projects Administration API resource.](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-updategroupinvites)

- Adds the ability to push live migrations of replica sets using private endpoints.

- Introduces [Quickly Navigate with Atlas Goto.](https://www.mongodb.com/docs/atlas/reference/atlas-go-to.md#std-label-atlas-go-to)

### 16 November 2022 Release

- Adds the ability to [simulate a regional outage](https://www.mongodb.com/docs/atlas/tutorial/test-resilience/simulate-regional-outage.md#std-label-test-outage) for Atlas.

### 26 October 2022 Release

- Introduces [Termination Protection](https://www.mongodb.com/docs/atlas/scale-cluster.md#std-label-scale-cluster-termination-protection) for clusters.

- Adds a [project setting](https://www.mongodb.com/docs/atlas/tutorial/manage-project-settings.md#std-label-atlas-modify-project-settings) that lets you configure some M40+ clusters with greater maximum storage than the standard limit.

- Adds the Set Oplog Size UI configuration setting. This setting allows you to set the [minimum retention window for Oplog entries](https://www.mongodb.com/docs/atlas/cluster-additional-settings.md#std-label-set-oplog-min-window). You can see the Set Oplog Size configuration setting in the UI only if you previously configured it for your cluster. For all new clusters, set the Minimum Oplog Window instead.

### 05 October 2022 Release

- Adds three more [Google Cloud](https://www.mongodb.com/docs/atlas/reference/google-gcp.md#std-label-google-gcp) regions:

  - `europe-west8` (Milan, Italy)

  - `europe-west9` (Paris, France)

  - `europe-southwest1` (Madrid, Spain)

- Adds the ability to automatically [copy backup snapshots to other regions.](https://www.mongodb.com/docs/atlas/backup/cloud-backup/snapshot-distribution.md#std-label-snapshot-distribution)

- Improves the [memory utilization calculation](https://www.mongodb.com/docs/atlas/cluster-autoscaling-compute-core.md#std-label-howitworks-scale-cluster-tier) used to auto-scale clusters.

### 14 September 2022 Release

- Introduces the Local NVMe SSD storage option in the Atlas UI for some dedicated clusters that run on Azure (Microsoft Azure). Locally attached  ephemeral [NVMe SSDs](https://www.mongodb.com/docs/atlas/nvme-storage.md#std-label-nvme-storage) offer the highest level of speed and performance. To learn more, see [NVMe storage.](https://www.mongodb.com/docs/atlas/nvme-storage.md#std-label-nvme-storage)

- Adds the `enableSharding` privilege to custom database roles.

- Adds the ability to set the [maximum lifetime](https://www.mongodb.com/docs/atlas/cluster-additional-settings/#set-transaction-lifetime) of multi-document transactions per cluster.

### 24 August 2022 Release

- Supports Azure Private Link for Serverless instances.

- Enhancements to the Atlas billing experience for [tax invoices.](https://www.mongodb.com/docs/atlas/billing/international-usage.md#std-label-atlas-international-tax)

### 3 August 2022 Release

- Introduces [analytics node tiers.](https://www.mongodb.com/docs/atlas/cluster-config/multi-cloud-distribution/#select-a-cluster-tier-for-your-analytics-nodes)

- Adds support for VPC peering for Prometheus monitoring integration.

- Adds support for VPC peering for [Live Migrate (Push).](https://www.mongodb.com/docs/atlas/import/migrate-from-com-rs/#support-for-vpc-peering-and-vpc-private-endpoints)

- Disallows Atlas clusters on MongoDB 5.0+ from configuring a default read concern of `available`.

### 19 July 2022 Release

- Introduces the General Availability of MongoDB 6.0.

### 01 June 2022 Release

- Supports [using GitHub credentials](https://www.mongodb.com/docs/atlas/tutorial/create-atlas-account.md#std-label-github-accounts) to sign in to MongoDB Cloud.

- Adds support for MongoDB 6.0 Release Candidate. Atlas will upgrade the cluster to the stable release version when it is generally available.

  To learn more about the changes in MongoDB 6.0, see the [Release Notes.](https://www.mongodb.com/docs/v6.0/release-notes/6.0/)

### 11 May 2022 Release

- Adds additional privileges to custom database roles.

- Adds the `OPLOG_REPLICATION_LAG_TIME` host measurement series to the [Measurements Administration API resource.](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-returnmeasurementsforonemongodbprocess)

- Updates PagerDuty integration to use the [PagerDuty Events API v2.](https://developer.pagerduty.com/docs/ZG9jOjExMDI5NTgw-events-api-v2-overview)

### 20 April 2022 Release

- Supports new AWS (Amazon Web Services) [region](https://www.mongodb.com/docs/atlas/reference/amazon-aws.md#std-label-amazon-aws): `ap-southeast-3` (Jakarta, Indonesia).

- Supports new Google Cloud [region](https://www.mongodb.com/docs/atlas/reference/google-gcp.md#std-label-google-gcp): `southamerica-west1` (Santiago, Chile).

- Supports new Azure (Microsoft Azure) [regions:](https://www.mongodb.com/docs/atlas/reference/microsoft-azure.md#std-label-microsoft-azure)

  - `australiacentral` (Canberra, Australia)

  - `australiacentral2` (Canberra, Australia)

  - `francesouth` (Marseille, France)

  - `norwaywest` (Stavanger, Norway)

  - `swedencentral` (Gävle, Sweden)

  - `swedensouth` (Staffanstorp, Sweden)

  - `southafricawest` (Cape Town, South Africa)

  - `brazilsoutheast` (Rio de Janeiro, Brazil)

  - `westus3` (Arizona, USA)

- Introduces deploying Low-CPU Atlas clusters into additional Google Cloud regions:

  - `europe-west3` (Frankfurt, Germany)

  - `europe-west6` (Zurich, Switzerland)

  - `northamerica-northeast1` (Montreal, Canada)

  - `northamerica-northeast2` (Toronto, Canada)

  - `asia-east2` (Hong Kong, China)

  - `asia-northeast2` (Osaka, Japan)

  - `asia-northeast3` (Seoul, South Korea)

  - `asia-southeast2` (Jakarta, Indonesia)

  - `europe-north1` (Finland)

  - `asia-south1` (Mumbai, India)

  - `southamerica-east1` (São Paulo, Brazil)

  - `us-west3` (Salt Lake City, UT, USA)

  - `us-west4` (Las Vegas, NV, USA)

- Spreads newly deployed clusters in the following Azure (Microsoft Azure) regions across three [availability zones:](https://www.mongodb.com/docs/atlas/reference/microsoft-azure.md#std-label-microsoft-azure-availability-zones)

  - `brazilsouth` (São Paulo, Brazil)

  - `eastasia` (Hong Kong, China)

  - `norwayeast` (Oslo, Norway)

  - `centralindia` (Pune, India)

  - `koreacentral` (Seoul, South Korea)

- Spreads newly deployed clusters in the following AWS (Amazon Web Services) regions across three [availability zones:](https://www.mongodb.com/docs/atlas/reference/amazon-aws.md#std-label-amazon-aws-availability-zones)

  - `ca-central-1` (Montreal, QC, Canada)

  - `ap-south-1` (Mumbai, India)

  - `ap-northeast-2` (Seoul, South Korea)

  - `sa-east-1` (São Paulo, Brazil)

  - `ap-northeast-1` (Tokyo, Japan)

- Supports [online archive data expiration](https://www.mongodb.com/docs/atlas/online-archive/configure-online-archive.md#std-label-config-online-archive). This feature is in preview.

- Fixes existing behavior where Metrics Chart only shows the duration for which data is available.

### 31 March 2022 Release

- Adds support for [upgrading shared tiers](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-upgradegroupsharedcluster) through the Atlas Administration API.

- Adds support for [managing project settings](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-updateprojectsettings) through the Atlas Administration API.

### 9 March 2022 Release

- Introduces a [metrics integration with Prometheus.](https://www.mongodb.com/docs/atlas/tutorial/prometheus-integration.md#std-label-prometheus-integration)

- Introduces a new [`Project Search Index Editor`](https://www.mongodb.com/docs/atlas/reference/user-roles.md#mongodb-authrole-Project-Search-Index-Editor) role to manage MongoDB Search indexes using the Atlas UI or Administration API.

- Introduces the ability to [configure Federated Authentication with the Atlas Administration API.](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/group/endpoint-federated-authentication)

- Introduces the [M140 and M250 cluster tiers in all GCP regions.](https://www.mongodb.com/docs/atlas/reference/google-gcp.md#std-label-google-gcp)

### 16 February 2022 Release

- Upgrades free (`M0`) and shared (`M2` and `M5`) clusters to MongoDB 5.0.

- Defaults new clusters to MongoDB 5.0.

### 26 January 2022 Release

- Adds support for the Toronto, Canada (`NORTH_AMERICA_NORTHEAST_2`) [Google Cloud region.](https://www.mongodb.com/docs/atlas/reference/google-gcp.md#std-label-google-gcp)

- Introduces an [alerts integration with Microsoft Teams.](https://www.mongodb.com/docs/atlas/tutorial/integrate-msft-teams.md#std-label-atlas-integrate-msft-teams)

- Increases the memory for new `M30` to `M200` for Google Cloud clusters.

### 19 January 2022 Release

- Adds support for [MongoDB 5.2.](https://www.mongodb.com/docs/manual/../v5.2/reference/versioning/#rapid-releases)

### 05 January 2022 Release

- Improves the credits table in the Cloud Billing console.

- Changes how the MongoDB Agent rotates `mongosqld` logs to copy and truncate.

## 2021 Releases

### 15 December 2021 Release

- Adds the ability to [link an AWS Billing Account to your MongoDB Atlas account.](https://www.mongodb.com/docs/atlas/billing/aws-self-serve-marketplace.md#std-label-aws-self-serve-marketplace)

### 2 December 2021 Release

- Adds the ability to assign a [built-in role](https://www.mongodb.com/docs/manual/reference/built-in-roles/), multiple [custom roles](https://www.mongodb.com/docs/atlas/security-add-mongodb-roles.md#std-label-mongodb-roles), and multiple specific privileges to a single database user.

- Introduces a new specific privilege, [killOpSession.](https://www.mongodb.com/docs/manual/reference/built-in-roles.md#std-label-atlas-specific-privileges)

- Adds the ability to [revoke temporary infrastructure access to MongoDB Support.](https://www.mongodb.com/docs/atlas/security-restrict-support-access.md#std-label-restrict-access)

- Changes the [default recipients for billing alerts](https://www.mongodb.com/docs/atlas/billing.md#std-label-atlas-billing-profile) if you don't provide a billing email address.

### 17 November 2021 Release

- Adds support for Google Private Service with [Atlas Private Endpoints](https://www.mongodb.com/docs/atlas/security-private-endpoint.md#std-label-private-endpoint-concepts) via the console.

- Introduces the ability to [export backup snapshots](https://www.mongodb.com/docs/atlas/backup/cloud-backup/export.md#std-label-cloud-provider-snapshot-export) to their own Amazon S3 (Simple Storage Service) buckets on-demand via the API (Application Programming Interface).

- Adds support for  collections for Atlas Online Archive.

### 11 November 2021 Release

- Adds support for [MongoDB 5.1.](https://www.mongodb.com/docs/manual/../v5.1/reference/versioning/#rapid-releases)

### 27 October 2021 Release

- Supports the use of Security Key and Biometrics as a [multi-factor authentication](https://www.mongodb.com/docs/atlas/security-multi-factor-authentication.md#std-label-atlas-enable-mfa) option.

- Supports [zstd](https://www.mongodb.com/docs/manual/reference/glossary/#std-term-zstd) as a compression standard for clusters on MongoDB 4.2 and later.

### 18 October 2021 Release

- Supports Free clusters and Flex clusters in the following regions:

  - AWS Tokyo (`ap-northeast-1`)

  - AWS Stockholm (`eu-north-1`)

  - AWS Bahrain (`me-south-1`)

  - Google Cloud Jakarta (`asia-southeast2`)

  - Google Cloud Seoul (`asia-northeast3`)

- Supports increased throughput for 4 TB volumes on Azure. The following Atlas clusters deployed to Azure now offer 16,000 IOPS (up from 7,500) and 500 MB/second throughput (up from 250 MB/second):

  - New clusters with 4 TB storage volumes.

  - Existing clusters that you scale up to 4 TB storage volumes.

### 06 October 2021 Release

- Supports Google Private Service with Atlas Private Endpoints via the API.

- Supports the following GCP regions:

  - `asia-south2` (Delhi, India)

  - `australia-southeast2` (Melbourne, Australia)

  - `europe-central2` (Warsaw, Poland)

- Adds support for [cluster tier auto-scaling](https://www.mongodb.com/docs/atlas/cluster-autoscaling.md#std-label-cluster-autoscaling) to low-CPU class clusters.

- Enables [cluster tier auto-scaling](https://www.mongodb.com/docs/atlas/cluster-autoscaling.md#std-label-cluster-autoscaling) by default for all new Atlas clusters created via the web interface.

- Supports using Live Migration from Ops Manager or Cloud Manager for MongoDB deployments running MongoDB 5.0.

- Introduces metrics alerts for Atlas serverless instances.

- For [Cross-Organization Billing](https://www.mongodb.com/docs/atlas/billing.md#std-label-cross-org-billing) customers, Atlas now allocates subscription charges across all linked organizations in proportion to spend.

### 15 September 2021 Release

- Supports Osaka, Japan (ap-northeast-3) AWS region.

- Introduces serverless instances into additional GCP regions:

  - Iowa (CENTRAL\_US)

  - Belgium (WESTERN\_EUROPE)

- Introduces serverless instances into additional AWS regions:

  - Oregon (US\_WEST\_2)

  - Mumbai (AP\_SOUTH\_1)

  - Sydney (AP\_SOUTHEAST\_2)

- Adds 10 second granularity cluster metrics for all dedicated clusters in projects with at least one `M40+` cluster.

- Adds support for time series collections in Data Explorer and Query Profiler.

- Introduces the ability to create new time series collections and build secondary indexes from the UI (User Interface).

- Introduces the ability to visualize slow queries in times series collections.

- Introduces the ability to deploy Free clusters using the [create](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-creategroupcluster) endpoint.

### 25 August 2021 Release

- Introduces Serverless instances into the following Azure regions:

  - Virginia (US\_EAST\_2)

  - Netherlands (EUROPE\_WEST)

- Adds metrics that report maximum observed values, in 60-second intervals, for all hardware metrics.

- Adds the ability to specify [Sort](https://www.mongodb.com/docs/manual/reference/method/cursor.sort/), [Project](https://www.mongodb.com/docs/manual/tutorial/project-fields-from-query-results/), and [Collation](https://www.mongodb.com/docs/manual/reference/collation/) query options when you [query your data](https://www.mongodb.com/docs/atlas/atlas-ui/documents.md#std-label-atlas-ui-view-documents) using the Atlas UI.

- Adds the ability for a user with the [`Project Cluster Manager`](https://www.mongodb.com/docs/atlas/reference/user-roles.md#mongodb-authrole-Project-Cluster-Manager) role to [test failover.](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-testfailoverforonecluster)

### 03 August 2021 Release

- Increases the maximum number of provisioned IOPS for clusters `M140` and up on AWS (Amazon Web Services) to 64,000 IOPS.

- Introduces [embedded data visualizations](https://www.mongodb.com/docs/atlas/billing.md#std-label-billing-visualizations) on the Billing Overview page and within each invoice.

- Lowers data transfer rates within the following AWS (Amazon Web Services) regions:

  - Tokyo

  - Sydney

  - Bahrain

  - São Paulo

- Spreads newly deployed clusters in the South Central US Azure (Microsoft Azure) region across three availability zones.

- Introduces the ability to set an Atlas user account to be granted the [`Project Owner`](https://www.mongodb.com/docs/atlas/reference/user-roles.md#mongodb-authrole-Project-Owner) role on a specified project [via the API.](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-creategroup)

- Removes IP Whitelist resources. The [IP Access List](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/group/endpoint-project-ip-access-list) resource replaces the whitelist resource. We encourage you to update your applications to use this new resource.

- Removes the API Key Whitelist endpoints. The [API Key Access List](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/group/endpoint-programmatic-api-keys) endpoints replace the whitelist endpoints. We encourage you to update your applications to use these new endpoints.

- Introduces email verification for all new Atlas user registrations.

### 13 July 2021 Release

- Introduces the general availability of MongoDB 5.0, which includes support for:

  - Time Series collections,

  - Live Re-Sharding,

  - the Versioned API (Application Programming Interface),

  - Client Side Field Level Encryption via AWS (Amazon Web Services) KMS (Key Management Service), Google Cloud KMS (Key Management Service) and Azure Key Vault,

  - and more.

- Introduces Serverless instances as a new cluster option in Atlas, available in preview.

- Introduces the general availability of the new [MongoDB Shell.](https://www.mongodb.com/docs/mongodb-shell/)

- Updates the [Atlas Uptime SLA](https://www.mongodb.com/cloud/atlas/sla) to apply to `M10+` clusters.

- Introduces [MongoDB Atlas for Government](https://www.mongodb.com/docs/atlas/government/), approved as FedRAMP Ready for Agency Authorization in AWS (Amazon Web Services) GovCloud (US) and AWS (Amazon Web Services) US East/West regions.

- Introduces the ability to [deploy and Manage MongoDB Atlas from AWS CloudFormation](https://www.mongodb.com/blog/post/deploy-manage-mongodb-atlas-aws-cloud-formation?utm_campaign=cloudformation\&utm_source=aws\&utm_medium=public_registry_blog) using the newly generally available [AWS CloudFormation Public Registry.](https://aws.amazon.com/about-aws/whats-new/2021/06/announcing-a-new-public-registry-for-aws-cloudformation/)

- Introduces new hardware-level metrics for Disk Queue Depth.

### 23 June 2021 Release

- Removes Personal API keys. Personal API Keys reached End of Life (EOL) on March 1, 2021. Communications sent beginning 2 years before this date notified users. We encourage you to use [Programmatic API Keys.](https://www.mongodb.com/docs/atlas/configure-api-access.md#std-label-about-org-api-keys)

### 11 May 2021 Release

- Introduces a search tester UI to run queries and see results for [MongoDB Search.](https://www.mongodb.com/docs/search.md#std-label-fts-top-ref)

- Introduces Atlas [Global Clusters](https://www.mongodb.com/docs/atlas/shard-global-collection.md#std-label-de-shard-collection-for-global-writes) support for using a unique compound index as a shard key and using a compound shard with a hashed second field.

- Introduces the ability for Data Federation to target cluster [analytics nodes](https://www.mongodb.com/docs/atlas/cluster-config/multi-cloud-distribution.md#std-label-deploy-analytics-nodes) for federated queries.

### 21 April 2021 Release

- Adds more IOPS and more consistent throughput to standard storage for Atlas clusters on AWS (Amazon Web Services) at no extra cost.

- Introduces trial version of the [MongoDB Atlas Kubernetes Operator.](https://www.mongodb.com/docs/atlas/api.md#std-label-atlas-programmatic-access-ak8so-overview)

- Adds an easy [MongoDB CLI quickstart command](https://www.mongodb.com/docs/mongocli/stable/quick-start/#configure-an-service-cluster) to get started with Atlas.

### 30 March 2021 Release

- Supports using Realm in multi-cloud clusters.

### 09 March 2021 Release

- Introduces a new Data Federation onboarding experience.

- Adds API (Application Programming Interface) support for multi-cloud clusters.

- Incorporates database and collection name drop-down menus in the MongoDB Search [index builder.](https://www.mongodb.com/docs/search/tutorial.md#std-label-fts-tutorial-ref)

- Supports recommendations to remove redundant indexes in [Monitor and Improve Slow Queries with the Performance Advisor.](https://www.mongodb.com/docs/atlas/performance-advisor.md#std-label-performance-advisor)

- Adds alert options for Disk IOPS and Disk Latency on Atlas.

- Disables the ability to deploy new MongoDB 3.6 clusters.

- Adds the ability to proactively change a cluster's TLS certificate root CA in order to test readiness ahead of the Let's Encrypt planned root CA change from IdenTrust to ISRG. All Atlas clusters' certificates will be migrated to the ISRG root CA between May and September of this year.

### 17 February 2021 Release

- Introduces additional Asia Pacific Live Migrations regions in Singapore, Mumbai, and Tokyo.

- Makes the M400 NVMe (non-volatile memory express) cluster tier available in all major AWS (Amazon Web Services) regions.

- Enhances Maintenance Windows:

  - Can auto-defer maintenance by one week.

  - Displays the current and target maintenance database version when maintenance includes a version upgrade.

- Spreads newly deployed clusters in the following Azure regions across three availability zones:

  - Germany West Central

  - South Africa North

  - Australia East

- Supports cluster tier auto-scaling for multi-cloud clusters.

- Improves Data Explorer load times.

### 26 January 2021 Release

- Introduces private network access for [multi-cloud clusters.](https://www.mongodb.com/docs/atlas/cluster-config/multi-cloud-distribution.md#std-label-create-cluster-multi-region)

- Atlas Free clusters and Shared clusters (**M2**/**M5**) upgraded to MongoDB 4.4.

- Defaults new clusters to MongoDB 4.4.

- Introduces custom archiving rules for Atlas [Online Archive.](https://www.mongodb.com/docs/atlas/online-archive/overview.md#std-label-online-archive-overview)

- Introduces the ability to use an AWS (Amazon Web Services) IAM (Identity and Access Management) role to authorize Atlas to access:

  - AWS (Amazon Web Services) KMS (Key Management Service) encryption keys for customer key management, or

  - S3 (Simple Storage Service) buckets for federated database instances.

- Introduces the ability to peer to Atlas VPCs on Google Cloud with a smaller CIDR (Classless Inter-Domain Routing) block. When you create the network peering container using the Atlas [API](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-creategrouppeer), you can specify a CIDR (Classless Inter-Domain Routing) block between `/21` and `/24`, inclusive, instead of the default, `/18`.

- Adds the ability to specify an AWS (Amazon Web Services) ARN (Amazon Resource Name) with a compound path when you create an AWS (Amazon Web Services) IAM-authenticated [database user.](https://www.mongodb.com/docs/atlas/security-add-mongodb-users.md#std-label-mongodb-users)

### 06 January 2021 Release

- Changes the cluster-level navigation UI so that MongoDB Search is now a top level tab.

- Introduces a visual editor for [creating](https://www.mongodb.com/docs/search/indexes/manage-indexes.md#std-label-ref-create-index) a MongoDB Search index.

- Allows users of the BI Connector for Atlas to download [BI Connector](https://www.mongodb.com/docs/bi-connector/current/) logs.

## 2020 Releases

### 15 December 2020 Release

- Introduces an optional connection string for Atlas Online Archive that enables querying of archived data only (instead of the union of cluster and archive data).

- Enables Multi-Cloud Clusters to be used with the following:

  - [Global Clusters](https://www.mongodb.com/docs/atlas/global-clusters.md#std-label-global-clusters)

  - [Bring Your Own Key Management Service (KMS) for Encryption at Rest](https://www.mongodb.com/docs/atlas/security-kms-encryption.md#std-label-security-kms-encryption)

  - [Low-CPU cluster tiers](https://www.mongodb.com/docs/atlas/customize-storage.md#std-label-storage-class-low-cpu-ui)

- Introduces improvements to the Billing Invoice Summary table including a summary of usage by top line product categories.

- Introduces Voice and SMS (short message service) Factors as options for use with Okta MFA (multi-factor authentication).

### 30 November 2020 Release

- Supports Customer Federation Role Mappings for users of [Identity Federation with SAML.](https://www.mongodb.com/docs/atlas/security/federated-authentication.md#std-label-atlas-federated-authentication)

- Supports passwordless [X.509 authentication](https://www.mongodb.com/docs/atlas/security-self-managed-x509.md#std-label-self-managed-x509) for database users on `M0`, `M2`, and `M5` clusters.

- Releases Atlas [Online Archive](https://www.mongodb.com/docs/atlas/online-archive/overview.md#std-label-online-archive-overview) to general availability.

### 23 November 2020 Release

- Offers self-serve customers the option to sign up for Atlas Pro support.

- Introduces [Low-CPU clusters](https://www.mongodb.com/docs/atlas/customize-storage.md#std-label-storage-class-ui) into additional Google Cloud regions: `us-east1` (South Carolina), `us-east4` (Virginia), and `australia-southeast1` (Sydney).

- Introduces availability zones for new clusters in the Azure Canada Central region.

- Introduces a new project setting for advanced multi-region [private endpoint](https://www.mongodb.com/docs/atlas/security-configure-private-endpoints.md#std-label-private-endpoint) use.

  - The project setting requires that all clusters in a project be sharded clusters. When enabled, customers are able to configure multiple private endpoints in multiple regions and connect via regionalized connection strings.

  - When this setting is disabled (the default), only a single private endpoint can be created per region for a multi-region project. (For a single region project, multiple private endpoints have always been supported.)

- Updates terminology for API Access List management. Introduces API Access List for Programmatic API Keys and deprecates [API whitelist.](https://www.mongodb.com/docs/atlas/configure-api-access.md#std-label-enable-api-access-list)

### 3 November 2020 Release

- Introduces [multi-cloud clusters](https://www.mongodb.com/docs/atlas/cluster-config/multi-cloud-distribution.md#std-label-create-cluster-multi-region) and the ability to move clusters between cloud providers.

- [Online Archive](https://www.mongodb.com/docs/atlas/online-archive/configure-online-archive.md#std-label-config-online-archive) now supports using a nested field for the archiving date and for the customer-chosen query fields.

- Introduces the ability to use the Okta Verify mobile app for [multi-factor authentication.](https://www.mongodb.com/docs/atlas/security-multi-factor-authentication.md#std-label-atlas-enable-mfa)

### 13 October 2020 Release

- Supports Azure (Microsoft Azure) Private Link with Atlas [Private Endpoints.](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/group/endpoint-private-endpoint-services)

- Improved filtering for the [Activity Feed.](https://www.mongodb.com/docs/atlas/tutorial/activity-feed.md#std-label-activity-feed)

- Optimizes [slow query logging](https://www.mongodb.com/docs/atlas/performance-advisor.md#std-label-pa-slow-queries) by automatically adjusting the slowMS threshold based on the workload to capture more slow queries.

- Introduces a feedback button for Index Suggestions in the [Performance Advisor.](https://www.mongodb.com/docs/atlas/performance-advisor.md#std-label-pa-slow-queries)

### 22 September 2020 Release

- Supports the following AWS (Amazon Web Services) [regions:](https://www.mongodb.com/docs/atlas/reference/amazon-aws.md#std-label-amazon-aws)

  - `af-south-1` (Cape Town, South Africa)

  - `eu-south-1` (Milan, Italy)

- Supports the following Google Cloud [regions:](https://www.mongodb.com/docs/atlas/reference/google-gcp.md#std-label-google-gcp)

  - `asia-southeast2` (Jakarta, Indonesia)

  - `uswest3` (Las Vegas, NV, USA)

  - `uswest4` (Salt Lake City, UT, USA)

- Supports the following Azure (Microsoft Azure) [regions:](https://www.mongodb.com/docs/atlas/reference/microsoft-azure.md#std-label-microsoft-azure)

  - `westcentralus` (Wyoming, USA)

  - `germanynorth` (Berlin, Germany)

- Updates terminology for Atlas cluster firewall management. Introduces [IP Access List](https://www.mongodb.com/docs/atlas/security/ip-access-list.md#std-label-add-to-access-list) and deprecates "IP Whitelist".

- Introduces new host-level monitoring metrics for total memory, total memory free and total swap used.

### 01 September 2020 Release

- Reduces cluster pricing and introduces new storage options for Atlas on Azure:

  - M10 clusters include 8 GB of storage

  - M20 clusters include 16 GB of storage

  - M40 clusters include 64 GB of storage

- Allows you to scope database users to one or more specific clusters and Data Lakes in an Atlas project.

#### Atlas Data Lake

Introduces easier authorization management for S3 access:

- Provides a centralized UI to authorize and view AWS (Amazon Web Services) IAM (Identity and Access Management) roles and associated Data Lakes under the Atlas Project Integrations.

- Allows you to re-use an existing AWS (Amazon Web Services) IAM (Identity and Access Management) role when granting access to a new Atlas Data Lake.

### 12 August 2020 Release

- Enhances [Performance Advisor and Query Profiler](https://www.mongodb.com/docs/atlas/performance-advisor.md#std-label-performance-advisor) with higher volume log ingestion.

- Improves user experience with the [Real Time Performance Panel](https://www.mongodb.com/docs/atlas/real-time-performance-panel.md#std-label-real-time-metrics-status-tab), including one-minute history views.

- Introduces predefined `getLastErrorModes` to enable multi-region write concern.

### 30 July 2020 Release

- Introduces general availability of MongoDB 4.4.

### 21 July 2020 Release

- [Cloud Backups](https://www.mongodb.com/docs/atlas/backup/cloud-backup/overview.md#std-label-backup-cloud-provider) on Azure now use incremental snapshots.

- Introduces [Low-CPU Cluster Tiers](https://www.mongodb.com/docs/atlas/customize-storage.md#std-label-storage-class-ui) on Azure.

### 24 June 2020 Release

- Introduces alerts for [Performance Advisor](https://www.mongodb.com/docs/atlas/performance-advisor.md#std-label-performance-advisor) recommendations.

### 02 June 2020 Release

- Renames ["Cloud Provider Snapshots"](https://www.mongodb.com/docs/atlas/backup/cloud-backup/overview.md#std-label-backup-cloud-provider) to "Cloud Backup".

- Renames ["Cloud Provider Snapshots with Point in Time Restore"](https://www.mongodb.com/docs/atlas/backup/cloud-backup/dedicated-cluster-backup.md#std-label-pit-restore) to "Continuous Cloud Backup".

- Introduces Low-CPU [Cluster Tiers](https://www.mongodb.com/docs/atlas/manage-clusters.md#std-label-create-cluster-instance) on Google Cloud in select regions.

### 12 May 2020 Release

- Introduces [Cross-Org Billing](https://www.mongodb.com/docs/atlas/billing.md#std-label-cross-org-billing) for customers on annual subscriptions.

- Changes default for new Atlas cluster deployments to TLS (Transport Layer Security) 1.2 from TLS (Transport Layer Security) 1.1.

- Adds Atlas Search support for geospatial search queries and autocomplete features.

### 22 April 2020 Release

- Redesigns the MongoDB Cloud navigation.

- Introduces [schema suggestions](https://www.mongodb.com/docs/atlas/performance-advisor.md#std-label-schema-suggestions) in Performance Advisor and Data Explorer.

- Reduces the price of NVMe (non-volatile memory express) storage for AWS (Amazon Web Services) clusters.

- Supports the following [advanced federation options](https://www.mongodb.com/docs/atlas/security/federation-advanced-options.md#std-label-fed-auth-advanced) for customers who use SAML (Security Assertion Markup Language)-based single sign-on:

  - Restrict organization membership

  - Restrict access by domain

  - Bypass single sign-on

- Removes legacy Old Backups as an option for new Google Cloud- and Azure (Microsoft Azure)-backed clusters. New Google Cloud- and Azure (Microsoft Azure)-backed clusters use [Cloud Backups](https://www.mongodb.com/docs/atlas/backup/cloud-backup/overview.md#std-label-backup-cloud-provider) for backup.

### 31 March 2020 Release

- Supports [multiple connection strings](https://www.mongodb.com/docs/atlas/reference/faq/connection-changes.md#std-label-conn-string-options) to the same cluster:

  - Supports deploying a multi-region Atlas cluster on Azure (Microsoft Azure) and connecting to it using VNet peering.

  - Supports using Realm to connect to an Atlas cluster that uses VPC (Virtual Private Cloud) peering on Google Cloud or VNet peering on Azure.

  - Supports using MongoDB Charts to connect to an Atlas cluster that uses VPC (Virtual Private Cloud) peering on Google Cloud or VNet peering on Azure.

  - Supports using Live Migration to migrate to an Atlas cluster where VPC (Virtual Private Cloud) peering on GCP or VNet peering on Azure is enabled.

  - Supports connecting from public IP using a special connection string to an Atlas cluster on Google Cloud or Azure that is using peering.

  - Supports connecting to an Atlas cluster over an AWS (Amazon Web Services) VPC (Virtual Private Cloud) peering connection where you use a custom DNS (Domain Name System) provider (and AWS (Amazon Web Services)'s built in split horizon DNS (Domain Name System) cannot be used) and a special connection string for private IP.

- Supports M0 Free clusters and M2/M5 clusters in the Google Cloud Mumbai region.

### 19 March 2020 Release

- `M10` and `M20` cluster tiers now support [Atlas Search](https://www.mongodb.com/docs/search.md#std-label-fts-top-ref). All cluster tiers running MongoDB version 4.2 and higher can use Atlas Search.

### 10 March 2020 Release

- Supports the Google Cloud Seoul region.

- Supports the following Azure (Microsoft Azure) regions:

  - Azure Norway East

  - Azure Switzerland West: This non-standard Azure region should be used as a secondary disaster recovery region for Switzerland North.

  - Azure UAE Central: This non-standard Azure region should be used secondary disaster recovery region for UAE North.

- Supports [Continuous Cloud Backups](https://www.mongodb.com/docs/atlas/backup/cloud-backup/dedicated-cluster-backup.md#std-label-pit-restore) for Google Cloud and Azure backups.

- Defaults new clusters to MongoDB 4.2.

- Displays a review change modal to users after making edits to a cluster.

### 18 February 2020 Release

- Supports "Click-to-Create" [Create Suggested Indexes.](https://www.mongodb.com/docs/atlas/performance-advisor.md#std-label-pa-create-suggested-indexes)

- Supports MongoDB 4.2 on AWS (Amazon Web Services) using Cloud Backups with Continuous Cloud Backup restores.

- Transitions customers with Old Backups automatically to Cloud Backups when upgrading from 4.0 to 4.2.

- Increases maximum storage to memory ratio:

  | Cluster Tiers | Old Max Storage Ratio | New Max Storage Ratio |
  | --- | --- | --- |
  | M10 - M40 | 50:1 | 60:1 |
  | M50+ cluster tiers | 100:1 | 120:1 |

- Increases number of connections to M10 and M20 tiers.

  | Cluster Tiers | Old Connections | New Connections |
  | --- | --- | --- |
  | M10 | 750 | 1,500 |
  | M20 | 1,500 | 3,000 |

- Starts port numbers from 1024 instead of 1 on Atlas Private Endpoints on AWS (Amazon Web Services) cluster nodes.

**Starting week of 24 February:**

- Scales cluster to next cluster tier (from M30 to M40 for example) to continue storage scaling when the cluster:

  - Has enabled storage auto-scaling, and

  - Approaches the cluster tier's maximum storage level

### 04 February 2020 Release

- Supports using Google authentication for MongoDB Cloud user login.

- Introduces [account.mongodb.com](https://account.mongodb.com/account/login): a unified login experience for MongoDB Cloud, Support, JIRA, and Feedback.

### 28 January 2020 Release

- Removes Old Backup as a backup option for new AWS (Amazon Web Services)-backed clusters. Newly deployed AWS (Amazon Web Services)-backed clusters use [Cloud Backups](https://www.mongodb.com/docs/atlas/backup/cloud-backup/overview.md#std-label-backup-cloud-provider) for backup.

- Provides customers with [project-level maintenance windows](https://www.mongodb.com/docs/atlas/tutorial/manage-project-settings.md#std-label-atlas-modify-project-settings) enabled with ability to receive the 72-hour alert notification in their configured alerts destination.

### 07 January 2020 Release

- Modifies behavior so that clusters enter a terminal state after customers revoke MongoDB Atlas encryption keys that they manage with AWS (Amazon Web Services) KMS (Key Management Service), Google Cloud KMS (Key Management Service), or Azure (Microsoft Azure) Key Vault.

- Provides ability to manage [AWS PrivateLink via API.](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/group/endpoint-private-endpoint-services)

## 2019 Releases

### 10 December 2019 Release

- Supports `M0` Free clusters and `M2/M5` Shared clusters in the Google Cloud Japan (Tokyo) and Azure (Microsoft Azure) Canada Central (Toronto) regions.

- Introduces [Atlas Triggers integration with Amazon EventBridge.](https://www.mongodb.com/docs/atlas/atlas-ui/triggers/aws-eventbridge.md#std-label-atlas-aws-eventbridge)

- Introduces [Identity Federation with SAML.](https://www.mongodb.com/docs/atlas/security/federated-authentication.md#std-label-atlas-federated-authentication)

- Supports higher maximum connection limits for new cluster deployments on select cluster tiers:

  - `M10` lifted from 350 to 1,500

  - `M20` lifted from 700 to 3,000

  - `M30` lifted from 2,000 to 3,000

  - `M40` lifted from 4,000 to 6,000

### 18 November 2019 Release

- Supports [Private Endpoints with AWS PrivateLink.](https://www.mongodb.com/docs/atlas/security-private-endpoint.md#std-label-private-endpoint-concepts)

- Supports "Passwordless" X.509 authentication for database users. You can [Configure Database Users](https://www.mongodb.com/docs/atlas/security-add-mongodb-users.md#std-label-mongodb-users) to use Atlas-managed X.509 authentication, or you can [Set up Self-Managed X.509.](https://www.mongodb.com/docs/atlas/security-self-managed-x509.md#std-label-self-managed-x509)

- Enhancements to index recommendations in [Performance Advisor.](https://www.mongodb.com/docs/atlas/performance-advisor/index-ranking.md#std-label-pa-index-ranking)

- Enables always-on database-level authentication [access auditing](https://www.mongodb.com/docs/atlas/access-tracking.md#std-label-access-tracking) for dedicated clusters.

- Enables API management for [third party service integrations](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/group/endpoint-third-party-integrations) like DataDog and Slack.

- Enables API management for AWS security group IDs on the Atlas [project IP access list](https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/group/endpoint-project-ip-access-list) when using VPC peering.

- Introduces the `humanReadable` field to webhook alert notifications. This field contains a human-readable description of the alert.

- Includes new guides for configuring Atlas to authenticate and authorize users from third-party LDAP providers:

  - [Configure User Authentication and Authorization with Okta LDAP Interface](https://www.mongodb.com/docs/atlas/security-ldaps-okta.md#std-label-security-ldaps-okta)

  - [Configure User Authentication and Authorization with OneLogin VLDAP](https://www.mongodb.com/docs/atlas/security-ldaps-onelogin.md#std-label-security-ldaps-onelogin)

- [Billing invoices](https://www.mongodb.com/docs/atlas/billing/invoices.md#std-label-view-download-current-invoice) now show usage by project in the Summary by Project section.

### 23 October 2019 Release

- Supports the following Azure (Microsoft Azure) regions:

  - Germany West Central

  - Switzerland North

- Supports `M0` Free clusters and `M2`/`M5` Shared clusters in the Google Cloud Brazil (São Paulo) region.

- Supports `M0` Free clusters in the AWS (Amazon Web Services) Syndey region.

- Enables faster [restores from Cloud Backup backups.](https://www.mongodb.com/docs/atlas/backup/cloud-backup/restore-from-snapshot.md#std-label-restore-from-snapshot)

### 01 October 2019 Release

- Introduces [compute auto-scaling](https://www.mongodb.com/docs/atlas/cluster-autoscaling.md#std-label-cluster-autoscaling) in public preview.

- Enhances Integrations interface for third party services.

- Introduces EU destinations for DataDog and Opsgenie integrations.

- Supports the official [Terraform MongoDB Atlas Provider.](https://www.terraform.io/docs/providers/mongodbatlas/)

- Supports the [MongoDB Atlas Open Service Broker](https://www.mongodb.com/docs/atlas-open-service-broker/current/) for Kubernetes.

- Introduces [Continuous Cloud Backup (PITR)](https://www.mongodb.com/docs/atlas/backup/cloud-backup/dedicated-cluster-backup.md#std-label-pit-restore) available for clusters using AWS (Amazon Web Services) [Cloud Backups.](https://www.mongodb.com/docs/atlas/backup/cloud-backup/overview.md#std-label-backup-cloud-provider)

- Increases throughput for M2 & M5 cluster tiers.

### 10 September 2019 Release

- Introduces the [Query Profiler](https://www.mongodb.com/docs/atlas/tutorial/query-profiler.md#std-label-profile-database) for `M10+` clusters.

- Newly deployed MongoDB Atlas clusters in the following Azure regions will be spread across availability zones:

  - Central US

  - East US

  - East US 2

  - West US 2

  - France Central

  - North Europe

  - UK South

  - West Europe

  - Japan East

  - Southeast Asia

  Pre-existing clusters, and clusters in all other Azure other regions will continue to be deployed in *Availability Sets*.

- Internal Realm/Charts-created database users and IP access list entries no longer show in the Atlas console.

- MongoDB Cloud billing authenticates credit cards for customers in the European Economic Area in compliance with the second Payment Services Directive (PSD2). To learn more about Strong Customer Authentication, see [Strong Customer Authentication (SCA) Changes.](https://www.mongodb.com/docs/atlas/billing/international-usage.md#std-label-sca-changes)

### 20 August 2019 Release

- Supports the AWS (Amazon Web Services) Bahrain region.

- Changes the preferred region in a multi-region cluster without requiring a rolling resync.

- Adds key-value pair labels to cluster resources in the Public API.

### 30 July 2019 Release

- Supports the Azure United Arab Emirates North region.

- Introduces `M80` general class cluster tier on AWS (Amazon Web Services) offering next-gen infrastructure. This replaces the more expensive `M100`.

- Removes `M100` cluster tier on AWS (Amazon Web Services) as an option for new cluster deployments.

- Disables the ability to create new Personal API (Application Programming Interface) Keys. These keys are deprecated. Use [Programmatic API Keys](https://www.mongodb.com/docs/atlas/configure-api-access.md#std-label-about-project-api-keys) to access the Cloud Manager API (Application Programming Interface).

### 09 July 2019 Release

- Enables free daily backups for M2 and M5 clusters.

- Unifies the login experience: accounts for MongoDB Cloud, Support, and JIRA use the same credentials.

- Adds new project-level role [`Project Cluster Manager`](https://www.mongodb.com/docs/atlas/reference/user-roles.md#mongodb-authrole-Project-Cluster-Manager). This role allows operators to scale clusters but not allow those operators to:

  - Terminate clusters,

  - Change the security configuration changes, or

  - Access data.

- Allows deploy single-shard sharded clusters in Atlas.

### 18 June 2019 Release

- Supports MongoDB 4.2.

- Supports `$searchBeta`.

  - Includes Memory, CPU, and Disk Usage [monitoring](https://www.mongodb.com/docs/atlas/monitor-cluster-metrics.md#std-label-monitor-cluster-metrics). For more information, see [Performance Considerations.](https://www.mongodb.com/docs/search/performance/overview.md#std-label-perf-ref)

  - Includes alerts for Memory.

  - Requires MongoDB 4.2.

- Introduces Atlas Data Federation on-demand query service.

- Supports [Cloud Backups](https://www.mongodb.com/docs/atlas/backup/cloud-backup/overview.md#std-label-backup-cloud-provider) for 4.2 replica sets.

- Supports Encryption at Rest for snapshots.

- Added [Aggregation Pipeline Builder](https://www.mongodb.com/docs/atlas/atlas-ui/create-agg-pipeline.md#std-label-atlas-ui-agg-pipeline) to the [Atlas UI.](https://www.mongodb.com/docs/atlas/atlas-ui.md#std-label-atlas-ui)

### 29 May 2019 Release

- Support for Google Cloud Osaka region.

- Support to search for organization or project names that are one character long.

### 07 May 2019 Release

- [Cloud Backups](https://www.mongodb.com/docs/atlas/backup/cloud-backup/overview.md#std-label-backup-cloud-provider) are now available for Google Cloud-backed clusters.

- Atlas clusters can now use [Google Cloud KMS for encryption at rest.](https://www.mongodb.com/docs/atlas/security-gcp-kms.md#std-label-security-gcp-kms)

- Atlas clusters now have a new MongoDB configuration option that allows agents to continue connecting even if you have exceeded the maximum number of connections. For example, this means that Atlas continues to gather monitoring data after reaching the maximum number of connections. This change affects all new Atlas clusters. Existing Atlas clusters are affected the next time you request a configuration change to a cluster.

- Atlas projects may now use the [Cloud Backups](https://www.mongodb.com/docs/atlas/backup/cloud-backup/overview.md#std-label-backup-cloud-provider)

  backup method. An Atlas project supports multiple backup types among clusters within that project. You must terminate the existing backup method before switching between backup methods for an Atlas cluster.

- Enhanced left-hand navigation.

### 16 April 2019 Release

- Supports Microsoft Azure VNet [peering.](https://www.mongodb.com/docs/atlas/security-vpc-peering.md#std-label-vpc-peering)

- Can load [sample data](https://www.mongodb.com/docs/atlas/import/load-sample-data.md#std-label-load-sample-data) into an Atlas cluster.

- Supports the [Microsoft Azure](https://www.mongodb.com/docs/atlas/reference/microsoft-azure.md#std-label-microsoft-azure) South Africa North region.

- Supports the [Google Cloud Platform](https://www.mongodb.com/docs/atlas/reference/google-gcp.md#std-label-google-gcp) Zurich region.

- Offers self-serve customers option to sign up for a [support package.](https://www.mongodb.com/docs/atlas/support.md#std-label-atlas-support)

### 26 March 2019 Release

- Atlas clusters can re-use public IP addresses when replaced in the same region.

- Can configure backup schedule and retention for Snapshots Backup.

- AWS (Amazon Web Services) EC2 Capacity for all cluster tiers in all regions and availability zones is visible via the Atlas Admin UI.

### 05 March 2019 Release

- UX improvements to the cluster Connect modal.

- Most server replacements get initial data from a disk snapshot of the primary instead of an initial sync.

- Support for new Shared cluster regions:

  - AWS

    - `eu-central-1` (`M2/M5`)

    - `eu-west-1` (`M0`)

    - `us-west-2` (`M0`)

  - Azure

    - `northeurope` (`M0`)

    - `westus` (`M0/M2/M5`)

- Cloud Backups for Geo-sharded clusters.

### 13 February 2019 Release

- Supports Google Cloud Peering.

- Introduces Analytics Nodes. These are similar to read-only nodes but this special node type makes use of replica set tags to let you target workloads to specific secondaries.

- Support for AWS (Amazon Web Services) Stockholm region. With this region comes a new largest cluster, `M700`.

- Atlas on [Azure](https://www.mongodb.com/docs/atlas/reference/microsoft-azure.md#std-label-microsoft-azure) 2.0.

  - `M10`, `M80`, and `M200` clusters are now supported in all regions. The `M90` tier is going to be removed shortly.

  - Pricing reductions in most regions.

  - All [Azure](https://www.mongodb.com/docs/atlas/reference/microsoft-azure.md#std-label-microsoft-azure) clusters have been migrated to latest generation hardware.

### 23 January 2019 Release

- Optimizes safe cluster upgrades after failure (no user-facing components, internal Atlas planner optimizations).

- Allows creation of API Keys that are scoped to an organization and are not tied to a human.

- Credit cards will be authorized for a small amount ($1.00) to reduce the risk of failed charges.

- Users can now remove themselves from a project.

### 01 January 2019 Release

- Optimizes automated rollout to ensure that rollouts happen within 1 U.S. East business day for non-maintenance-window projects.

- Provides more visibility to maintenance timing in the administration user interface.

- Supports On-Demand [Cloud Backups.](https://www.mongodb.com/docs/atlas/backup/cloud-backup/overview.md#std-label-backup-cloud-provider)

## 2018 Releases

### 04 December 2018 Release

- Allow users to set when they would prefer to start Atlas [maintenance.](https://www.mongodb.com/docs/atlas/tutorial/manage-project-settings.md#std-label-atlas-modify-project-settings)

- Support [NVMe storage.](https://www.mongodb.com/docs/atlas/scale-cluster.md#std-label-scale-cluster-instance)

- Create and manage [custom roles](https://www.mongodb.com/docs/atlas/security-add-mongodb-roles.md#std-label-mongodb-roles) for database users.

- Can peer across regions.

### 13 November 2018 Release

- Improved the Cluster Connect experience.

- Support for sharded clusters for Snapshot Backup in both AWS (Amazon Web Services) and Azure.

- Support for new GCP regions:

  - Finland

  - Los Angeles

  - Hong Kong

### 24 October 2018 Release

- Improved experience for connecting to cluster.

- Can now set advanced configuration options when deploying the Business Intelligence Connector.

- Can restrict MongoDB employee access to their Atlas servers.

- Can use Snapshot Backups for sharded clusters AWS and Azure as private preview.

- Can now create rolling indexes via Data Explorer.

### 04 October 2018 Release

- Ability for Project Owners to disable the use of Data Explorer for their Project.

### 11 September 2018 Release

- Encrypted Storage Engine available with Azure KeyVault integration

- Data Explorer Available for Atlas Shared clusters (M0/M2/M5)

- Public API: Ability to perform point in time automated restores

- Send project alert notifications to organization members by role
