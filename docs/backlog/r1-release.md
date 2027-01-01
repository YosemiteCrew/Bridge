# R1 · CI, distributions and decision

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-091

**Provision reproducible CI inputs**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 4 · blocked · ci/bootstrap

**Dependents** BR-092, BR-093, BR-096

**Write scope** `spec/ci/bootstrap.md`, `tests/acceptance/BR-091/`, `ci/toolchain.lock`, `.cargo/config.toml`, `tools/bridge-ci/src/bootstrap.rs`

**Exclusive group** scope/ci. No claim or execution authority is granted.

**Prerequisites** [BR-009](../../docs/backlog/r1-baseline.md#br-009), [BR-007](../../docs/backlog/r1-baseline.md#br-007). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A25 CI · [docs/CI.md](../../docs/CI.md) · Pinned tools, approved capacity and inactive templates.

**Output** Specify lockfile, pinned toolchain and components, licensed runner catalog, offline registry mirror and signed tool manifest. Implement the CI command interface in CI.md. Record the boundary, changes, explicit exclusions and case IDs in `spec/ci/bootstrap.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-091-P · Rebuild a fixture twice on a clean pinned image. Compare tool hashes, test inventory and outputs.
- [ ] BR-091-N · Reject absent crates, network fetches, missing pinned tools or an unapproved runner before testing.
- [ ] BR-091-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-091/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Build assurance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-092

**Activate required Rust PR gates in isolation**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 5 · blocked · ci/checks

**Dependents** BR-094, BR-095

**Write scope** `spec/ci/checks.md`, `tests/acceptance/BR-092/`, `.github/workflow-templates/rust-pr.yml`, `tools/bridge-ci/src/checks.rs`

**Exclusive group** scope/ci. No claim or execution authority is granted.

**Prerequisites** [BR-091](../../docs/backlog/r1-release.md#br-091), [BR-008](../../docs/backlog/r1-baseline.md#br-008). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A25 CI · [docs/CI.md](../../docs/CI.md) · Pinned tools, approved capacity and inactive templates.

**Output** Validate routing and required aggregation for formatting, strict lint, unit and integration, documentation, protocol and coverage jobs. Keep credentials absent. Record the boundary, changes, explicit exclusions and case IDs in `spec/ci/checks.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-092-P · Verify identical required results on cold and warm runs. An intentionally failing test must turn the required check red.
- [ ] BR-092-N · Missing files, partial diffs, skipped required cells, empty tests and zero-byte evidence fail closed.
- [ ] BR-092-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-092/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Build assurance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-093

**Gate dependencies, license obligations and defensive checks**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 5 · blocked · ci/supply

**Dependents** BR-094, BR-095, BR-096

**Write scope** `spec/ci/supply.md`, `tests/acceptance/BR-093/`, `deny.toml`, `tools/bridge-ci/src/supply.rs`

**Exclusive group** scope/ci. No claim or execution authority is granted.

**Prerequisites** [BR-091](../../docs/backlog/r1-release.md#br-091), [BR-002](../../docs/backlog/r1-baseline.md#br-002). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A25 CI · [docs/CI.md](../../docs/CI.md) · Pinned tools, approved capacity and inactive templates.

**Output** Define offline advisory freshness, deny policy, static checks, secret hygiene and CycloneDX output per dependency graph. Record the boundary, changes, explicit exclusions and case IDs in `spec/ci/supply.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-093-P · Compare package identities and license decisions to an independently enumerated fixture graph.
- [ ] BR-093-N · Reject a stale database, unknown license or deliberately invalid inert policy sample. Never print values.
- [ ] BR-093-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-093/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Build assurance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-094

**Stage protected Sonar and quality-gate evidence**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 6 · blocked · ci/sonar

**Dependents** BR-106

**Write scope** `spec/ci/sonar.md`, `tests/acceptance/BR-094/`, `.github/workflow-templates/sonar.yml`, `tools/bridge-ci/src/sonar.rs`

**Exclusive group** scope/ci. No claim or execution authority is granted.

**Prerequisites** [BR-092](../../docs/backlog/r1-release.md#br-092), [BR-093](../../docs/backlog/r1-release.md#br-093). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A25 CI · [docs/CI.md](../../docs/CI.md) · Pinned tools, approved capacity and inactive templates.

**Output** Bind a reviewed default-branch SHA and approved server to Rust LCOV, source mapping and the official pinned scanner. Require project permission before activation. Record the boundary, changes, explicit exclusions and case IDs in `spec/ci/sonar.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-094-P · A synthetic scanner adapter reports the correct revision, imported executable lines and a passing quality gate.
- [ ] BR-094-N · Missing approval, unset secret, unreachable server, timeout, stale revision and absent measures block the result.
- [ ] BR-094-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-094/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Build assurance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-095

**Benchmark CI scheduling and caches**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 6 · blocked · ci/latency

**Dependents** BR-106

**Write scope** `spec/ci/latency.md`, `tests/acceptance/BR-095/`, `.github/workflow-templates/cache-prime.yml`, `tools/bridge-ci/src/latency.rs`

**Exclusive group** scope/ci. No claim or execution authority is granted.

**Prerequisites** [BR-092](../../docs/backlog/r1-release.md#br-092), [BR-093](../../docs/backlog/r1-release.md#br-093). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A25 CI · [docs/CI.md](../../docs/CI.md) · Pinned tools, approved capacity and inactive templates.

**Output** Track queue and execution spans for exact inventory strata, bound concurrency and validate restoration by OS, architecture, target and toolchain. Record the boundary, changes, explicit exclusions and case IDs in `spec/ci/latency.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-095-P · Report median and p95 time to first useful failure and complete evidence on matched cold and warm trials.
- [ ] BR-095-N · Force a lockfile and target change. Reject stale hits, hidden tests and cross-trust writes.
- [ ] BR-095-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-095/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Build assurance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-096

**Build native candidates and attest exact artifacts**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 9 · blocked · ci/native

**Dependents** BR-097

**Write scope** `spec/ci/native.md`, `tests/acceptance/BR-096/`, `.github/workflow-templates/native.yml`, `tools/bridge-ci/src/native.rs`

**Exclusive group** scope/ci. No claim or execution authority is granted.

**Prerequisites** [BR-088](../../docs/backlog/r1-experience.md#br-088), [BR-091](../../docs/backlog/r1-release.md#br-091), [BR-093](../../docs/backlog/r1-release.md#br-093). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A25 CI · [docs/CI.md](../../docs/CI.md) · Pinned tools, approved capacity and inactive templates.

**Output** Join eight host-target cells to an immutable digest manifest with OS findings, notices and SBOM. Separate provenance approval from builds. Record the boundary, changes, explicit exclusions and case IDs in `spec/ci/native.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-096-P · Verify subject, issuer, workflow, ref, source and artifact digests on a clean verifier without rebuilding.
- [ ] BR-096-N · Reject substituted archives, partial reruns, missing platform signatures, expired receipts and unverified identity.
- [ ] BR-096-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-096/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Build assurance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-097

**Independently verify native installation and rollback**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 10 · blocked · ci/installer

**Dependents** BR-098, BR-099, BR-100, BR-101, BR-102, BR-103, BR-104, BR-105

**Write scope** `spec/ci/installer.md`, `tests/acceptance/BR-097/`, `.github/workflow-templates/signed-rehearsal.yml`, `tools/bridge-ci/src/installer.rs`

**Exclusive group** scope/ci. No claim or execution authority is granted.

**Prerequisites** [BR-096](../../docs/backlog/r1-release.md#br-096), [BR-008](../../docs/backlog/r1-baseline.md#br-008). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A25 CI · [docs/CI.md](../../docs/CI.md) · Pinned tools, approved capacity and inactive templates.

**Output** Deliver the clean-host verification harness and signed observation schema. Retain logs by candidate digest for each channel. Record the boundary, changes, explicit exclusions and case IDs in `spec/ci/installer.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-097-P · A second host installs, upgrades, launches offline, rolls back, then uninstalls while preserving a sample profile.
- [ ] BR-097-N · Detect partial installation, incompatible prior state, wrong architecture and stale update manifest.
- [ ] BR-097-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-097/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Build assurance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-098

**Qualify Linux glibc x64 distribution**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 16 · blocked · targets/x86_64-unknown-linux-gnu

**Dependents** BR-106

**Write scope** `spec/targets/x86_64-unknown-linux-gnu.md`, `tests/acceptance/BR-098/`

**Exclusive group** scope/targets. No claim or execution authority is granted.

**Prerequisites** [BR-097](../../docs/backlog/r1-release.md#br-097), [BR-082](../../docs/backlog/r1-experience.md#br-082), [BR-089](../../docs/backlog/r1-experience.md#br-089), [BR-058](../../docs/backlog/r1-interfaces.md#br-058). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Produce the ELF tar archive for x86_64-unknown-linux-gnu and record glibc floor, X11 and case sensitivity. Exercise every applicable distribution channel. Record the boundary, changes, explicit exclusions and case IDs in `spec/targets/x86_64-unknown-linux-gnu.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-098-P · A second Linux glibc x64 host verifies candidate digest, package selection, completion, launch, update and rollback against a preserved profile.
- [ ] BR-098-N · Refuse a mismatched target, missing integrity receipt or damaged update. Emulation cannot close this cell.
- [ ] BR-098-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-098/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-099

**Qualify Linux glibc arm64 distribution**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 16 · blocked · targets/aarch64-unknown-linux-gnu

**Dependents** BR-106

**Write scope** `spec/targets/aarch64-unknown-linux-gnu.md`, `tests/acceptance/BR-099/`

**Exclusive group** scope/targets. No claim or execution authority is granted.

**Prerequisites** [BR-097](../../docs/backlog/r1-release.md#br-097), [BR-082](../../docs/backlog/r1-experience.md#br-082), [BR-089](../../docs/backlog/r1-experience.md#br-089), [BR-058](../../docs/backlog/r1-interfaces.md#br-058). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Produce the ELF tar archive for aarch64-unknown-linux-gnu and record arm64 loaders, Wayland permissions and file locks. Exercise every applicable distribution channel. Record the boundary, changes, explicit exclusions and case IDs in `spec/targets/aarch64-unknown-linux-gnu.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-099-P · A second Linux glibc arm64 host verifies candidate digest, package selection, completion, launch, update and rollback against a preserved profile.
- [ ] BR-099-N · Refuse a mismatched target, missing integrity receipt or damaged update. Emulation cannot close this cell.
- [ ] BR-099-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-099/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-100

**Qualify Linux musl x64 distribution**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 16 · blocked · targets/x86_64-unknown-linux-musl

**Dependents** BR-106

**Write scope** `spec/targets/x86_64-unknown-linux-musl.md`, `tests/acceptance/BR-100/`

**Exclusive group** scope/targets. No claim or execution authority is granted.

**Prerequisites** [BR-097](../../docs/backlog/r1-release.md#br-097), [BR-082](../../docs/backlog/r1-experience.md#br-082), [BR-089](../../docs/backlog/r1-experience.md#br-089), [BR-058](../../docs/backlog/r1-interfaces.md#br-058). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Produce the musl tar archive for x86_64-unknown-linux-musl and record Alpine loader, PTY and no glibc assumption. Exercise every applicable distribution channel. Record the boundary, changes, explicit exclusions and case IDs in `spec/targets/x86_64-unknown-linux-musl.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-100-P · A second Linux musl x64 host verifies candidate digest, package selection, completion, launch, update and rollback against a preserved profile.
- [ ] BR-100-N · Refuse a mismatched target, missing integrity receipt or damaged update. Emulation cannot close this cell.
- [ ] BR-100-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-100/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-101

**Qualify Linux musl arm64 distribution**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 16 · blocked · targets/aarch64-unknown-linux-musl

**Dependents** BR-106

**Write scope** `spec/targets/aarch64-unknown-linux-musl.md`, `tests/acceptance/BR-101/`

**Exclusive group** scope/targets. No claim or execution authority is granted.

**Prerequisites** [BR-097](../../docs/backlog/r1-release.md#br-097), [BR-082](../../docs/backlog/r1-experience.md#br-082), [BR-089](../../docs/backlog/r1-experience.md#br-089), [BR-058](../../docs/backlog/r1-interfaces.md#br-058). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Produce the musl tar archive for aarch64-unknown-linux-musl and record Alpine arm64, signals and certificate paths. Exercise every applicable distribution channel. Record the boundary, changes, explicit exclusions and case IDs in `spec/targets/aarch64-unknown-linux-musl.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-101-P · A second Linux musl arm64 host verifies candidate digest, package selection, completion, launch, update and rollback against a preserved profile.
- [ ] BR-101-N · Refuse a mismatched target, missing integrity receipt or damaged update. Emulation cannot close this cell.
- [ ] BR-101-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-101/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-102

**Qualify macOS Intel distribution**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 16 · blocked · targets/x86_64-apple-darwin

**Dependents** BR-106

**Write scope** `spec/targets/x86_64-apple-darwin.md`, `tests/acceptance/BR-102/`

**Exclusive group** scope/targets. No claim or execution authority is granted.

**Prerequisites** [BR-097](../../docs/backlog/r1-release.md#br-097), [BR-082](../../docs/backlog/r1-experience.md#br-082), [BR-089](../../docs/backlog/r1-experience.md#br-089), [BR-058](../../docs/backlog/r1-interfaces.md#br-058). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Produce the signed and notarized package for x86_64-apple-darwin and record Intel host, minimum supported OS and APFS clone. Exercise every applicable distribution channel. Record the boundary, changes, explicit exclusions and case IDs in `spec/targets/x86_64-apple-darwin.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-102-P · A second macOS Intel host verifies candidate digest, package selection, completion, launch, update and rollback against a preserved profile.
- [ ] BR-102-N · Refuse a mismatched target, missing integrity receipt or damaged update. Emulation cannot close this cell.
- [ ] BR-102-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-102/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-103

**Qualify macOS Apple Silicon distribution**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 16 · blocked · targets/aarch64-apple-darwin

**Dependents** BR-106

**Write scope** `spec/targets/aarch64-apple-darwin.md`, `tests/acceptance/BR-103/`

**Exclusive group** scope/targets. No claim or execution authority is granted.

**Prerequisites** [BR-097](../../docs/backlog/r1-release.md#br-097), [BR-082](../../docs/backlog/r1-experience.md#br-082), [BR-089](../../docs/backlog/r1-experience.md#br-089), [BR-058](../../docs/backlog/r1-interfaces.md#br-058). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Produce the signed and notarized package for aarch64-apple-darwin and record native arm64, microphone permission and APFS recovery. Exercise every applicable distribution channel. Record the boundary, changes, explicit exclusions and case IDs in `spec/targets/aarch64-apple-darwin.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-103-P · A second macOS Apple Silicon host verifies candidate digest, package selection, completion, launch, update and rollback against a preserved profile.
- [ ] BR-103-N · Refuse a mismatched target, missing integrity receipt or damaged update. Emulation cannot close this cell.
- [ ] BR-103-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-103/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-104

**Qualify Windows x64 distribution**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 16 · blocked · targets/x86_64-pc-windows-msvc

**Dependents** BR-106, BR-142

**Write scope** `spec/targets/x86_64-pc-windows-msvc.md`, `tests/acceptance/BR-104/`

**Exclusive group** scope/targets. No claim or execution authority is granted.

**Prerequisites** [BR-097](../../docs/backlog/r1-release.md#br-097), [BR-082](../../docs/backlog/r1-experience.md#br-082), [BR-089](../../docs/backlog/r1-experience.md#br-089), [BR-058](../../docs/backlog/r1-interfaces.md#br-058). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Produce the signed ZIP payload and MSIX where approved for x86_64-pc-windows-msvc and record Authenticode, ConPTY, paths and block cloning. Exercise every applicable distribution channel. Record the boundary, changes, explicit exclusions and case IDs in `spec/targets/x86_64-pc-windows-msvc.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-104-P · A second Windows x64 host verifies candidate digest, package selection, completion, launch, update and rollback against a preserved profile.
- [ ] BR-104-N · Refuse a mismatched target, missing integrity receipt or damaged update. Emulation cannot close this cell.
- [ ] BR-104-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-104/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-105

**Qualify Windows arm64 distribution**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 16 · blocked · targets/aarch64-pc-windows-msvc

**Dependents** BR-106, BR-142

**Write scope** `spec/targets/aarch64-pc-windows-msvc.md`, `tests/acceptance/BR-105/`

**Exclusive group** scope/targets. No claim or execution authority is granted.

**Prerequisites** [BR-097](../../docs/backlog/r1-release.md#br-097), [BR-082](../../docs/backlog/r1-experience.md#br-082), [BR-089](../../docs/backlog/r1-experience.md#br-089), [BR-058](../../docs/backlog/r1-interfaces.md#br-058). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/.github/workflows/ci.yml) · A01 Distribution · [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md) · Native host, approved distribution channel and rights ledger.

**Output** Produce the signed ARM64 payload and MSIX where approved for aarch64-pc-windows-msvc and record native ARM64 host, pipe handling and ProjFS fallback. Exercise every applicable distribution channel. Record the boundary, changes, explicit exclusions and case IDs in `spec/targets/aarch64-pc-windows-msvc.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-105-P · A second Windows arm64 host verifies candidate digest, package selection, completion, launch, update and rollback against a preserved profile.
- [ ] BR-105-N · Refuse a mismatched target, missing integrity receipt or damaged update. Emulation cannot close this cell.
- [ ] BR-105-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-105/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Release engineering owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-106

**Reconcile all R1 evidence and unresolved scope**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 17 · blocked · validation/closure

**Dependents** BR-107

**Write scope** `spec/validation/closure.md`, `tests/acceptance/BR-106/`

**Exclusive group** scope/validation. No claim or execution authority is granted.

**Prerequisites** [BR-020](../../docs/backlog/r1-core.md#br-020), [BR-033](../../docs/backlog/r1-tools.md#br-033), [BR-034](../../docs/backlog/r1-tools.md#br-034), [BR-043](../../docs/backlog/r1-tools.md#br-043), [BR-044](../../docs/backlog/r1-tools.md#br-044), [BR-047](../../docs/backlog/r1-tools.md#br-047), [BR-048](../../docs/backlog/r1-tools.md#br-048), [BR-060](../../docs/backlog/r1-interfaces.md#br-060), [BR-062](../../docs/backlog/r1-interfaces.md#br-062), [BR-064](../../docs/backlog/r1-interfaces.md#br-064), [BR-070](../../docs/backlog/r1-experience.md#br-070), [BR-073](../../docs/backlog/r1-experience.md#br-073), [BR-074](../../docs/backlog/r1-experience.md#br-074), [BR-077](../../docs/backlog/r1-experience.md#br-077), [BR-079](../../docs/backlog/r1-experience.md#br-079), [BR-084](../../docs/backlog/r1-experience.md#br-084), [BR-087](../../docs/backlog/r1-experience.md#br-087), [BR-090](../../docs/backlog/r1-experience.md#br-090), [BR-094](../../docs/backlog/r1-release.md#br-094), [BR-095](../../docs/backlog/r1-release.md#br-095), [BR-098](../../docs/backlog/r1-release.md#br-098), [BR-099](../../docs/backlog/r1-release.md#br-099), [BR-100](../../docs/backlog/r1-release.md#br-100), [BR-101](../../docs/backlog/r1-release.md#br-101), [BR-102](../../docs/backlog/r1-release.md#br-102), [BR-103](../../docs/backlog/r1-release.md#br-103), [BR-104](../../docs/backlog/r1-release.md#br-104), [BR-105](../../docs/backlog/r1-release.md#br-105). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/scripts/ci-test-ts.ts) · A24 Evidence · [docs/QA.md](../../docs/QA.md) · Read-only source, isolated fixtures and second verifier.

**Output** Join every approved capability, test selector, license, target, channel and entitlement to one immutable candidate. Produce the exact missing-ID list. Record the boundary, changes, explicit exclusions and case IDs in `spec/validation/closure.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-106-P · An independent verifier traverses every required edge and checks fixtures, digests and approved exceptions.
- [ ] BR-106-N · One omitted, untested, blocked, stale or inapplicable-without-proof required ID fails closure.
- [ ] BR-106-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-106/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Independent quality owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-107

**Decide whether to release the parity candidate**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 18 · blocked · validation/r1

**Dependents** BR-108, BR-112, BR-127, BR-135

**Write scope** `spec/validation/r1.md`, `tests/acceptance/BR-107/`

**Exclusive group** scope/validation. No claim or execution authority is granted.

**Prerequisites** [BR-106](../../docs/backlog/r1-release.md#br-106). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/scripts/ci-test-ts.ts) · A24 Evidence · [docs/QA.md](../../docs/QA.md) · Read-only source, isolated fixtures and second verifier.

**Output** Prepare a signed decision record, qualified scope, migration notes, support matrix, known gaps, rollback owner and recovery drill. Record the boundary, changes, explicit exclusions and case IDs in `spec/validation/r1.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-107-P · A reviewer separate from the implementer reproduces the end-to-end journeys from the same packages and confirms all gates.
- [ ] BR-107-N · Record HOLD on any open required row. Do not publish, deploy or change visibility from this task.
- [ ] BR-107-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-107/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Independent quality owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

