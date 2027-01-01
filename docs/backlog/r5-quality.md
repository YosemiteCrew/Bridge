# R5 · Enterprise and deployment assurance

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-145

**Define enterprise administration and isolation**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R5 · P0 · wave 22 · planned · enterprise/governance

**Dependents** BR-146, BR-147

**Write scope** `spec/enterprise/governance.md`, `tests/acceptance/BR-145/`, `crates/bridge-enterprise/src/governance.rs`

**Exclusive group** scope/enterprise. No claim or execution authority is granted.

**Prerequisites** [BR-111](../../docs/backlog/r2-factory.md#br-111), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A30 Governance · [docs/GXP.md](../../docs/GXP.md) · Designated intended use, deployment and independent quality role.

**Output** Map SSO, provisioning, groups, role separation, retention, regional boundaries, export and incident responsibilities. Record the boundary, changes, explicit exclusions and case IDs in `spec/enterprise/governance.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-145-P · Use two synthetic tenants and a role change to verify policy evaluation at each new effect.
- [ ] BR-145-N · Reject revoked roles and mixed-tenant retrieval or indexing. Preserve a minimal audit record.
- [ ] BR-145-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-145/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Quality and governance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-146

**Gate software factory delivery**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R5 · P1 · wave 23 · planned · enterprise/delivery

**Dependents** BR-148

**Write scope** `spec/enterprise/delivery.md`, `tests/acceptance/BR-146/`, `crates/bridge-enterprise/src/delivery.rs`

**Exclusive group** scope/enterprise. No claim or execution authority is granted.

**Prerequisites** [BR-145](../../docs/backlog/r5-quality.md#br-145), [BR-117](../../docs/backlog/r2-connectors.md#br-117), [BR-118](../../docs/backlog/r2-connectors.md#br-118). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A30 Governance · [docs/GXP.md](../../docs/GXP.md) · Designated intended use, deployment and independent quality role.

**Output** Connect intake, reviewed plan, isolated implementation, independent tests, review, candidate, human release decision and recovery record. Record the boundary, changes, explicit exclusions and case IDs in `spec/enterprise/delivery.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-146-P · Replay a synthetic request through the lifecycle and reproduce the accepted change from a clean workspace.
- [ ] BR-146-N · Stop self-approval, changed provenance, stale verification and an unconfirmed destination.
- [ ] BR-146-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-146/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Quality and governance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-147

**Validate audit, recovery and retention**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R5 · P1 · wave 23 · planned · enterprise/records

**Dependents** BR-148

**Write scope** `spec/enterprise/records.md`, `tests/acceptance/BR-147/`

**Exclusive group** scope/enterprise. No claim or execution authority is granted.

**Prerequisites** [BR-145](../../docs/backlog/r5-quality.md#br-145). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A30 Governance · [docs/GXP.md](../../docs/GXP.md) · Designated intended use, deployment and independent quality role.

**Output** Specify time source, immutable history, legal hold, deletion rules, restore priorities and incident procedures. Record the boundary, changes, explicit exclusions and case IDs in `spec/enterprise/records.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-147-P · Restore a synthetic record set and compare ordering, completeness, controls and restoration time against approved objectives.
- [ ] BR-147-N · Detect missing audit segments and prevent deletion under a valid hold.
- [ ] BR-147-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-147/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Quality and governance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-148

**Determine intended use and GxP scope**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R5 · P0 · wave 24 · planned · quality/intended-use

**Dependents** BR-149

**Write scope** `spec/quality/intended-use.md`, `tests/acceptance/BR-148/`

**Exclusive group** scope/quality. No claim or execution authority is granted.

**Prerequisites** [BR-147](../../docs/backlog/r5-quality.md#br-147), [BR-146](../../docs/backlog/r5-quality.md#br-146). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A30 Governance · [docs/GXP.md](../../docs/GXP.md) · Designated intended use, deployment and independent quality role.

**Output** Produce a system boundary, applicable rules, risk assessment, supplier assessment, record classes and accountable quality roles. Record the boundary, changes, explicit exclusions and case IDs in `spec/quality/intended-use.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-148-P · Independent quality review traces representative intended uses to risks and approved controls.
- [ ] BR-148-N · Do not apply a regulated claim to unspecified deployments or overrule an unresolved classification.
- [ ] BR-148-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-148/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Quality and governance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-149

**Design deployment-specific qualification**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R5 · P1 · wave 25 · planned · quality/qualification

**Dependents** BR-150

**Write scope** `spec/quality/qualification.md`, `tests/acceptance/BR-149/`

**Exclusive group** scope/quality. No claim or execution authority is granted.

**Prerequisites** [BR-148](../../docs/backlog/r5-quality.md#br-148). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A30 Governance · [docs/GXP.md](../../docs/GXP.md) · Designated intended use, deployment and independent quality role.

**Output** Map requirements, risks and configuration to approved installation, operational and performance evidence, deviations and training. Record the boundary, changes, explicit exclusions and case IDs in `spec/quality/qualification.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-149-P · Dry-run positive and negative cases with synthetic records, including approval identity and linked record version.
- [ ] BR-149-N · Hold unmet critical requirements, open deviations or invalid electronic signature evidence.
- [ ] BR-149-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-149/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Quality and governance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-150

**Control validated change and periodic review**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R5 · P1 · wave 26 · planned · quality/change

**Dependents** None in this snapshot

**Write scope** `spec/quality/change.md`, `tests/acceptance/BR-150/`

**Exclusive group** scope/quality. No claim or execution authority is granted.

**Prerequisites** [BR-149](../../docs/backlog/r5-quality.md#br-149). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A30 Governance · [docs/GXP.md](../../docs/GXP.md) · Designated intended use, deployment and independent quality role.

**Output** Define change impact, requalification triggers, periodic access review, incident handling, retirement and verified archive. Record the boundary, changes, explicit exclusions and case IDs in `spec/quality/change.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-150-P · Rehearse an upgrade, rollback and restored evidence review under independent quality oversight.
- [ ] BR-150-N · An unsupported environment change invalidates the prior decision. No blanket certification.
- [ ] BR-150-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-150/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Quality and governance owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

