# R2 · Governed integrations

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-112

**Register read-only enterprise connectors**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P0 · wave 19 · planned · connectors/registry

**Dependents** BR-113, BR-114, BR-115, BR-116, BR-117, BR-118, BR-119, BR-120, BR-121, BR-122, BR-123, BR-124, BR-125, BR-126

**Write scope** `spec/connectors/registry.md`, `tests/acceptance/BR-112/`, `crates/bridge-connectors/src/registry.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-107](../../docs/backlog/r1-release.md#br-107). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Implement manifest versioning, delegated identity, minimum scopes, tenant partitioning, provenance, pagination and revocation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/registry.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-112-P · Run one common fixture suite across separate fake tenants and compare source links, freshness and redaction.
- [ ] BR-112-N · Reject unauthorized scope expansion, forged provenance and stale continuation tokens.
- [ ] BR-112-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-112/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-113

**Control external write proposals**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P0 · wave 21 · planned · connectors/proposals

**Dependents** BR-114, BR-115, BR-116, BR-117, BR-118, BR-119, BR-120, BR-121, BR-122, BR-123, BR-124, BR-125, BR-126, BR-134, BR-145

**Write scope** `spec/connectors/proposals.md`, `tests/acceptance/BR-113/`, `crates/bridge-connectors/src/proposals.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-109](../../docs/backlog/r2-factory.md#br-109). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Bind an exact diff, principal, destination, expiry, policy and expected version to a one-use approval and receipt. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/proposals.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-113-P · Simulate preview, change, renewed consent, submission and reconciliation on a disposable adapter.
- [ ] BR-113-N · A changed destination or expired preview must have zero effects. Ambiguous acceptance stays pending.
- [ ] BR-113-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-113/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-114

**Qualify Teams and Microsoft 365 adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P2 · wave 22 · planned · connectors/teams

**Dependents** None in this snapshot

**Write scope** `spec/connectors/teams.md`, `tests/acceptance/BR-114/`, `crates/bridge-connectors/src/teams.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map Teams thread and Outlook event with OneDrive and SharePoint sources to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/teams.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-114-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-114-N · Exercise missed notification and delta resync. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-114-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-114/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-115

**Qualify Jira adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P2 · wave 22 · planned · connectors/jira

**Dependents** None in this snapshot

**Write scope** `spec/connectors/jira.md`, `tests/acceptance/BR-115/`, `crates/bridge-connectors/src/jira.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map issue, transition and worklog proposal to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/jira.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-115-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-115-N · Exercise invalid transition and changed workflow. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-115-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-115/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-116

**Qualify Confluence adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P2 · wave 22 · planned · connectors/confluence

**Dependents** None in this snapshot

**Write scope** `spec/connectors/confluence.md`, `tests/acceptance/BR-116/`, `crates/bridge-connectors/src/confluence.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map versioned page, attachments and cited edits to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/confluence.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-116-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-116-N · Exercise restricted child and conflicting page version. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-116-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-116/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-117

**Qualify GitHub adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P2 · wave 22 · planned · connectors/github-app

**Dependents** BR-146

**Write scope** `spec/connectors/github-app.md`, `tests/acceptance/BR-117/`, `crates/bridge-connectors/src/github_app.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map installation-scoped checks, PR review and change proposal to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/github-app.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-117-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-117-N · Exercise installation removal and duplicate delivery. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-117-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-117/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-118

**Qualify GitLab adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P2 · wave 22 · planned · connectors/gitlab-events

**Dependents** BR-146

**Write scope** `spec/connectors/gitlab-events.md`, `tests/acceptance/BR-118/`, `crates/bridge-connectors/src/gitlab_events.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map project events, pipelines and discussion draft to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/gitlab-events.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-118-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-118-N · Exercise stale MR head and redelivered event. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-118-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-118/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-119

**Qualify Slack adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P2 · wave 22 · planned · connectors/slack

**Dependents** None in this snapshot

**Write scope** `spec/connectors/slack.md`, `tests/acceptance/BR-119/`, `crates/bridge-connectors/src/slack.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map thread context, event cursor and draft reply to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/slack.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-119-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-119-N · Exercise channel removal and retried event. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-119-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-119/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-120

**Qualify Google Workspace adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P2 · wave 22 · planned · connectors/workspace

**Dependents** None in this snapshot

**Write scope** `spec/connectors/workspace.md`, `tests/acceptance/BR-120/`, `crates/bridge-connectors/src/workspace.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map Gmail thread, Calendar invitation, Drive version and Docs edits to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/workspace.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-120-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-120-N · Exercise shared-drive boundary and revoked file access. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-120-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-120/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-121

**Qualify Salesforce CRM adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P2 · wave 22 · planned · connectors/crm

**Dependents** None in this snapshot

**Write scope** `spec/connectors/crm.md`, `tests/acceptance/BR-121/`, `crates/bridge-connectors/src/crm.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map record, permission-filtered fields and change feed to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/crm.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-121-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-121-N · Exercise expired replay window and field denial. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-121-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-121/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-122

**Qualify SAP ERP adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P2 · wave 22 · planned · connectors/erp

**Dependents** None in this snapshot

**Write scope** `spec/connectors/erp.md`, `tests/acceptance/BR-122/`, `crates/bridge-connectors/src/erp.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map authorized business object and staged correction to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/erp.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-122-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-122-N · Exercise closed accounting period and missing segregation of duties. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-122-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-122/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-123

**Qualify ServiceNow ITSM adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P3 · wave 22 · planned · connectors/itsm

**Dependents** None in this snapshot

**Write scope** `spec/connectors/itsm.md`, `tests/acceptance/BR-123/`, `crates/bridge-connectors/src/itsm.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map incident, change request and approval state to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/itsm.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-123-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-123-N · Exercise approval reset and concurrent state transition. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-123-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-123/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-124

**Qualify AWS and S3 adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P3 · wave 22 · planned · connectors/s3

**Dependents** None in this snapshot

**Write scope** `spec/connectors/s3.md`, `tests/acceptance/BR-124/`, `crates/bridge-connectors/src/s3.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map object version, event audit and storage proposal to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/s3.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-124-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-124-N · Exercise duplicate notification and changed object version. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-124-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-124/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-125

**Qualify Azure and Blob Storage adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P3 · wave 22 · planned · connectors/azure

**Dependents** None in this snapshot

**Write scope** `spec/connectors/azure.md`, `tests/acceptance/BR-125/`, `crates/bridge-connectors/src/azure.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map change feed checkpoint, object version and metadata to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/azure.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-125-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-125-N · Exercise expired cursor and resource access loss. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-125-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-125/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-126

**Qualify Google Cloud Storage adapter**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P3 · wave 22 · planned · connectors/gcs

**Dependents** None in this snapshot

**Write scope** `spec/connectors/gcs.md`, `tests/acceptance/BR-126/`, `crates/bridge-connectors/src/gcs.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-112](../../docs/backlog/r2-connectors.md#br-112), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A27 Connectors · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Mock tenant and provider-specific permission matrix.

**Output** Map generation-aware object events and proposed copy to normalized reads and a reviewable proposal. Lock exact scope names and provider version before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/gcs.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-126-P · Replay one complete page chain, incremental sync and synthetic approved proposal with independent provider-state readback.
- [ ] BR-126-N · Exercise duplicate notification and overwritten generation. Deny unauthorized writes and re-establish a known cursor before continuing.
- [ ] BR-126-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-126/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Integrations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

