# R1 · Durable core and routing

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-014

**Implement durable session records and recovery**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 5 · blocked · session/journal

**Dependents** BR-015, BR-016, BR-017, BR-023, BR-024, BR-078, BR-085

**Write scope** `spec/session/journal.md`, `tests/acceptance/BR-014/`, `crates/bridge-session/src/journal.rs`

**Exclusive group** scope/session. No claim or execution authority is granted.

**Prerequisites** [BR-008](../../docs/backlog/r1-baseline.md#br-008), [BR-009](../../docs/backlog/r1-baseline.md#br-009), [BR-010](../../docs/backlog/r1-baseline.md#br-010). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/session.md) · A04 Sessions · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Disposable profiles, deterministic clock, disk and memory modes.

**Output** Map the v3 header, title slot and entry variants to a Rust-owned journal and derived index. Record the boundary, changes, explicit exclusions and case IDs in `spec/session/journal.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-014-P · Reopen persisted and memory-only session fixtures with exact leaf, event count and usage.
- [ ] BR-014-N · Handle torn final entry, disk full and conflicting writer without losing the prior durable state.
- [ ] BR-014-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-014/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Storage owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-015

**Import and migrate session copies**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 6 · blocked · session/migrations

**Dependents** BR-018, BR-027

**Write scope** `spec/session/migrations.md`, `tests/acceptance/BR-015/`, `crates/bridge-session/src/migrations.rs`

**Exclusive group** scope/session. No claim or execution authority is granted.

**Prerequisites** [BR-014](../../docs/backlog/r1-core.md#br-014). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/session.md) · A04 Sessions · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Disposable profiles, deterministic clock, disk and memory modes.

**Output** Support consented v1, v2 and v3 imports plus supported foreign transcript formats with a reversible migration ledger. Record the boundary, changes, explicit exclusions and case IDs in `spec/session/migrations.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-015-P · Reopen converted copies twice and compare branch structure, text, attachments and attribution.
- [ ] BR-015-N · Leave the original intact on unknown schema, invalid encoding or missing content.
- [ ] BR-015-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-015/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Storage owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-016

**Restore branch, fork and history operations**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 6 · blocked · session/tree

**Dependents** BR-018, BR-028, BR-050, BR-059

**Write scope** `spec/session/tree.md`, `tests/acceptance/BR-016/`, `crates/bridge-session/src/tree.rs`

**Exclusive group** scope/session. No claim or execution authority is granted.

**Prerequisites** [BR-014](../../docs/backlog/r1-core.md#br-014). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/session.md) · A04 Sessions · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Disposable profiles, deterministic clock, disk and memory modes.

**Output** Support tree navigation, labels, title, resume, restore, continue, pin, move, fork and recent history. Record the boundary, changes, explicit exclusions and case IDs in `spec/session/tree.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-016-P · Select a prior node, fork and append a late usage entry without switching the original active leaf.
- [ ] BR-016-N · Reject an unresolved entry or foreign lease without altering either branch.
- [ ] BR-016-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-016/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Storage owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-017

**Separate blob storage from session artifacts**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 6 · blocked · session/artifacts

**Dependents** BR-018, BR-027, BR-032, BR-072, BR-076

**Write scope** `spec/session/artifacts.md`, `tests/acceptance/BR-017/`, `crates/bridge-session/src/artifacts.rs`

**Exclusive group** scope/session. No claim or execution authority is granted.

**Prerequisites** [BR-014](../../docs/backlog/r1-core.md#br-014), [BR-011](../../docs/backlog/r1-baseline.md#br-011). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/session.md) · A04 Sessions · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Disposable profiles, deterministic clock, disk and memory modes.

**Output** Implement content references, session spills, agent results, truncation, rehydration and scoped cleanup. Record the boundary, changes, explicit exclusions and case IDs in `spec/session/artifacts.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-017-P · Fork and move a session with large text and shared binary fixtures and verify reference ownership.
- [ ] BR-017-N · Missing or revoked data must remain unavailable after garbage collection and restore.
- [ ] BR-017-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-017/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Storage owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-018

**Preserve session maintenance and export**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 7 · blocked · session/transfer

**Dependents** BR-083

**Write scope** `spec/session/transfer.md`, `tests/acceptance/BR-018/`, `crates/bridge-session/src/transfer.rs`

**Exclusive group** scope/session. No claim or execution authority is granted.

**Prerequisites** [BR-015](../../docs/backlog/r1-core.md#br-015), [BR-016](../../docs/backlog/r1-core.md#br-016), [BR-017](../../docs/backlog/r1-core.md#br-017). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/session.md) · A04 Sessions · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Disposable profiles, deterministic clock, disk and memory modes.

**Output** Cover pack, unpack, render, anonymize, local export, archive, deletion and retention semantics. Record the boundary, changes, explicit exclusions and case IDs in `spec/session/transfer.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-018-P · Round-trip a synthetic multi-agent archive and compare redacted output to a hand-built manifest.
- [ ] BR-018-N · Reject path escape, invalid archive identity and unauthorized disclosure.
- [ ] BR-018-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-018/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Storage owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-019

**Resolve configuration and workspace trust**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 6 · blocked · config/resolution

**Dependents** BR-020, BR-021, BR-022, BR-029, BR-051, BR-061, BR-078, BR-085, BR-086

**Write scope** `spec/config/resolution.md`, `tests/acceptance/BR-019/`, `crates/bridge-config/src/resolution.rs`

**Exclusive group** scope/config. No claim or execution authority is granted.

**Prerequisites** [BR-008](../../docs/backlog/r1-baseline.md#br-008), [BR-009](../../docs/backlog/r1-baseline.md#br-009), [BR-011](../../docs/backlog/r1-baseline.md#br-011). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/config/all-settings.ts) · A03 Configuration · [docs/PARITY.md](../../docs/PARITY.md) · Clean and upgraded profile roots with explicit trust modes.

**Output** Implement profile, XDG, project and legacy roots, ordered merge, scope selection and origin reporting. Record the boundary, changes, explicit exclusions and case IDs in `spec/config/resolution.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-019-P · Conflicting definitions resolve to the specified first-key or settings-merge winner.
- [ ] BR-019-N · Untrusted project input must never enable executable content or grant wider roots.
- [ ] BR-019-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-019/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Configuration owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-020

**Cover setting types, defaults and environment precedence**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 7 · blocked · config/settings

**Dependents** BR-106

**Write scope** `spec/config/settings.md`, `tests/acceptance/BR-020/`, `crates/bridge-config/src/settings.rs`

**Exclusive group** scope/config. No claim or execution authority is granted.

**Prerequisites** [BR-019](../../docs/backlog/r1-core.md#br-019). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/config/all-settings.ts) · A03 Configuration · [docs/PARITY.md](../../docs/PARITY.md) · Clean and upgraded profile roots with explicit trust modes.

**Output** Account for literal settings, generated toggles, reset controls, overlays, validation and migration. Record the boundary, changes, explicit exclusions and case IDs in `spec/config/settings.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-020-P · Enumerate all 731 keys with a default or contextual rule and test unset, override and restore.
- [ ] BR-020-N · Reject malformed settings and prevent scope changes from overriding a stronger denial.
- [ ] BR-020-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-020/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Configuration owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-021

**Resolve instructions and discovery sources**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 7 · blocked · config/discovery

**Dependents** BR-063, BR-065, BR-066, BR-068, BR-080

**Write scope** `spec/config/discovery.md`, `tests/acceptance/BR-021/`, `crates/bridge-config/src/discovery.rs`

**Exclusive group** scope/config. No claim or execution authority is granted.

**Prerequisites** [BR-019](../../docs/backlog/r1-core.md#br-019), [BR-011](../../docs/backlog/r1-baseline.md#br-011). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/config/all-settings.ts) · A03 Configuration · [docs/PARITY.md](../../docs/PARITY.md) · Clean and upgraded profile roots with explicit trust modes.

**Output** Specify nested instructions, imports, rules, prompt templates, skills and supported foreign conventions. Record the boundary, changes, explicit exclusions and case IDs in `spec/config/discovery.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-021-P · A nested project demonstrates deterministic ordering and the selected source for each input.
- [ ] BR-021-N · Cyclic import, untrusted executable and out-of-scope include stop without execution.
- [ ] BR-021-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-021/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Configuration owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-022

**Reproduce launch and subcommand dispatch**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 7 · blocked · cli/dispatch

**Dependents** BR-023, BR-055, BR-080, BR-086, BR-088

**Write scope** `spec/cli/dispatch.md`, `tests/acceptance/BR-022/`, `crates/bridge-cli/src/dispatch.rs`

**Exclusive group** scope/cli. No claim or execution authority is granted.

**Prerequisites** [BR-008](../../docs/backlog/r1-baseline.md#br-008), [BR-009](../../docs/backlog/r1-baseline.md#br-009), [BR-019](../../docs/backlog/r1-core.md#br-019). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/cli-commands.ts) · A02 CLI · [docs/PARITY.md](../../docs/PARITY.md) · PTY and pipe fixtures on every applicable OS.

**Output** Cover the dispatch table, aliases, reserved words, bootstrap, root cases, native-shell passthrough, arguments and help. Record the boundary, changes, explicit exclusions and case IDs in `spec/cli/dispatch.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-022-P · Verify every published and hidden spelling against the paired argv matrix.
- [ ] BR-022-N · Misplaced globals and reserved management words must not leak as prompts.
- [ ] BR-022-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-022/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** CLI owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-023

**Support headless and structured results**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 8 · blocked · cli/print

**Dependents** BR-050

**Write scope** `spec/cli/print.md`, `tests/acceptance/BR-023/`, `crates/bridge-cli/src/print.rs`

**Exclusive group** scope/cli. No claim or execution authority is granted.

**Prerequisites** [BR-022](../../docs/backlog/r1-core.md#br-022), [BR-014](../../docs/backlog/r1-core.md#br-014), [BR-012](../../docs/backlog/r1-baseline.md#br-012). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/cli-commands.ts) · A02 CLI · [docs/PARITY.md](../../docs/PARITY.md) · PTY and pipe fixtures on every applicable OS.

**Output** Implement text and JSONL streams, stdin, attachment input, JTD and JSON Schema yield validation and budget exits. Record the boundary, changes, explicit exclusions and case IDs in `spec/cli/print.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-023-P · Check clean channel separation and structured output exit statuses zero through four.
- [ ] BR-023-N · Reject invalid schema or stale yield after a background wake, with no false success.
- [ ] BR-023-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-023/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** CLI owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-024

**Drive one model turn with a deterministic peer**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 7 · blocked · runtime/turn

**Dependents** BR-025, BR-027, BR-029, BR-050, BR-051, BR-055

**Write scope** `spec/runtime/turn.md`, `tests/acceptance/BR-024/`, `crates/bridge-runtime/src/turn.rs`

**Exclusive group** scope/runtime. No claim or execution authority is granted.

**Prerequisites** [BR-010](../../docs/backlog/r1-baseline.md#br-010), [BR-012](../../docs/backlog/r1-baseline.md#br-012), [BR-014](../../docs/backlog/r1-core.md#br-014). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/agent/src/agent-loop.ts) · A05 Runtime · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Local synthetic provider, injected clock and interruption.

**Output** Translate text, tool and usage deltas into ordered events with per-turn budgets and cancellation. Record the boundary, changes, explicit exclusions and case IDs in `spec/runtime/turn.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-024-P · Replay split content and tool arguments, compare final state and exact final accounting.
- [ ] BR-024-N · A malformed partial stream or repeated terminal event must not cause a second effect.
- [ ] BR-024-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-024/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-025

**Handle steering, follow-ups and interruption**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 8 · blocked · runtime/queue

**Dependents** BR-026, BR-028, BR-053, BR-056, BR-060, BR-069, BR-080

**Write scope** `spec/runtime/queue.md`, `tests/acceptance/BR-025/`, `crates/bridge-runtime/src/queue.rs`

**Exclusive group** scope/runtime. No claim or execution authority is granted.

**Prerequisites** [BR-024](../../docs/backlog/r1-core.md#br-024). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/agent/src/agent-loop.ts) · A05 Runtime · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Local synthetic provider, injected clock and interruption.

**Output** Support priority, queue removal, restoration, promotion, abort-and-prompt, pause and safe retry. Record the boundary, changes, explicit exclusions and case IDs in `spec/runtime/queue.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-025-P · Interrupt during a tool call and verify the intended follow-up is delivered once.
- [ ] BR-025-N · Drop duplicate or withdrawn input and prevent re-entry on a stale abort.
- [ ] BR-025-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-025/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-026

**Schedule prompts and settle background work**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 9 · blocked · runtime/schedule

**Dependents** BR-038, BR-041, BR-054, BR-067, BR-084

**Write scope** `spec/runtime/schedule.md`, `tests/acceptance/BR-026/`, `crates/bridge-runtime/src/schedule.rs`

**Exclusive group** scope/runtime. No claim or execution authority is granted.

**Prerequisites** [BR-025](../../docs/backlog/r1-core.md#br-025), [BR-012](../../docs/backlog/r1-baseline.md#br-012). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/agent/src/agent-loop.ts) · A05 Runtime · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Local synthetic provider, injected clock and interruption.

**Output** Implement local scheduled prompts, notifications, wait, job wake, tangents and final settlement. Record the boundary, changes, explicit exclusions and case IDs in `spec/runtime/schedule.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-026-P · A fixed clock advances a delayed prompt and one background result after an earlier yield.
- [ ] BR-026-N · Reject interactive-only work at enqueue and resume. Never consume an unrelated tangent.
- [ ] BR-026-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-026/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-027

**Preserve context and compaction strategies**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 8 · blocked · runtime/context

**Dependents** BR-028, BR-054

**Write scope** `spec/runtime/context.md`, `tests/acceptance/BR-027/`, `crates/bridge-runtime/src/context.rs`

**Exclusive group** scope/runtime. No claim or execution authority is granted.

**Prerequisites** [BR-015](../../docs/backlog/r1-core.md#br-015), [BR-017](../../docs/backlog/r1-core.md#br-017), [BR-024](../../docs/backlog/r1-core.md#br-024). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/agent/src/agent-loop.ts) · A05 Runtime · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Local synthetic provider, injected clock and interruption.

**Output** Support context accounting, all seven compaction methods, handoff, notes, reset and attachment retention. Record the boundary, changes, explicit exclusions and case IDs in `spec/runtime/context.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-027-P · Verify valid Unicode across a cut, then reopen and compare history and token attribution.
- [ ] BR-027-N · Recover a broken historical boundary without repeating a trim or exposing another branch.
- [ ] BR-027-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-027/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-028

**Implement checkpoints and side conversations**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 9 · blocked · runtime/checkpoints

**Dependents** BR-056, BR-066, BR-069

**Write scope** `spec/runtime/checkpoints.md`, `tests/acceptance/BR-028/`, `crates/bridge-runtime/src/checkpoints.rs`

**Exclusive group** scope/runtime. No claim or execution authority is granted.

**Prerequisites** [BR-016](../../docs/backlog/r1-core.md#br-016), [BR-025](../../docs/backlog/r1-core.md#br-025), [BR-027](../../docs/backlog/r1-core.md#br-027). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/agent/src/agent-loop.ts) · A05 Runtime · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Local synthetic provider, injected clock and interruption.

**Output** Implement rewind, branch summary, side questions and tangent handoff with visible effect history. Record the boundary, changes, explicit exclusions and case IDs in `spec/runtime/checkpoints.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-028-P · Rewind a branch after an approved mock write and show the external effect still exists.
- [ ] BR-028-N · An obsolete checkpoint never overwrites unrelated work or causes duplicate dispatch.
- [ ] BR-028-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-028/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-029

**Build a typed Rust tool broker**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 8 · blocked · runtime/tools

**Dependents** BR-030, BR-031, BR-035, BR-037, BR-039, BR-040, BR-042, BR-044, BR-057, BR-062, BR-063, BR-068, BR-072, BR-074, BR-075

**Write scope** `spec/runtime/tools.md`, `tests/acceptance/BR-029/`, `crates/bridge-runtime/src/tools.rs`

**Exclusive group** scope/runtime. No claim or execution authority is granted.

**Prerequisites** [BR-013](../../docs/backlog/r1-baseline.md#br-013), [BR-019](../../docs/backlog/r1-core.md#br-019), [BR-024](../../docs/backlog/r1-core.md#br-024). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/tools/registry.ts) · A16 Policy · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Explicit capability and revocation fixtures.

**Output** Represent built-in, hidden, special and conditional names, aliases, dynamic schemas, mounted commands and permission callbacks. Record the boundary, changes, explicit exclusions and case IDs in `spec/runtime/tools.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-029-P · The same permitted fixture produces equivalent results through direct and mounted access.
- [ ] BR-029-N · Reject unknown tools, stale schemas and a denied operation reintroduced through a child.
- [ ] BR-029-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-029/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Policy owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-030

**Enforce approvals and safe secret references**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 9 · blocked · runtime/approvals

**Dependents** BR-036, BR-037, BR-045, BR-049, BR-052, BR-057, BR-059, BR-062, BR-063, BR-066, BR-074, BR-075, BR-077, BR-078, BR-083, BR-087

**Write scope** `spec/runtime/approvals.md`, `tests/acceptance/BR-030/`, `crates/bridge-runtime/src/approvals.rs`

**Exclusive group** scope/runtime. No claim or execution authority is granted.

**Prerequisites** [BR-029](../../docs/backlog/r1-core.md#br-029), [BR-012](../../docs/backlog/r1-baseline.md#br-012). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/tools/registry.ts) · A16 Policy · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Explicit capability and revocation fixtures.

**Output** Support read, write and execute tiers, prompt decisions, per-resource caches, tool overrides and revoke. Record the boundary, changes, explicit exclusions and case IDs in `spec/runtime/approvals.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-030-P · Exercise inherited settings, explicit denials and fresh consent for changed inputs with inert markers.
- [ ] BR-030-N · A queued Enter, missing policy or changed target must never approve an effect.
- [ ] BR-030-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-030/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Policy owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

