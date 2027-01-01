# R2 · Persistent missions

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-108

**Persist governed mission leases**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P0 · wave 19 · planned · factory/leases

**Dependents** BR-109, BR-110

**Write scope** `spec/factory/leases.md`, `tests/acceptance/BR-108/`, `crates/bridge-factory/src/leases.rs`

**Exclusive group** scope/factory. No claim or execution authority is granted.

**Prerequisites** [BR-107](../../docs/backlog/r1-release.md#br-107). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A26 Persistence · [docs/INTERACTION.md](../../docs/INTERACTION.md) · Synthetic two-worker clock, policy and outage tests.

**Output** Persist owner, epoch, expiry, cancellation generation, policy version and bounded queues. Renew against authoritative time. Record the boundary, changes, explicit exclusions and case IDs in `spec/factory/leases.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-108-P · Advance a synthetic clock across worker replacement and prove only the current epoch can commit.
- [ ] BR-108-N · A late reconnect cannot revive a revoked worker or mutate newer state.
- [ ] BR-108-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-108/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Operations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-109

**Reconcile ambiguous remote acknowledgments**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P0 · wave 20 · planned · factory/reconcile

**Dependents** BR-111, BR-113

**Write scope** `spec/factory/reconcile.md`, `tests/acceptance/BR-109/`, `crates/bridge-factory/src/reconcile.rs`

**Exclusive group** scope/factory. No claim or execution authority is granted.

**Prerequisites** [BR-108](../../docs/backlog/r2-factory.md#br-108). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A26 Persistence · [docs/INTERACTION.md](../../docs/INTERACTION.md) · Synthetic two-worker clock, policy and outage tests.

**Output** Add an effect outbox with expected base, idempotency proof, readback and explicit unknown outcome. Record the boundary, changes, explicit exclusions and case IDs in `spec/factory/reconcile.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-109-P · Drop one synthetic push acknowledgment and verify the expected object exactly once through readback.
- [ ] BR-109-N · A changed remote head or inconclusive readback must stop for reconciliation without a second push.
- [ ] BR-109-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-109/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Operations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-110

**Render mission state and evidence playback**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P1 · wave 20 · planned · experience/mission

**Dependents** BR-111, BR-135

**Write scope** `spec/experience/mission.md`, `tests/acceptance/BR-110/`, `crates/bridge-experience/src/mission.rs`

**Exclusive group** scope/experience. No claim or execution authority is granted.

**Prerequisites** [BR-108](../../docs/backlog/r2-factory.md#br-108). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A26 Persistence · [docs/INTERACTION.md](../../docs/INTERACTION.md) · Synthetic two-worker clock, policy and outage tests.

**Output** Demonstrate an original intent prompt, decision queue and evidence history with independent transport and publication state. Record the boundary, changes, explicit exclusions and case IDs in `spec/experience/mission.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-110-P · Replay offline versus online idle and saved versus confirmed published in an accessible keyboard walkthrough.
- [ ] BR-110-N · Lost contact cannot become idle, published or complete. Reduced motion preserves every state change.
- [ ] BR-110-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-110/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Operations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-111

**Operate bounded persistent workers**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R2 · P1 · wave 21 · planned · factory/scheduler

**Dependents** BR-145

**Write scope** `spec/factory/scheduler.md`, `tests/acceptance/BR-111/`, `crates/bridge-factory/src/scheduler.rs`

**Exclusive group** scope/factory. No claim or execution authority is granted.

**Prerequisites** [BR-109](../../docs/backlog/r2-factory.md#br-109), [BR-110](../../docs/backlog/r2-factory.md#br-110). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A26 Persistence · [docs/INTERACTION.md](../../docs/INTERACTION.md) · Synthetic two-worker clock, policy and outage tests.

**Output** Add resumable queues, backpressure, replay, budgets, restarts, maintenance windows, independent verification and a human stop. Record the boundary, changes, explicit exclusions and case IDs in `spec/factory/scheduler.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-111-P · Run an accelerated multi-day synthetic soak with injected outages and recorded useful throughput.
- [ ] BR-111-N · Block scheduling for interactive identities and ensure a stop drains effects safely.
- [ ] BR-111-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-111/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Operations owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

