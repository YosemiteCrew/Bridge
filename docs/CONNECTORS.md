# Connector delivery

R1 implements the minimum versioned [mission and effect contract](ARCHITECTURE.md) and the approved GitHub and GitLab operations. Use loopback fixtures only. Enterprise connectors first provide read-only, source-linked results. Keep writes as reviewable proposals until the permission, version, acknowledgment and audit tests pass.

Each adapter declares provider API revision, objects, read and proposed-write scopes, tenant, identity, cursor lifetime, rate limits, deletion behavior, destination version and idempotency semantics. Verify incremental sync against a full reconciliation. Stop on revocation, ambiguous delivery or data classification conflict. Recheck access at render and commit. No cross-tenant index or implicit scope upgrade.

| Work | Source and first contract |
| --- | --- |
| BR-114 | [Graph permissions](https://learn.microsoft.com/en-us/graph/permissions-overview) and [Teams change notifications](https://learn.microsoft.com/en-us/graph/teams-changenotifications-chatmessage). Separate Teams, Outlook, OneDrive and SharePoint access |
| BR-115–116 | [Jira](https://developer.atlassian.com/cloud/jira/platform/oauth-2-3lo-apps/) and [Confluence](https://developer.atlassian.com/cloud/confluence/oauth-2-3lo-apps/). Preserve site, issue transition and page version |
| BR-117–118 | [GitHub Apps](https://docs.github.com/en/apps/creating-github-apps/about-creating-github-apps/deciding-when-to-build-a-github-app) and [GitLab events](https://docs.gitlab.com/user/project/integrations/webhooks/). Retain exact installation or project boundary |
| BR-119–120 | [Slack](https://docs.slack.dev/apis/events-api/) and [Workspace](https://developers.google.com/workspace/drive/api/guides/about-sdk). Respect channel and shared-drive access |
| BR-121–123 | [Salesforce replay](https://developer.salesforce.com/docs/platform/pub-sub-api/guide/event-message-durability.html), [SAP](https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/ddb476591113422c98116a80d108e2cc.html) and [ServiceNow](https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html). Verify field visibility and role separation |
| BR-124–126 | [S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html), [Azure Blob](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-change-feed) and [Cloud Storage](https://docs.cloud.google.com/storage/docs/pubsub-notifications). Preserve object generation, deduplicate events and repair missing ranges |

For each adapter run allowed, denied, revoked, throttled, expired cursor, duplicate event, partial response and conflicting version cases. A local fixture cannot establish a production entitlement.
