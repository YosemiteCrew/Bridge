# R1 · Coordination, media, terminal and operations

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-066

**Implement plans and structured interaction**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · coordination/plans

**Dependents** BR-067, BR-081

**Write scope** `spec/coordination/plans.md`, `tests/acceptance/BR-066/`, `crates/bridge-coordination/src/plans.rs`

**Exclusive group** scope/coordination. No claim or execution authority is granted.

**Prerequisites** [BR-028](../../docs/backlog/r1-core.md#br-028), [BR-030](../../docs/backlog/r1-core.md#br-030), [BR-021](../../docs/backlog/r1-core.md#br-021). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/slash-commands/builtin-modes.ts) · A06 Planning · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Bounded fixture turns and a mock approval peer.

**Output** Preserve plan mode and review, todo state, ask, forms, scoped rules and plan-specific tool constraints. Record the boundary, changes, explicit exclusions and case IDs in `spec/coordination/plans.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-066-P · Replay plan edit, refusal, approval, structured choice and continuation against recorded transcripts.
- [ ] BR-066-N · A changed plan invalidates prior consent. No write escapes read-only mode.
- [ ] BR-066-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-066/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-067

**Bound goals, loops and advisor modes**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 13 · blocked · coordination/goals

**Dependents** BR-071

**Write scope** `spec/coordination/goals.md`, `tests/acceptance/BR-067/`, `crates/bridge-coordination/src/goals.rs`

**Exclusive group** scope/coordination. No claim or execution authority is granted.

**Prerequisites** [BR-066](../../docs/backlog/r1-experience.md#br-066), [BR-054](../../docs/backlog/r1-interfaces.md#br-054), [BR-026](../../docs/backlog/r1-core.md#br-026). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/slash-commands/builtin-modes.ts) · A06 Planning · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Bounded fixture turns and a mock approval peer.

**Output** Cover guided and ordinary goals, prewalk, precision, ratchet, fast and slow choices, advisor, backup, WATCHDOG and TTSR. Record the boundary, changes, explicit exclusions and case IDs in `spec/coordination/goals.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-067-P · Advance a synthetic clock through mode transitions and assert work and cost limits.
- [ ] BR-067-N · Stop a non-progressing loop, unknown budget and withdrawn approval with a durable reason.
- [ ] BR-067-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-067/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-068

**Load agents and admit scoped tasks**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 11 · blocked · delegation/admit

**Dependents** BR-069

**Write scope** `spec/delegation/admit.md`, `tests/acceptance/BR-068/`, `crates/bridge-delegation/src/admit.rs`

**Exclusive group** scope/delegation. No claim or execution authority is granted.

**Prerequisites** [BR-021](../../docs/backlog/r1-core.md#br-021), [BR-045](../../docs/backlog/r1-tools.md#br-045), [BR-052](../../docs/backlog/r1-interfaces.md#br-052), [BR-029](../../docs/backlog/r1-core.md#br-029). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/task/agents.ts) · A10 Delegation · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Isolated trees and deterministic child agents.

**Output** Resolve bundled and custom roles, model approval, parent budgets, task schema and depth limits. Record the boundary, changes, explicit exclusions and case IDs in `spec/delegation/admit.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-068-P · Compare role selection, typed input rejection and nested deterministic children.
- [ ] BR-068-N · Deny recursive overflow and a child requesting wider authority than its parent.
- [ ] BR-068-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-068/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Coordination owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-069

**Supervise pooled and speculative tasks**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · delegation/pool

**Dependents** BR-070, BR-071, BR-081

**Write scope** `spec/delegation/pool.md`, `tests/acceptance/BR-069/`, `crates/bridge-delegation/src/pool.rs`

**Exclusive group** scope/delegation. No claim or execution authority is granted.

**Prerequisites** [BR-068](../../docs/backlog/r1-experience.md#br-068), [BR-025](../../docs/backlog/r1-core.md#br-025), [BR-028](../../docs/backlog/r1-core.md#br-028). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/task/agents.ts) · A10 Delegation · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Isolated trees and deterministic child agents.

**Output** Coordinate roster, background jobs, typed yields, checkpoints, steer, cancel, revive, task output and Hub state. Record the boundary, changes, explicit exclusions and case IDs in `spec/delegation/pool.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-069-P · Replay one winning speculative result with a canceled sibling and verify cleanup.
- [ ] BR-069-N · Discard late results from abandoned generations and reject duplicate yields.
- [ ] BR-069-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-069/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Coordination owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-070

**Reconcile isolated child changes**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 15 · blocked · delegation/merge

**Dependents** BR-106

**Write scope** `spec/delegation/merge.md`, `tests/acceptance/BR-070/`, `crates/bridge-delegation/src/merge.rs`

**Exclusive group** scope/delegation. No claim or execution authority is granted.

**Prerequisites** [BR-069](../../docs/backlog/r1-experience.md#br-069), [BR-046](../../docs/backlog/r1-tools.md#br-046), [BR-049](../../docs/backlog/r1-tools.md#br-049). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/task/agents.ts) · A10 Delegation · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Isolated trees and deterministic child agents.

**Output** Produce inspectable diffs, conflict ownership, approval boundaries and deterministic cleanup for each isolation mode. Record the boundary, changes, explicit exclusions and case IDs in `spec/delegation/merge.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-070-P · Compare disjoint edits, same-region conflict and cancellation against two disposable trees.
- [ ] BR-070-N · Leave original workspace intact when base changes or an agent fails mid-merge.
- [ ] BR-070-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-070/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Coordination owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-071

**Restore Vibe and autoresearch controls**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 14 · blocked · coordination/experiments

**Dependents** BR-089

**Write scope** `spec/coordination/experiments.md`, `tests/acceptance/BR-071/`, `crates/bridge-coordination/src/experiments.rs`

**Exclusive group** scope/coordination. No claim or execution authority is granted.

**Prerequisites** [BR-067](../../docs/backlog/r1-experience.md#br-067), [BR-069](../../docs/backlog/r1-experience.md#br-069), [BR-002](../../docs/backlog/r1-baseline.md#br-002). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/slash-commands/builtin-modes.ts) · A06 Planning · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Bounded fixture turns and a mock approval peer.

**Output** Cover conditional command registration and both experimental tool families under an offline finite fixture budget. Record the boundary, changes, explicit exclusions and case IDs in `spec/coordination/experiments.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-071-P · Compare enable, pause, checkpoint, measured result, resume and termination.
- [ ] BR-071-N · Reject a regressing or unevaluable candidate and stop when the preset budget expires.
- [ ] BR-071-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-071/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-072

**Implement typed readers and URI routing**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 11 · blocked · retrieval/readers

**Dependents** BR-073

**Write scope** `spec/retrieval/readers.md`, `tests/acceptance/BR-072/`, `crates/bridge-retrieval/src/readers.rs`

**Exclusive group** scope/retrieval. No claim or execution authority is granted.

**Prerequisites** [BR-017](../../docs/backlog/r1-core.md#br-017), [BR-032](../../docs/backlog/r1-tools.md#br-032), [BR-029](../../docs/backlog/r1-core.md#br-029). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/internal-urls/router.ts) · A12 Retrieval · [docs/PARITY.md](../../docs/PARITY.md) · Licensed sample corpus and recorded synthetic results.

**Output** Map internal schemes and specialized readers including archives, databases, documents, notebooks, PDFs, media and profiles. Record the boundary, changes, explicit exclusions and case IDs in `spec/retrieval/readers.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-072-P · Compare selection, extraction ranges, provenance and cached retrieval on fixed files.
- [ ] BR-072-N · Refuse unsupported content, stale citations and expansion beyond configured limits.
- [ ] BR-072-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-072/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Retrieval owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-073

**Route web search and grounded retrieval**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · retrieval/search

**Dependents** BR-106

**Write scope** `spec/retrieval/search.md`, `tests/acceptance/BR-073/`, `crates/bridge-retrieval/src/search.rs`

**Exclusive group** scope/retrieval. No claim or execution authority is granted.

**Prerequisites** [BR-072](../../docs/backlog/r1-experience.md#br-072), [BR-052](../../docs/backlog/r1-interfaces.md#br-052), [BR-013](../../docs/backlog/r1-baseline.md#br-013). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/internal-urls/router.ts) · A12 Retrieval · [docs/PARITY.md](../../docs/PARITY.md) · Licensed sample corpus and recorded synthetic results.

**Output** Map ordinary and grounded search, URL read, summaries and source ranking to recorded service peers. Record the boundary, changes, explicit exclusions and case IDs in `spec/retrieval/search.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-073-P · Match pagination, citations and deduplication across each eligible provider fixture.
- [ ] BR-073-N · Return explicit unsupported status on denied network or missing entitlement without substitute traffic.
- [ ] BR-073-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-073/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Retrieval owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-074

**Integrate browser host adapters**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · interaction/browser

**Dependents** BR-106

**Write scope** `spec/interaction/browser.md`, `tests/acceptance/BR-074/`, `crates/bridge-interaction/src/browser.rs`

**Exclusive group** scope/interaction. No claim or execution authority is granted.

**Prerequisites** [BR-029](../../docs/backlog/r1-core.md#br-029), [BR-030](../../docs/backlog/r1-core.md#br-030), [BR-038](../../docs/backlog/r1-tools.md#br-038). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/computer-use.md) · A13 Computer interaction · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Consenting test host with synthetic page or window.

**Output** Represent managed Chromium, supported WebKit, embedded hosts and external browser relay with scoped capabilities. Record the boundary, changes, explicit exclusions and case IDs in `spec/interaction/browser.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-074-P · Use a synthetic local page to check navigation, dialogs, observations and screenshot identity.
- [ ] BR-074-N · Suspend on permission loss, target change or expired connection without applying a stale action.
- [ ] BR-074-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-074/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-075

**Check native desktop and accessibility**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · interaction/desktop

**Dependents** BR-082

**Write scope** `spec/interaction/desktop.md`, `tests/acceptance/BR-075/`, `crates/bridge-interaction/src/desktop.rs`

**Exclusive group** scope/interaction. No claim or execution authority is granted.

**Prerequisites** [BR-030](../../docs/backlog/r1-core.md#br-030), [BR-029](../../docs/backlog/r1-core.md#br-029), [BR-005](../../docs/backlog/r1-baseline.md#br-005). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/computer-use.md) · A13 Computer interaction · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Consenting test host with synthetic page or window.

**Output** Map window, focus, accessibility, clipboard and capture permissions to real supported host APIs. Record the boundary, changes, explicit exclusions and case IDs in `spec/interaction/desktop.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-075-P · Run an inert local editor scene on each documented GUI backend and compare focus and state.
- [ ] BR-075-N · Expose denied permissions and missing portals. Stop when the intended window disappears.
- [ ] BR-075-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-075/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-076

**Preserve media method contracts**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 14 · blocked · media/methods

**Dependents** BR-077

**Write scope** `spec/media/methods.md`, `tests/acceptance/BR-076/`, `crates/bridge-media/src/methods.rs`

**Exclusive group** scope/media. No claim or execution authority is granted.

**Prerequisites** [BR-052](../../docs/backlog/r1-interfaces.md#br-052), [BR-041](../../docs/backlog/r1-tools.md#br-041), [BR-017](../../docs/backlog/r1-core.md#br-017). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/natives-media-system-utils.md) · A14 Media · [docs/PROVIDER-ENTITLEMENTS.md](../../docs/PROVIDER-ENTITLEMENTS.md) · Synthetic media, licensed codecs, eligible device and service.

**Output** Bind the media registry to typed input, output, hosted job polling, artifact metadata and cancellation. Record the boundary, changes, explicit exclusions and case IDs in `spec/media/methods.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-076-P · Replay image, audio, speech, video and mesh fixtures and compare job and artifact lineage.
- [ ] BR-076-N · Reject unsupported formats and avoid duplicate jobs after interrupted delivery.
- [ ] BR-076-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-076/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Media owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-077

**Verify live audio and dictation**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 15 · blocked · media/live

**Dependents** BR-106

**Write scope** `spec/media/live.md`, `tests/acceptance/BR-077/`, `crates/bridge-media/src/live.rs`

**Exclusive group** scope/media. No claim or execution authority is granted.

**Prerequisites** [BR-076](../../docs/backlog/r1-experience.md#br-076), [BR-057](../../docs/backlog/r1-interfaces.md#br-057), [BR-030](../../docs/backlog/r1-core.md#br-030). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/natives-media-system-utils.md) · A14 Media · [docs/PROVIDER-ENTITLEMENTS.md](../../docs/PROVIDER-ENTITLEMENTS.md) · Synthetic media, licensed codecs, eligible device and service.

**Output** Handle microphone choices, mute, streaming speech, local models, dictation, playback and attachments. Record the boundary, changes, explicit exclusions and case IDs in `spec/media/live.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-077-P · Replay synthetic audio and verify start, mute, stop and final transcript ordering on supported hosts.
- [ ] BR-077-N · Prevent input after mute or revocation and mark missing hardware or model rights accurately.
- [ ] BR-077-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-077/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Media owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-078

**Separate memory modes and retention**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · memory/policy

**Dependents** BR-079

**Write scope** `spec/memory/policy.md`, `tests/acceptance/BR-078/`, `crates/bridge-memory/src/policy.rs`

**Exclusive group** scope/memory. No claim or execution authority is granted.

**Prerequisites** [BR-014](../../docs/backlog/r1-core.md#br-014), [BR-019](../../docs/backlog/r1-core.md#br-019), [BR-030](../../docs/backlog/r1-core.md#br-030). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/memory.md) · A15 Memory · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Disposable profile, mock store, no cross-profile access.

**Output** Define off, local, Hindsight, Mnemopi and Sharpshooter policies with provenance, consent, export and deletion. Record the boundary, changes, explicit exclusions and case IDs in `spec/memory/policy.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-078-P · Compare opt-in behavior and permitted reads across fresh isolated profiles.
- [ ] BR-078-N · A disabled profile retains nothing. Reject replay after a deletion boundary.
- [ ] BR-078-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-078/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Storage owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-079

**Implement memory stores and learning**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · memory/backends

**Dependents** BR-106

**Write scope** `spec/memory/backends.md`, `tests/acceptance/BR-079/`, `crates/bridge-memory/src/backends.rs`

**Exclusive group** scope/memory. No claim or execution authority is granted.

**Prerequisites** [BR-078](../../docs/backlog/r1-experience.md#br-078), [BR-065](../../docs/backlog/r1-interfaces.md#br-065), [BR-052](../../docs/backlog/r1-interfaces.md#br-052). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/memory.md) · A15 Memory · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Disposable profile, mock store, no cross-profile access.

**Output** Cover summaries, bank calls, SQLite index, decision files, queue, recall, reflection, learned skills and standalone operations. Record the boundary, changes, explicit exclusions and case IDs in `spec/memory/backends.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-079-P · Rebuild each backend and compare ranked results, approvals and purge receipts with deterministic fixtures.
- [ ] BR-079-N · Cancel pending learning on revocation and quarantine incompatible indexes.
- [ ] BR-079-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-079/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Storage owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-080

**Build keyboard-first composer and navigation**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 9 · blocked · terminal/composer

**Dependents** BR-081, BR-089

**Write scope** `spec/terminal/composer.md`, `tests/acceptance/BR-080/`, `crates/bridge-terminal/src/composer.rs`

**Exclusive group** scope/terminal. No claim or execution authority is granted.

**Prerequisites** [BR-022](../../docs/backlog/r1-core.md#br-022), [BR-021](../../docs/backlog/r1-core.md#br-021), [BR-025](../../docs/backlog/r1-core.md#br-025). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/tui/src/index.ts) · A17 Terminal · [docs/INTERACTION.md](../../docs/INTERACTION.md) · Keyboard, screen reader and reduced-motion terminal matrix.

**Output** Cover input modes, keymaps, multiline paste, history, search, completion, mentions, attachments and command menus. Record the boundary, changes, explicit exclusions and case IDs in `spec/terminal/composer.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-080-P · Drive a PTY transcript for every binding context, aliases and delayed file selection.
- [ ] BR-080-N · Preserve drafts across resize, ambiguous keys, invalid input and canceled selection.
- [ ] BR-080-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-080/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Interaction owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-081

**Render tool, session and task views**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 13 · blocked · terminal/views

**Dependents** BR-082

**Write scope** `spec/terminal/views.md`, `tests/acceptance/BR-081/`, `crates/bridge-terminal/src/views.rs`

**Exclusive group** scope/terminal. No claim or execution authority is granted.

**Prerequisites** [BR-080](../../docs/backlog/r1-experience.md#br-080), [BR-066](../../docs/backlog/r1-experience.md#br-066), [BR-069](../../docs/backlog/r1-experience.md#br-069), [BR-057](../../docs/backlog/r1-interfaces.md#br-057). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/tui/src/index.ts) · A17 Terminal · [docs/INTERACTION.md](../../docs/INTERACTION.md) · Keyboard, screen reader and reduced-motion terminal matrix.

**Output** Cover transcript streaming, cards, widgets, dialogs, status, tree, Hub, themes, mouse interactions and overlays. Record the boundary, changes, explicit exclusions and case IDs in `spec/terminal/views.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-081-P · Compare semantic screen states and action reachability during tool calls, interruption and replay.
- [ ] BR-081-N · No stale selection or hidden approval after competing streams or rapid resize.
- [ ] BR-081-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-081/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Interaction owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-082

**Verify accessible terminal presentation**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 14 · blocked · terminal/access

**Dependents** BR-098, BR-099, BR-100, BR-101, BR-102, BR-103, BR-104, BR-105

**Write scope** `spec/terminal/access.md`, `tests/acceptance/BR-082/`, `crates/bridge-terminal/src/access.rs`

**Exclusive group** scope/terminal. No claim or execution authority is granted.

**Prerequisites** [BR-081](../../docs/backlog/r1-experience.md#br-081), [BR-075](../../docs/backlog/r1-experience.md#br-075). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/tui/src/index.ts) · A17 Terminal · [docs/INTERACTION.md](../../docs/INTERACTION.md) · Keyboard, screen reader and reduced-motion terminal matrix.

**Output** Define original mission-first typography, focus, motion, contrast, screen reader and plain output rules. Record the boundary, changes, explicit exclusions and case IDs in `spec/terminal/access.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-082-P · Compare keyboard-only flow with reduced motion and Unicode widths on real terminal profiles.
- [ ] BR-082-N · Block color-only state, motion-dependent meaning, clipped decisions and lost focus.
- [ ] BR-082-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-082/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Interaction owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-083

**Support session sharing and guest views**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · collaboration/share

**Dependents** BR-084

**Write scope** `spec/collaboration/share.md`, `tests/acceptance/BR-083/`, `crates/bridge-collaboration/src/share.rs`

**Exclusive group** scope/collaboration. No claim or execution authority is granted.

**Prerequisites** [BR-018](../../docs/backlog/r1-core.md#br-018), [BR-030](../../docs/backlog/r1-core.md#br-030), [BR-013](../../docs/backlog/r1-baseline.md#br-013). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/stream.md) · A18 Collaboration · [docs/INTERACTION.md](../../docs/INTERACTION.md) · Loopback viewers and synthetic roles only.

**Output** Distinguish local export, protected sharing, participant roles, guest view, expiry and revocation. Record the boundary, changes, explicit exclusions and case IDs in `spec/collaboration/share.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-083-P · Use synthetic participants and a local transport to compare view-only, prompt and interrupt decisions.
- [ ] BR-083-N · Refuse a revoked participant and keep an unpublished export local.
- [ ] BR-083-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-083/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Collaboration owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-084

**Separate broadcast and recording lifecycle**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · collaboration/broadcast

**Dependents** BR-106

**Write scope** `spec/collaboration/broadcast.md`, `tests/acceptance/BR-084/`, `crates/bridge-collaboration/src/broadcast.rs`

**Exclusive group** scope/collaboration. No claim or execution authority is granted.

**Prerequisites** [BR-083](../../docs/backlog/r1-experience.md#br-083), [BR-038](../../docs/backlog/r1-tools.md#br-038), [BR-026](../../docs/backlog/r1-core.md#br-026). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/docs/stream.md) · A18 Collaboration · [docs/INTERACTION.md](../../docs/INTERACTION.md) · Loopback viewers and synthetic roles only.

**Output** Implement terminal streaming, playback, recording, reconnect and stop with independent viewer permissions. Record the boundary, changes, explicit exclusions and case IDs in `spec/collaboration/broadcast.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-084-P · Compare stream ordering, gaps, reconnect and stop with two local viewers.
- [ ] BR-084-N · A stopped recording cannot restart after reconnect. Reject control from a view-only role.
- [ ] BR-084-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-084/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Collaboration owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-085

**Reconcile local statistics and observability**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 13 · blocked · operations/stats

**Dependents** BR-086

**Write scope** `spec/operations/stats.md`, `tests/acceptance/BR-085/`, `crates/bridge-operations/src/stats.rs`

**Exclusive group** scope/operations. No claim or execution authority is granted.

**Prerequisites** [BR-019](../../docs/backlog/r1-core.md#br-019), [BR-014](../../docs/backlog/r1-core.md#br-014), [BR-054](../../docs/backlog/r1-interfaces.md#br-054). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/cli.ts) · A19 Operations · [docs/QA.md](../../docs/QA.md) · Local metrics store and opt-out fixtures.

**Output** Preserve usage, telemetry controls, inventory, log views, jobs, stats ingestion, dashboard API and SSE behavior. Record the boundary, changes, explicit exclusions and case IDs in `spec/operations/stats.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-085-P · Replay duplicate, late and out-of-order events and compare totals and stream cursors.
- [ ] BR-085-N · Respect opt-out and never count a retried turn twice or display protected payloads.
- [ ] BR-085-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-085/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Operations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-086

**Match supporting command families**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 14 · blocked · operations/utilities

**Dependents** BR-089

**Write scope** `spec/operations/utilities.md`, `tests/acceptance/BR-086/`, `crates/bridge-operations/src/utilities.rs`

**Exclusive group** scope/operations. No claim or execution authority is granted.

**Prerequisites** [BR-022](../../docs/backlog/r1-core.md#br-022), [BR-019](../../docs/backlog/r1-core.md#br-019), [BR-002](../../docs/backlog/r1-baseline.md#br-002), [BR-085](../../docs/backlog/r1-experience.md#br-085). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/cli.ts) · A19 Operations · [docs/QA.md](../../docs/QA.md) · Local metrics store and opt-out fixtures.

**Output** Reconcile diagnostics, agent setup, tokenization, gallery, utilities, logs, troubleshooting, performance and ancillary commands by source ID. Record the boundary, changes, explicit exclusions and case IDs in `spec/operations/utilities.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-086-P · Run each declared utility with deterministic sample input and inspect help, streams and exit status.
- [ ] BR-086-N · Refuse missing optional data and verify reserved names never route as prompts.
- [ ] BR-086-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-086/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Operations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-087

**Document defensive-only boundary**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 10 · blocked · policy/restrictions

**Dependents** BR-106

**Write scope** `spec/policy/restrictions.md`, `tests/acceptance/BR-087/`

**Exclusive group** scope/policy. No claim or execution authority is granted.

**Prerequisites** [BR-003](../../docs/backlog/r1-baseline.md#br-003), [BR-011](../../docs/backlog/r1-baseline.md#br-011), [BR-030](../../docs/backlog/r1-core.md#br-030). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/tools/builtin-names.ts) · A20 Restrictions · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Static allow and deny records only.

**Output** Record unavailable restricted functionality solely as gap IDs. Limit work to permissions, inert denials and dependency posture. Record the boundary, changes, explicit exclusions and case IDs in `spec/policy/restrictions.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-087-P · A synthetic denied action produces a redacted decision receipt with zero external effects.
- [ ] BR-087-N · Fail any unqualified parity claim while a required restricted row is unavailable.
- [ ] BR-087-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-087/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Safety owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-088

**Restore installation and recovery channels**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 8 · blocked · distribution/channel

**Dependents** BR-096

**Write scope** `spec/distribution/channel.md`, `tests/acceptance/BR-088/`, `crates/bridge-distribution/src/channel.rs`

**Exclusive group** scope/distribution. No claim or execution authority is granted.

**Prerequisites** [BR-022](../../docs/backlog/r1-core.md#br-022), [BR-009](../../docs/backlog/r1-baseline.md#br-009), [BR-002](../../docs/backlog/r1-baseline.md#br-002), [BR-005](../../docs/backlog/r1-baseline.md#br-005). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Specify standalone bundles, package-manager selectors, source paths, profile migrations, completions, update, rollback and removal. Record the boundary, changes, explicit exclusions and case IDs in `spec/distribution/channel.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-088-P · Compare clean install and upgrade from an older synthetic profile under bash, zsh, fish and applicable Windows shells.
- [ ] BR-088-N · Stop on invalid provenance and restore prior executable and profile after interrupted update.
- [ ] BR-088-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-088/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-089

**Close command discovery and help discrepancies**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 15 · blocked · cli/discovery

**Dependents** BR-098, BR-099, BR-100, BR-101, BR-102, BR-103, BR-104, BR-105

**Write scope** `spec/cli/discovery.md`, `tests/acceptance/BR-089/`, `crates/bridge-cli/src/discovery.rs`

**Exclusive group** scope/cli. No claim or execution authority is granted.

**Prerequisites** [BR-003](../../docs/backlog/r1-baseline.md#br-003), [BR-080](../../docs/backlog/r1-experience.md#br-080), [BR-065](../../docs/backlog/r1-interfaces.md#br-065), [BR-071](../../docs/backlog/r1-experience.md#br-071), [BR-086](../../docs/backlog/r1-experience.md#br-086). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/cli-commands.ts) · A02 CLI · [docs/PARITY.md](../../docs/PARITY.md) · PTY and pipe fixtures on every applicable OS.

**Output** Resolve every short and long flag, alias, built-in, subcommand option, reserved word and context-gated dynamic registration. Record the boundary, changes, explicit exclusions and case IDs in `spec/cli/discovery.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-089-P · Diff parser and generated help against independent argv and slash-command probes in each context.
- [ ] BR-089-N · Preserve documented asymmetries. Fail unexplained omissions, shadowing and unknown argument acceptance.
- [ ] BR-089-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-089/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** CLI owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-090

**Measure like-for-like runtime performance**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 14 · blocked · validation/speed

**Dependents** BR-106

**Write scope** `spec/validation/speed.md`, `tests/acceptance/BR-090/`

**Exclusive group** scope/validation. No claim or execution authority is granted.

**Prerequisites** [BR-050](../../docs/backlog/r1-tools.md#br-050), [BR-008](../../docs/backlog/r1-baseline.md#br-008), [BR-054](../../docs/backlog/r1-interfaces.md#br-054). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/scripts/ci-test-ts.ts) · A24 Evidence · [docs/QA.md](../../docs/QA.md) · Read-only source, isolated fixtures and second verifier.

**Output** Capture cold boot, first useful output, replay, edit, search, cancellation, memory and multi-worker resource measurements. Record the boundary, changes, explicit exclusions and case IDs in `spec/validation/speed.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-090-P · Run paired randomized trials per QA protocol on matched hosts. Publish raw distributions with case IDs.
- [ ] BR-090-N · Reject unmatched workloads, omitted timeouts, changed outcomes and overhead attributed to model latency.
- [ ] BR-090-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-090/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Independent quality owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

