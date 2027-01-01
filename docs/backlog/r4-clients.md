# R4 · Mobile, handheld and web

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-135

**Specify companion trust and synchronization**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R4 · P0 · wave 21 · planned · clients/contract

**Dependents** BR-136, BR-138, BR-140, BR-142

**Write scope** `spec/clients/contract.md`, `tests/acceptance/BR-135/`, `crates/bridge-clients/src/contract.rs`

**Exclusive group** scope/clients. No claim or execution authority is granted.

**Prerequisites** [BR-107](../../docs/backlog/r1-release.md#br-107), [BR-110](../../docs/backlog/r2-factory.md#br-110). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A29 Companions · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Approved device, channel and signing evidence where applicable.

**Output** Define a minimal read, pause and approve protocol with device revocation, offline snapshots and accessible intent flow. Record the boundary, changes, explicit exclusions and case IDs in `spec/clients/contract.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-135-P · Replay device reconnect, version mismatch and expired approval against the desktop event stream.
- [ ] BR-135-N · An offline device cannot authorize a new action or claim current remote state.
- [ ] BR-135-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-135/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform release owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-136

**Qualify iOS simulator and physical-device builds**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R4 · P2 · wave 22 · planned · clients/ios

**Dependents** BR-137

**Write scope** `spec/clients/ios.md`, `tests/acceptance/BR-136/`, `crates/bridge-clients/src/ios.rs`, `.github/workflow-templates/companions.yml`

**Exclusive group** scope/companion-workflow. No claim or execution authority is granted.

**Prerequisites** [BR-135](../../docs/backlog/r4-clients.md#br-135). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A29 Companions · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Approved device, channel and signing evidence where applicable.

**Output** Lock Xcode, supported OS range, scheme, capabilities, dependency checksums and archive settings. Produce simulator results and unsigned archive. Record the boundary, changes, explicit exclusions and case IDs in `spec/clients/ios.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-136-P · Run accessibility, suspend, reconnect and clean install on a simulator and an approved physical device build.
- [ ] BR-136-N · Fail mismatched version, missing privacy declarations and production credentials in test builds.
- [ ] BR-136-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-136/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform release owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-137

**Gate iOS signing and TestFlight review**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R4 · P2 · wave 23 · planned · distribution/ios

**Dependents** BR-144

**Write scope** `spec/distribution/ios.md`, `tests/acceptance/BR-137/`, `crates/bridge-distribution/src/ios.rs`, `.github/workflow-templates/companions.yml`

**Exclusive group** scope/companion-workflow. No claim or execution authority is granted.

**Prerequisites** [BR-136](../../docs/backlog/r4-clients.md#br-136). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A29 Companions · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Approved device, channel and signing evidence where applicable.

**Output** Define isolated signing, distribution profile checks, IPA export, App Store Connect validation, TestFlight and separate App Store review receipts. Record the boundary, changes, explicit exclusions and case IDs in `spec/distribution/ios.md`. Keep restricted evidence outside the repository.

**Rights check** Review the exact IPA, source bundle and distribution terms for TestFlight and App Store separately. Require matching revision, digest, notices and applicable installation material. A configurable custom EULA does not establish compatibility. Assume no exception or dual license. See [licensing](../../docs/LICENSING.md).

**Independent acceptance**

- [ ] BR-137-P · Match signed IPA metadata, team authorization, build number, device smoke and processed beta receipt for one revision.
- [ ] BR-137-N · Expired profile, rejected processing or absent independent promotion decision blocks release.
- [ ] BR-137-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-137/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform release owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-138

**Qualify Android host and emulator builds**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R4 · P2 · wave 22 · planned · clients/android

**Dependents** BR-139

**Write scope** `spec/clients/android.md`, `tests/acceptance/BR-138/`, `crates/bridge-clients/src/android.rs`, `.github/workflow-templates/companions.yml`

**Exclusive group** scope/companion-workflow. No claim or execution authority is granted.

**Prerequisites** [BR-135](../../docs/backlog/r4-clients.md#br-135). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A29 Companions · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Approved device, channel and signing evidence where applicable.

**Output** Lock JDK, SDK, Gradle wrapper and dependencies. Produce lint, local tests, emulator observations, APK and unsigned AAB. Record the boundary, changes, explicit exclusions and case IDs in `spec/clients/android.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-138-P · Compare supported APIs and one physical-device lifecycle with keyboard and screen reader flows.
- [ ] BR-138-N · Block ABI drift, absent device tests, placeholder configuration and wrong build variant.
- [ ] BR-138-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-138/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform release owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-139

**Gate Android signing and Play testing**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R4 · P2 · wave 23 · planned · distribution/android

**Dependents** BR-144

**Write scope** `spec/distribution/android.md`, `tests/acceptance/BR-139/`, `crates/bridge-distribution/src/android.rs`, `.github/workflow-templates/companions.yml`

**Exclusive group** scope/companion-workflow. No claim or execution authority is granted.

**Prerequisites** [BR-138](../../docs/backlog/r4-clients.md#br-138). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A29 Companions · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Approved device, channel and signing evidence where applicable.

**Output** Separate upload signing from Play App Signing. Record bundle identity, generated split verification, internal track and production review. Record the boundary, changes, explicit exclusions and case IDs in `spec/distribution/android.md`. Keep restricted evidence outside the repository.

**Rights check** Review the exact AAB, generated APK variants, signing path and channel terms against the matching source bundle, build and applicable installation material and notices. An approved internal track cannot establish production distribution rights. See [licensing](../../docs/LICENSING.md).

**Independent acceptance**

- [ ] BR-139-P · Compare delivered APK signer and version code with the approved internal-track build.
- [ ] BR-139-N · Hold wrong signing lineage, stale version codes, track mismatch and absent staged rollout stop plan.
- [ ] BR-139-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-139/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform release owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-140

**Build immutable web and PWA distributions**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R4 · P2 · wave 22 · planned · clients/web

**Dependents** BR-141, BR-143

**Write scope** `spec/clients/web.md`, `tests/acceptance/BR-140/`, `crates/bridge-clients/src/web.rs`, `.github/workflow-templates/companions.yml`

**Exclusive group** scope/companion-workflow. No claim or execution authority is granted.

**Prerequisites** [BR-135](../../docs/backlog/r4-clients.md#br-135). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A29 Companions · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Approved device, channel and signing evidence where applicable.

**Output** Specify locked web build, asset digest index, accessibility, service worker versioning and offline stale-state behavior. Record the boundary, changes, explicit exclusions and case IDs in `spec/clients/web.md`. Keep restricted evidence outside the repository.

**Rights check** Bind every delivered web or PWA bundle and running revision to its digest, matching Corresponding Source, applicable build and installation material and notices. Test §6 and §13 where applicable. A working URL serving another build fails. Exclude credentials, user data and environment dumps. See [licensing](../../docs/LICENSING.md).

**Independent acceptance**

- [ ] BR-140-P · Test clean install, reload, controlled cache invalidation and rollback to the previous immutable bundle in local browsers.
- [ ] BR-140-N · Fail mixed revisions, cached sensitive data and unsupported offline approvals.
- [ ] BR-140-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-140/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform release owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-141

**Rehearse web promotion and rollback**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R4 · P2 · wave 23 · planned · distribution/web

**Dependents** BR-144

**Write scope** `spec/distribution/web.md`, `tests/acceptance/BR-141/`, `crates/bridge-distribution/src/web.rs`, `.github/workflow-templates/companions.yml`

**Exclusive group** scope/companion-workflow. No claim or execution authority is granted.

**Prerequisites** [BR-140](../../docs/backlog/r4-clients.md#br-140). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A29 Companions · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Approved device, channel and signing evidence where applicable.

**Output** Prepare a content-addressed bundle, headers, health assertions, previous manifest and independent rollback receipt. Record the boundary, changes, explicit exclusions and case IDs in `spec/distribution/web.md`. Keep restricted evidence outside the repository.

**Rights check** Verify that the live source offer matches the active revision and artifact digest after promotion. Roll back both the deployed bundle and source link, then compare the previous source digest and notices. A successful response with stale source fails. See [licensing](../../docs/LICENSING.md).

**Independent acceptance**

- [ ] BR-141-P · Switch two local origins between immutable versions, confirm health and restore the earlier manifest.
- [ ] BR-141-N · Do not treat an accepted hook or upload as verified deployment.
- [ ] BR-141-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-141/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform release owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-142

**Decide the supported Windows mobile experience**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R4 · P3 · wave 22 · planned · clients/windows-choice

**Dependents** BR-143

**Write scope** `spec/clients/windows-choice.md`, `tests/acceptance/BR-142/`, `crates/bridge-clients/src/windows_choice.rs`, `.github/workflow-templates/companions.yml`

**Exclusive group** scope/companion-workflow. No claim or execution authority is granted.

**Prerequisites** [BR-135](../../docs/backlog/r4-clients.md#br-135), [BR-104](../../docs/backlog/r1-release.md#br-104), [BR-105](../../docs/backlog/r1-release.md#br-105). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A29 Companions · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Approved device, channel and signing evidence where applicable.

**Output** Record a product decision between supported Windows handheld hardware and an installable PWA, including exact OS, devices and channel. Record the boundary, changes, explicit exclusions and case IDs in `spec/clients/windows-choice.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-142-P · Validate available SDK, store terms, input modes and device supply before selecting the supported option.
- [ ] BR-142-N · Legacy Windows mobile operating systems and unverifiable store assumptions remain out of scope.
- [ ] BR-142-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-142/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform release owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-143

**Verify Windows handheld delivery**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R4 · P3 · wave 23 · planned · distribution/windows

**Dependents** BR-144

**Write scope** `spec/distribution/windows.md`, `tests/acceptance/BR-143/`, `crates/bridge-distribution/src/windows.rs`, `.github/workflow-templates/companions.yml`

**Exclusive group** scope/companion-workflow. No claim or execution authority is granted.

**Prerequisites** [BR-142](../../docs/backlog/r4-clients.md#br-142), [BR-140](../../docs/backlog/r4-clients.md#br-140). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A29 Companions · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Approved device, channel and signing evidence where applicable.

**Output** Test touch, variable scaling, suspend and reconnect on selected supported hardware. Check signed MSIX and Store evidence if native, or controlled PWA installation if web. Record the boundary, changes, explicit exclusions and case IDs in `spec/distribution/windows.md`. Keep restricted evidence outside the repository.

**Rights check** Check the chosen MSIX, Store or PWA delivery terms for the exact bundle and source revision, applicable build and installation material and notices. Hold any unreviewed distribution route. See [licensing](../../docs/LICENSING.md).

**Independent acceptance**

- [ ] BR-143-P · Reinstall and roll back the chosen package on named hardware with independent accessibility observations.
- [ ] BR-143-N · No desktop-only smoke result or unselected form factor can close this gate.
- [ ] BR-143-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-143/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform release owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-144

**Validate cross-platform promotion controls**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R4 · P1 · wave 24 · planned · distribution/channels

**Dependents** None in this snapshot

**Write scope** `spec/distribution/channels.md`, `tests/acceptance/BR-144/`, `crates/bridge-distribution/src/channels.rs`, `.github/workflow-templates/companions.yml`

**Exclusive group** scope/companion-workflow. No claim or execution authority is granted.

**Prerequisites** [BR-137](../../docs/backlog/r4-clients.md#br-137), [BR-139](../../docs/backlog/r4-clients.md#br-139), [BR-141](../../docs/backlog/r4-clients.md#br-141), [BR-143](../../docs/backlog/r4-clients.md#br-143). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A29 Companions · [docs/PLATFORMS.md](../../docs/PLATFORMS.md) · Approved device, channel and signing evidence where applicable.

**Output** Reconcile exact releases, independent approvals, availability, crash thresholds, stop and forward recovery across channels. Record the boundary, changes, explicit exclusions and case IDs in `spec/distribution/channels.md`. Keep restricted evidence outside the repository.

**Rights check** Require an independent rights review per exact binary and distribution channel, including source availability and rollback proof. Never infer cross-channel permission, dual licensing or a future exception. See [licensing](../../docs/LICENSING.md).

**Independent acceptance**

- [ ] BR-144-P · Exercise a dry promotion with one unavailable channel and prove each status remains independent.
- [ ] BR-144-N · A successful beta upload cannot silently authorize public store availability.
- [ ] BR-144-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-144/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Platform release owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

