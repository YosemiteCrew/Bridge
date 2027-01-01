# R1 · Reference, ownership and contracts

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-001

**Freeze the public reference and comparison rules**

BLOCKED_AUTHORIZATION · Await explicit authorization for the execution phase.

**Queue** R1 · P0 · wave 1 · blocked · baseline/pin

**Dependents** BR-002, BR-003, BR-004, BR-005

**Write scope** `spec/baseline/pin.md`, `tests/acceptance/BR-001/`

**Exclusive group** scope/baseline. No claim or execution authority is granted.

**Prerequisites** No predecessor issue.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/scripts/ci-test-ts.ts) · A24 Evidence · [docs/QA.md](../../docs/QA.md) · Read-only source, isolated fixtures and second verifier.

**Output** Record tag, exact commit, archive digest, target artifacts and review cutoff. Separate upstream drift from the baseline. Record the boundary, changes, explicit exclusions and case IDs in `spec/baseline/pin.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-001-P · Two inspectors independently match the source revision and release metadata.
- [ ] BR-001-N · Reject a same-version binary built from another commit or an unproven cached addon.
- [ ] BR-001-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-001/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Independent quality owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-002

**Build a component rights and attribution ledger**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 2 · blocked · baseline/rights

**Dependents** BR-006, BR-009, BR-034, BR-065, BR-071, BR-086, BR-088, BR-093

**Write scope** `spec/baseline/rights.md`, `tests/acceptance/BR-002/`

**Exclusive group** scope/baseline. No claim or execution authority is granted.

**Prerequisites** [BR-001](../../docs/backlog/r1-baseline.md#br-001). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Map each reused file and distributed asset to origin, revision, notices, modifications, source offer and decision. Record the boundary, changes, explicit exclusions and case IDs in `spec/baseline/rights.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-002-P · Check the MIT notice and the actual version of every bundled component against a clean bill of materials.
- [ ] BR-002-N · Hold any unmatched font, tokenizer, codec or conflicting covered-source link.
- [ ] BR-002-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-002/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-003

**Inventory public entry points and conditional registrations**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 2 · blocked · baseline/surfaces

**Dependents** BR-007, BR-087, BR-089

**Write scope** `spec/baseline/surfaces.md`, `tests/acceptance/BR-003/`

**Exclusive group** scope/baseline. No claim or execution authority is granted.

**Prerequisites** [BR-001](../../docs/backlog/r1-baseline.md#br-001). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/scripts/ci-test-ts.ts) · A24 Evidence · [docs/QA.md](../../docs/QA.md) · Read-only source, isolated fixtures and second verifier.

**Output** Materialize dispatch, aliases, flags, actions, registries, hidden cases, settings, exports and conditions by source ID. Record the boundary, changes, explicit exclusions and case IDs in `spec/baseline/surfaces.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-003-P · Reconcile names across help, parser, tool factory and protocol representations.
- [ ] BR-003-N · Missing raw shell, root options, wildcard exports or conditional registrations must produce a visible gap.
- [ ] BR-003-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-003/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Independent quality owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-004

**Reconcile all fixture and test selectors**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 2 · blocked · baseline/suites

**Dependents** BR-006, BR-007

**Write scope** `spec/baseline/suites.md`, `tests/acceptance/BR-004/`

**Exclusive group** scope/baseline. No claim or execution authority is granted.

**Prerequisites** [BR-001](../../docs/backlog/r1-baseline.md#br-001). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/scripts/ci-test-ts.ts) · A24 Evidence · [docs/QA.md](../../docs/QA.md) · Read-only source, isolated fixtures and second verifier.

**Output** Classify discovered test files, inline cases, fixture provenance, CI selectors, skips, platform conditions and independent replacements. Record the boundary, changes, explicit exclusions and case IDs in `spec/baseline/suites.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-004-P · Compare workspace, integration, SDK and test-directory collection sets by path.
- [ ] BR-004-N · A TSX, JS or Rust case outside default selection must stay open with a reason.
- [ ] BR-004-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-004/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Independent quality owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-005

**Define the target and channel matrix**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 2 · blocked · baseline/targets

**Dependents** BR-006, BR-007, BR-009, BR-075, BR-088

**Write scope** `spec/baseline/targets.md`, `tests/acceptance/BR-005/`

**Exclusive group** scope/baseline. No claim or execution authority is granted.

**Prerequisites** [BR-001](../../docs/backlog/r1-baseline.md#br-001). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Bind OS, CPU, libc, channel, distribution form, device needs and verification host to a unique target ID. Record the boundary, changes, explicit exclusions and case IDs in `spec/baseline/targets.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-005-P · Reconcile eight standalone IDs against the build graph and smoke matrix and distinguish six native package leaves.
- [ ] BR-005-N · Do not treat a cross-build, unavailable runner or optional hardware as executed coverage.
- [ ] BR-005-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-005/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-006

**Prepare a hermetic comparison laboratory**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 3 · blocked · qa/reference

**Dependents** BR-008

**Write scope** `spec/qa/reference.md`, `tests/acceptance/BR-006/`

**Exclusive group** scope/qa. No claim or execution authority is granted.

**Prerequisites** [BR-002](../../docs/backlog/r1-baseline.md#br-002), [BR-004](../../docs/backlog/r1-baseline.md#br-004), [BR-005](../../docs/backlog/r1-baseline.md#br-005). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/scripts/ci-test-ts.ts) · A24 Evidence · [docs/QA.md](../../docs/QA.md) · Read-only source, isolated fixtures and second verifier.

**Output** Specify isolated clean homes, no external egress, reviewed binary inputs, mock transports, fixed clocks, resource budgets and cleanup. Record the boundary, changes, explicit exclusions and case IDs in `spec/qa/reference.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-006-P · Repeat a benign fixture in two fresh environments and compare normalized observations.
- [ ] BR-006-N · A network attempt, unapproved dependency install or changed host file fails the run.
- [ ] BR-006-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-006/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Independent quality owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-007

**Freeze the parity requirement graph**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 3 · blocked · qa/coverage

**Dependents** BR-008, BR-010, BR-091

**Write scope** `spec/qa/coverage.md`, `tests/acceptance/BR-007/`

**Exclusive group** scope/qa. No claim or execution authority is granted.

**Prerequisites** [BR-003](../../docs/backlog/r1-baseline.md#br-003), [BR-004](../../docs/backlog/r1-baseline.md#br-004), [BR-005](../../docs/backlog/r1-baseline.md#br-005). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/scripts/ci-test-ts.ts) · A24 Evidence · [docs/QA.md](../../docs/QA.md) · Read-only source, isolated fixtures and second verifier.

**Output** Assign stable capability IDs, primary owners, contexts, target cells, expected and forbidden effects, fixture IDs and exception reviewers. Record the boundary, changes, explicit exclusions and case IDs in `spec/qa/coverage.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-007-P · Show that every identified entry is classified, including private-package user surfaces.
- [ ] BR-007-N · Fail the graph on orphan, duplicate, unknown, circular or silently removed requirements.
- [ ] BR-007-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-007/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Independent quality owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-008

**Define golden evidence and differential reporting**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 4 · blocked · qa/oracles

**Dependents** BR-014, BR-019, BR-022, BR-055, BR-090, BR-092, BR-097

**Write scope** `spec/qa/oracles.md`, `tests/acceptance/BR-008/`

**Exclusive group** scope/qa. No claim or execution authority is granted.

**Prerequisites** [BR-006](../../docs/backlog/r1-baseline.md#br-006), [BR-007](../../docs/backlog/r1-baseline.md#br-007). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/scripts/ci-test-ts.ts) · A24 Evidence · [docs/QA.md](../../docs/QA.md) · Read-only source, isolated fixtures and second verifier.

**Output** Specify independent expected results, versioned normalizers and reference versus candidate result records. Record the boundary, changes, explicit exclusions and case IDs in `spec/qa/oracles.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-008-P · A known timing-only variation compares equal while order and identity remain distinguishable.
- [ ] BR-008-N · Mutate output, target, reviewer or expected effect in an inert fixture and require failure.
- [ ] BR-008-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-008/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Independent quality owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-009

**Lock the Rust dependency and build boundary**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 3 · blocked · runtime/build

**Dependents** BR-014, BR-019, BR-022, BR-031, BR-088, BR-091

**Write scope** `spec/runtime/build.md`, `tests/acceptance/BR-009/`, `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`

**Exclusive group** scope/runtime. No claim or execution authority is granted.

**Prerequisites** [BR-002](../../docs/backlog/r1-baseline.md#br-002), [BR-005](../../docs/backlog/r1-baseline.md#br-005). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Document the pinned toolchain, library extraction decisions, workspace patches, optional dependencies and reproducible target recipes. Record the boundary, changes, explicit exclusions and case IDs in `spec/runtime/build.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-009-P · Resolve the locked graph on two clean hosts with matching target and feature selection.
- [ ] BR-009-N · Flag toolchain floor conflicts, embedded control-plane JS or dynamic package retrieval.
- [ ] BR-009-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-009/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-010

**Specify the mission and event lifecycle**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 4 · blocked · core/mission

**Dependents** BR-011, BR-012, BR-013, BR-014, BR-024

**Write scope** `spec/core/mission.md`, `tests/acceptance/BR-010/`

**Exclusive group** scope/core. No claim or execution authority is granted.

**Prerequisites** [BR-007](../../docs/backlog/r1-baseline.md#br-007). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/agent/src/agent-loop.ts) · A05 Runtime · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Local synthetic provider, injected clock and interruption.

**Output** Define intent, acceptance, actor, parent, tenant, event sequence, worker location, grant, limits and final state. Record the boundary, changes, explicit exclusions and case IDs in `spec/core/mission.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-010-P · Replay a mission with two children and derive the same visible state in each client.
- [ ] BR-010-N · Reject conflicting sequence reuse and a child requesting wider authority.
- [ ] BR-010-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-010/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-011

**Define permission and consent decisions**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 5 · blocked · core/policy

**Dependents** BR-012, BR-013, BR-017, BR-019, BR-021, BR-087

**Write scope** `spec/core/policy.md`, `tests/acceptance/BR-011/`

**Exclusive group** scope/core. No claim or execution authority is granted.

**Prerequisites** [BR-010](../../docs/backlog/r1-baseline.md#br-010). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/tools/registry.ts) · A16 Policy · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Explicit capability and revocation fixtures.

**Output** Specify read, propose, mutate and publish capabilities, explicit denial precedence, resource versions, origin and revocation. Record the boundary, changes, explicit exclusions and case IDs in `spec/core/policy.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-011-P · Re-evaluate a scoped operation with the identical grant through direct and delegated calls.
- [ ] BR-011-N · Reject expired grants, untrusted sources and target changes after review.
- [ ] BR-011-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-011/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Policy owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-012

**Define execution eligibility and cost boundaries**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 6 · blocked · core/routing

**Dependents** BR-023, BR-024, BR-026, BR-030, BR-033, BR-036, BR-049, BR-051

**Write scope** `spec/core/routing.md`, `tests/acceptance/BR-012/`

**Exclusive group** scope/core. No claim or execution authority is granted.

**Prerequisites** [BR-010](../../docs/backlog/r1-baseline.md#br-010), [BR-011](../../docs/backlog/r1-baseline.md#br-011). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/ai/src/api-registry.ts) · A21 Routing · [docs/PROVIDER-ENTITLEMENTS.md](../../docs/PROVIDER-ENTITLEMENTS.md) · Offline synthetic routes and separate eligibility review.

**Output** Separate identity, grant, operating mode, capability, payer, allowance evidence, expiry and local admission. Record the boundary, changes, explicit exclusions and case IDs in `spec/core/routing.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-012-P · Two synthetic lanes isolate an exhausted pool while an unrelated permitted lane progresses.
- [ ] BR-012-N · Unknown billing, inherited dummy configuration or interactive-only scheduling must cause zero dispatch.
- [ ] BR-012-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-012/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Provider interoperability owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-013

**Define the connector and tool effect contract**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 6 · blocked · core/effects

**Dependents** BR-029, BR-047, BR-048, BR-061, BR-073, BR-083

**Write scope** `spec/core/effects.md`, `tests/acceptance/BR-013/`

**Exclusive group** scope/core. No claim or execution authority is granted.

**Prerequisites** [BR-010](../../docs/backlog/r1-baseline.md#br-010), [BR-011](../../docs/backlog/r1-baseline.md#br-011). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/tools/registry.ts) · A16 Policy · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Explicit capability and revocation fixtures.

**Output** Version schemas for discovery, preview, consent, invocation, receipt, cancellation and reconciliation with operation keys. Record the boundary, changes, explicit exclusions and case IDs in `spec/core/effects.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-013-P · A fake local connector records intent before dispatch and one matching receipt after confirmation.
- [ ] BR-013-N · Withhold retry or publication after an ambiguous receipt or changed audience.
- [ ] BR-013-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-013/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Policy owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

