# R1 · Providers, protocols and extensions

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-051

**Resolve models and capabilities offline**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 8 · blocked · providers/catalog

**Dependents** BR-052

**Write scope** `spec/providers/catalog.md`, `tests/acceptance/BR-051/`, `crates/bridge-providers/src/catalog.rs`

**Exclusive group** scope/providers. No claim or execution authority is granted.

**Prerequisites** [BR-012](../../docs/backlog/r1-baseline.md#br-012), [BR-019](../../docs/backlog/r1-core.md#br-019), [BR-024](../../docs/backlog/r1-core.md#br-024). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/ai/src/api-registry.ts) · A21 Routing · [docs/PROVIDER-ENTITLEMENTS.md](../../docs/PROVIDER-ENTITLEMENTS.md) · Offline synthetic routes and separate eligibility review.

**Output** Load bundled records, overlays, aliases, model roles, effort, pricing metadata and deprecations from versioned snapshots. Record the boundary, changes, explicit exclusions and case IDs in `spec/providers/catalog.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-051-P · Compare cold and cached role choices across every provider slice and override layer.
- [ ] BR-051-N · Reject stale IDs and conflicting limits without silent provider substitution.
- [ ] BR-051-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-051/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Provider interoperability owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-052

**Enforce provider route preflight**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 10 · blocked · providers/eligibility

**Dependents** BR-053, BR-068, BR-073, BR-076, BR-079

**Write scope** `spec/providers/eligibility.md`, `tests/acceptance/BR-052/`, `crates/bridge-providers/src/eligibility.rs`

**Exclusive group** scope/providers. No claim or execution authority is granted.

**Prerequisites** [BR-051](../../docs/backlog/r1-interfaces.md#br-051), [BR-030](../../docs/backlog/r1-core.md#br-030). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/ai/src/api-registry.ts) · A21 Routing · [docs/PROVIDER-ENTITLEMENTS.md](../../docs/PROVIDER-ENTITLEMENTS.md) · Offline synthetic routes and separate eligibility review.

**Output** Represent auth mechanism, principal, runtime, policy revision and billing proof separately for every auth record. Record the boundary, changes, explicit exclusions and case IDs in `spec/providers/eligibility.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-052-P · Run the four inert route cases in PROVIDER-ENTITLEMENTS and verify request counters and decisions.
- [ ] BR-052-N · Stop unknown billing, conflicting inherited credentials and interactive-only schedules before dispatch.
- [ ] BR-052-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-052/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Provider interoperability owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-053

**Verify transport adapters against local peers**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 11 · blocked · providers/adapters

**Dependents** BR-054

**Write scope** `spec/providers/adapters.md`, `tests/acceptance/BR-053/`, `crates/bridge-providers/src/adapters.rs`

**Exclusive group** scope/providers. No claim or execution authority is granted.

**Prerequisites** [BR-052](../../docs/backlog/r1-interfaces.md#br-052), [BR-025](../../docs/backlog/r1-core.md#br-025). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/ai/src/api-registry.ts) · A21 Routing · [docs/PROVIDER-ENTITLEMENTS.md](../../docs/PROVIDER-ENTITLEMENTS.md) · Offline synthetic routes and separate eligibility review.

**Output** Provide a separate contract case for each API ID and mapping with stream, usage, errors and tool calls. Record the boundary, changes, explicit exclusions and case IDs in `spec/providers/adapters.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-053-P · Replay each transport against a loopback peer including split UTF-8 and observed service tier.
- [ ] BR-053-N · Hold unknown frames, absent tool schema support and duplicate terminal messages.
- [ ] BR-053-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-053/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Provider interoperability owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-054

**Reconcile retries and accounting**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · providers/recovery

**Dependents** BR-067, BR-085, BR-090

**Write scope** `spec/providers/recovery.md`, `tests/acceptance/BR-054/`, `crates/bridge-providers/src/recovery.rs`

**Exclusive group** scope/providers. No claim or execution authority is granted.

**Prerequisites** [BR-053](../../docs/backlog/r1-interfaces.md#br-053), [BR-026](../../docs/backlog/r1-core.md#br-026), [BR-027](../../docs/backlog/r1-core.md#br-027). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/ai/src/api-registry.ts) · A21 Routing · [docs/PROVIDER-ENTITLEMENTS.md](../../docs/PROVIDER-ENTITLEMENTS.md) · Offline synthetic routes and separate eligibility review.

**Output** Scope quotas, token budgets, idempotency and cancellation per route and mission. Journal retries and resumed usage. Record the boundary, changes, explicit exclusions and case IDs in `spec/providers/recovery.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-054-P · Replay transient failures and a lane pause while unrelated peers finish exactly once.
- [ ] BR-054-N · Do not replay side effects or switch to metered capacity after a timeout.
- [ ] BR-054-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-054/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Provider interoperability owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-055

**Negotiate RPC framing and version limits**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 8 · blocked · protocol/rpc-wire

**Dependents** BR-056, BR-059

**Write scope** `spec/protocol/rpc-wire.md`, `tests/acceptance/BR-055/`, `crates/bridge-protocol/src/rpc_wire.rs`

**Exclusive group** scope/protocol. No claim or execution authority is granted.

**Prerequisites** [BR-008](../../docs/backlog/r1-baseline.md#br-008), [BR-022](../../docs/backlog/r1-core.md#br-022), [BR-024](../../docs/backlog/r1-core.md#br-024). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/modes/rpc/wire/rpc-wire.schema.json) · A22 RPC · [docs/PARITY.md](../../docs/PARITY.md) · Local wire fixtures and pinned independent clients.

**Output** Implement ready v1, v2 negotiation, JSON lines, chunk and page boundaries and diagnostic separation. Record the boundary, changes, explicit exclusions and case IDs in `spec/protocol/rpc-wire.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-055-P · Compare exact and adjacent 1 MiB frames and 64 MiB reassembly with upstream Unicode fixtures.
- [ ] BR-055-N · Fail incomplete, duplicate, interleaved and oversized cases per protocol without corrupting later messages.
- [ ] BR-055-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-055/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Protocol owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-056

**Dispatch RPC and order settlement events**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · protocol/rpc-commands

**Dependents** BR-057, BR-058

**Write scope** `spec/protocol/rpc-commands.md`, `tests/acceptance/BR-056/`, `crates/bridge-protocol/src/rpc_commands.rs`

**Exclusive group** scope/protocol. No claim or execution authority is granted.

**Prerequisites** [BR-055](../../docs/backlog/r1-interfaces.md#br-055), [BR-025](../../docs/backlog/r1-core.md#br-025), [BR-028](../../docs/backlog/r1-core.md#br-028). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/modes/rpc/wire/rpc-wire.schema.json) · A22 RPC · [docs/PARITY.md](../../docs/PARITY.md) · Local wire fixtures and pinned independent clients.

**Output** Map every schema verb, payload, response and event variant to a state transition and terminal obligation. Record the boundary, changes, explicit exclusions and case IDs in `spec/protocol/rpc-commands.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-056-P · Replay all 79 verbs including local no-invocation, queued abort, yield and deferred settlement.
- [ ] BR-056-N · Reject stale cursors and unknown IDs. Admission must never imply successful completion.
- [ ] BR-056-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-056/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Protocol owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-057

**Bridge RPC UI and host capabilities**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 11 · blocked · protocol/rpc-host

**Dependents** BR-058, BR-064, BR-077, BR-081

**Write scope** `spec/protocol/rpc-host.md`, `tests/acceptance/BR-057/`, `crates/bridge-protocol/src/rpc_host.rs`

**Exclusive group** scope/protocol. No claim or execution authority is granted.

**Prerequisites** [BR-056](../../docs/backlog/r1-interfaces.md#br-056), [BR-029](../../docs/backlog/r1-core.md#br-029), [BR-030](../../docs/backlog/r1-core.md#br-030). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/modes/rpc/wire/rpc-wire.schema.json) · A22 RPC · [docs/PARITY.md](../../docs/PARITY.md) · Local wire fixtures and pinned independent clients.

**Output** Pair UI requests, host tools, URI callbacks, permissions, live and dictation events with request IDs. Record the boundary, changes, explicit exclusions and case IDs in `spec/protocol/rpc-host.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-057-P · Exercise every UI variant, user refusal, absent UI and host disconnect at a prompt.
- [ ] BR-057-N · Never apply a late approval to the next request or expose hidden host tools.
- [ ] BR-057-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-057/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Protocol owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-058

**Run independent SDK consumers**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · protocol/clients

**Dependents** BR-098, BR-099, BR-100, BR-101, BR-102, BR-103, BR-104, BR-105

**Write scope** `spec/protocol/clients.md`, `tests/acceptance/BR-058/`

**Exclusive group** scope/protocol. No claim or execution authority is granted.

**Prerequisites** [BR-056](../../docs/backlog/r1-interfaces.md#br-056), [BR-057](../../docs/backlog/r1-interfaces.md#br-057). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/modes/rpc/wire/rpc-wire.schema.json) · A22 RPC · [docs/PARITY.md](../../docs/PARITY.md) · Local wire fixtures and pinned independent clients.

**Output** Define pinned Rust, Python, Go and TypeScript consumer builds, event snapshots and compatibility adapters. Record the boundary, changes, explicit exclusions and case IDs in `spec/protocol/clients.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-058-P · Drive the same session through every consumer and compare normalized deltas, cancellation and state.
- [ ] BR-058-N · Hold a release when only the server's generated client passes or a consumer fixture is unavailable.
- [ ] BR-058-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-058/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Protocol owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-059

**Implement ACP session lifecycle**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · protocol/acp-sessions

**Dependents** BR-060

**Write scope** `spec/protocol/acp-sessions.md`, `tests/acceptance/BR-059/`, `crates/bridge-protocol/src/acp_sessions.rs`

**Exclusive group** scope/protocol. No claim or execution authority is granted.

**Prerequisites** [BR-055](../../docs/backlog/r1-interfaces.md#br-055), [BR-016](../../docs/backlog/r1-core.md#br-016), [BR-030](../../docs/backlog/r1-core.md#br-030). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/utils/src/acp/protocol.ts) · A23 Peer protocols · [docs/PARITY.md](../../docs/PARITY.md) · Two-sided ACP and MCP mocks, declared revisions.

**Output** Preserve protocol v1 initialization, advertised auth, session list, load, resume, fork, close, title and mode changes. Record the boundary, changes, explicit exclusions and case IDs in `spec/protocol/acp-sessions.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-059-P · Switch sessions before rename and compare target identity with the independent client.
- [ ] BR-059-N · Reject stale session IDs, unsupported negotiation and context leakage across sessions.
- [ ] BR-059-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-059/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Protocol owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-060

**Cover ACP updates and client requests**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 11 · blocked · protocol/acp-updates

**Dependents** BR-106

**Write scope** `spec/protocol/acp-updates.md`, `tests/acceptance/BR-060/`, `crates/bridge-protocol/src/acp_updates.rs`

**Exclusive group** scope/protocol. No claim or execution authority is granted.

**Prerequisites** [BR-059](../../docs/backlog/r1-interfaces.md#br-059), [BR-025](../../docs/backlog/r1-core.md#br-025), [BR-032](../../docs/backlog/r1-tools.md#br-032). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/utils/src/acp/protocol.ts) · A23 Peer protocols · [docs/PARITY.md](../../docs/PARITY.md) · Two-sided ACP and MCP mocks, declared revisions.

**Output** Map both directions, embedded content, steering, permission, terminal and file callbacks and streamed updates. Record the boundary, changes, explicit exclusions and case IDs in `spec/protocol/acp-updates.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-060-P · Record all 24 method names and 11 update kinds against a separate peer.
- [ ] BR-060-N · Withhold capability when client refuses it. Ensure cancellation terminates pending callbacks.
- [ ] BR-060-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-060/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Protocol owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-061

**Negotiate MCP transports and lifecycle**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · protocol/mcp-host

**Dependents** BR-062

**Write scope** `spec/protocol/mcp-host.md`, `tests/acceptance/BR-061/`, `crates/bridge-protocol/src/mcp_host.rs`

**Exclusive group** scope/protocol. No claim or execution authority is granted.

**Prerequisites** [BR-013](../../docs/backlog/r1-baseline.md#br-013), [BR-019](../../docs/backlog/r1-core.md#br-019), [BR-038](../../docs/backlog/r1-tools.md#br-038). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/utils/src/acp/protocol.ts) · A23 Peer protocols · [docs/PARITY.md](../../docs/PARITY.md) · Two-sided ACP and MCP mocks, declared revisions.

**Output** Cover stdio and supported remote transports, legacy negotiation, lifecycle, auth expiry and pool teardown. Record the boundary, changes, explicit exclusions and case IDs in `spec/protocol/mcp-host.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-061-P · Boot and release two mock clients with independent permissions under both pinned revisions.
- [ ] BR-061-N · Refuse mismatched scope and prevent credentials or sessions crossing process leases.
- [ ] BR-061-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-061/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Protocol owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-062

**Expose MCP tools, resources and prompts**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 13 · blocked · protocol/mcp-surfaces

**Dependents** BR-106

**Write scope** `spec/protocol/mcp-surfaces.md`, `tests/acceptance/BR-062/`, `crates/bridge-protocol/src/mcp_surfaces.rs`

**Exclusive group** scope/protocol. No claim or execution authority is granted.

**Prerequisites** [BR-061](../../docs/backlog/r1-interfaces.md#br-061), [BR-029](../../docs/backlog/r1-core.md#br-029), [BR-030](../../docs/backlog/r1-core.md#br-030). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/utils/src/acp/protocol.ts) · A23 Peer protocols · [docs/PARITY.md](../../docs/PARITY.md) · Two-sided ACP and MCP mocks, declared revisions.

**Output** Bind discovery, subscriptions, progress, input-required, resource reads and prompt arguments to typed effects. Record the boundary, changes, explicit exclusions and case IDs in `spec/protocol/mcp-surfaces.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-062-P · Replay schema change and resubscription during tool execution with permission renewal.
- [ ] BR-062-N · Reject an expired grant, unknown resource and result after cancellation.
- [ ] BR-062-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-062/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Protocol owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-063

**Restore extension registration and hooks**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · extensions/registry

**Dependents** BR-064, BR-065

**Write scope** `spec/extensions/registry.md`, `tests/acceptance/BR-063/`, `crates/bridge-extensions/src/registry.rs`

**Exclusive group** scope/extensions. No claim or execution authority is granted.

**Prerequisites** [BR-021](../../docs/backlog/r1-core.md#br-021), [BR-029](../../docs/backlog/r1-core.md#br-029), [BR-030](../../docs/backlog/r1-core.md#br-030). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/tools/registry.ts) · A16 Policy · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Explicit capability and revocation fixtures.

**Output** Load ordered event handlers, custom commands, tools, renderers and scoped settings under a typed host ABI. Record the boundary, changes, explicit exclusions and case IDs in `spec/extensions/registry.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-063-P · Replay order, override, reload and unload with two synthetic extensions.
- [ ] BR-063-N · Reject incompatible manifests and double registration without stale hooks.
- [ ] BR-063-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-063/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Policy owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-064

**Isolate guest extension compatibility**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 13 · blocked · extensions/guest

**Dependents** BR-106

**Write scope** `spec/extensions/guest.md`, `tests/acceptance/BR-064/`, `crates/bridge-extensions/src/guest.rs`

**Exclusive group** scope/extensions. No claim or execution authority is granted.

**Prerequisites** [BR-063](../../docs/backlog/r1-interfaces.md#br-063), [BR-040](../../docs/backlog/r1-tools.md#br-040), [BR-057](../../docs/backlog/r1-interfaces.md#br-057). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/tools/registry.ts) · A16 Policy · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Explicit capability and revocation fixtures.

**Output** Provide a versioned out-of-process JS or TS guest adapter and explicit unsupported API list. Keep control in Rust. Record the boundary, changes, explicit exclusions and case IDs in `spec/extensions/guest.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-064-P · Run pinned minimal consumer examples for every approved guest surface and repeat core smoke without a guest.
- [ ] BR-064-N · Disable a crashed guest, preserve session recovery and deny ambient privileges.
- [ ] BR-064-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-064/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Policy owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-065

**Resolve skills, prompts and package lifecycle**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 11 · blocked · extensions/packages

**Dependents** BR-079, BR-089

**Write scope** `spec/extensions/packages.md`, `tests/acceptance/BR-065/`, `crates/bridge-extensions/src/packages.rs`

**Exclusive group** scope/extensions. No claim or execution authority is granted.

**Prerequisites** [BR-063](../../docs/backlog/r1-interfaces.md#br-063), [BR-002](../../docs/backlog/r1-baseline.md#br-002), [BR-021](../../docs/backlog/r1-core.md#br-021). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/tools/registry.ts) · A16 Policy · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Explicit capability and revocation fixtures.

**Output** Cover discovery precedence, selectors, install, inspect, update, disable, remove and marketplace metadata in a fixture registry. Record the boundary, changes, explicit exclusions and case IDs in `spec/extensions/packages.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-065-P · Compare hidden skill upgrade, prompt expansion and duplicate name precedence.
- [ ] BR-065-N · Refuse unreviewed package effects and roll back an interrupted upgrade.
- [ ] BR-065-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-065/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Policy owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

