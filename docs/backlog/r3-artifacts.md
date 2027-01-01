# R3 · Editable sourced artifacts

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-127

**Define editable artifact graph and renderer contract**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R3 · P0 · wave 19 · planned · artifacts/graph

**Dependents** BR-128, BR-129, BR-130, BR-131, BR-133

**Write scope** `spec/artifacts/graph.md`, `tests/acceptance/BR-127/`, `crates/bridge-artifacts/src/graph.rs`

**Exclusive group** scope/artifacts. No claim or execution authority is granted.

**Prerequisites** [BR-107](../../docs/backlog/r1-release.md#br-107). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A28 Artifacts · [docs/ARTIFACTS.md](../../docs/ARTIFACTS.md) · Licensed sources, isolated test editors and human review.

**Output** Persist typed elements, stable IDs, citations, rights, revisions, render options and separate export receipts. Record the boundary, changes, explicit exclusions and case IDs in `spec/artifacts/graph.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-127-P · Round-trip a small source graph with one changed fact and confirm affected descendants only.
- [ ] BR-127-N · Block unattributed facts, unsupported rights and a render that loses editability.
- [ ] BR-127-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-127/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Authoring owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-128

**Create sourced presentation packages**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R3 · P2 · wave 20 · planned · artifacts/slides

**Dependents** BR-134

**Write scope** `spec/artifacts/slides.md`, `tests/acceptance/BR-128/`, `crates/bridge-artifacts/src/slides.rs`

**Exclusive group** scope/artifacts. No claim or execution authority is granted.

**Prerequisites** [BR-127](../../docs/backlog/r3-artifacts.md#br-127). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A28 Artifacts · [docs/ARTIFACTS.md](../../docs/ARTIFACTS.md) · Licensed sources, isolated test editors and human review.

**Output** Export editable PPTX slides with narrative outline, layouts, native charts, source notes, speaker notes and accessible reading order. Record the boundary, changes, explicit exclusions and case IDs in `spec/artifacts/slides.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-128-P · Open in two approved editors. Change one series, inspect linked citations and render every slide.
- [ ] BR-128-N · Hold clipped text, rasterized editable charts, missing citations or inaccessible order.
- [ ] BR-128-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-128/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Authoring owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-129

**Create structured documents**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R3 · P2 · wave 20 · planned · artifacts/documents

**Dependents** BR-134

**Write scope** `spec/artifacts/documents.md`, `tests/acceptance/BR-129/`, `crates/bridge-artifacts/src/documents.rs`

**Exclusive group** scope/artifacts. No claim or execution authority is granted.

**Prerequisites** [BR-127](../../docs/backlog/r3-artifacts.md#br-127). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A28 Artifacts · [docs/ARTIFACTS.md](../../docs/ARTIFACTS.md) · Licensed sources, isolated test editors and human review.

**Output** Deliver DOCX with styles, headings, tables, cross-references, footnotes, change history and accessible PDF proof. Record the boundary, changes, explicit exclusions and case IDs in `spec/artifacts/documents.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-129-P · Edit a heading and footnote in a second editor and compare pagination, links and semantic hierarchy.
- [ ] BR-129-N · Detect stale references, font substitution overflow and unsupported embedded data.
- [ ] BR-129-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-129/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Authoring owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-130

**Create auditable workbooks**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R3 · P2 · wave 20 · planned · artifacts/sheets

**Dependents** BR-134

**Write scope** `spec/artifacts/sheets.md`, `tests/acceptance/BR-130/`, `crates/bridge-artifacts/src/sheets.rs`

**Exclusive group** scope/artifacts. No claim or execution authority is granted.

**Prerequisites** [BR-127](../../docs/backlog/r3-artifacts.md#br-127). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A28 Artifacts · [docs/ARTIFACTS.md](../../docs/ARTIFACTS.md) · Licensed sources, isolated test editors and human review.

**Output** Deliver XLSX with typed cells, validated ranges, formula lineage, source timestamps and native charts. Record the boundary, changes, explicit exclusions and case IDs in `spec/artifacts/sheets.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-130-P · Recalculate in independent engines and compare key totals with hand-computed fixtures.
- [ ] BR-130-N · Flag circular references, unintended external links, stale caches and locale drift.
- [ ] BR-130-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-130/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Authoring owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-131

**Preserve image sources and alternatives**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R3 · P2 · wave 20 · planned · artifacts/images

**Dependents** BR-132

**Write scope** `spec/artifacts/images.md`, `tests/acceptance/BR-131/`, `crates/bridge-artifacts/src/images.rs`

**Exclusive group** scope/artifacts. No claim or execution authority is granted.

**Prerequisites** [BR-127](../../docs/backlog/r3-artifacts.md#br-127). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A28 Artifacts · [docs/ARTIFACTS.md](../../docs/ARTIFACTS.md) · Licensed sources, isolated test editors and human review.

**Output** Store source layers, approved assets, crop history, accessible descriptions, rights and export renditions. Record the boundary, changes, explicit exclusions and case IDs in `spec/artifacts/images.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-131-P · Change one layer and compare responsive previews and nested references.
- [ ] BR-131-N · Hold missing rights, unintended metadata and a destructive overwrite.
- [ ] BR-131-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-131/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Authoring owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-132

**Render original motion and video**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R3 · P2 · wave 21 · planned · artifacts/motion

**Dependents** BR-134

**Write scope** `spec/artifacts/motion.md`, `tests/acceptance/BR-132/`, `crates/bridge-artifacts/src/motion.rs`

**Exclusive group** scope/artifacts. No claim or execution authority is granted.

**Prerequisites** [BR-131](../../docs/backlog/r3-artifacts.md#br-131). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A28 Artifacts · [docs/ARTIFACTS.md](../../docs/ARTIFACTS.md) · Licensed sources, isolated test editors and human review.

**Output** Keep editable scene graph, camera, timing, transitions, captions, poster frame and reduced-motion alternative. Record the boundary, changes, explicit exclusions and case IDs in `spec/artifacts/motion.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-132-P · Render deterministic keyframes and compare duration, safe areas, synchronization and caption coverage.
- [ ] BR-132-N · Reject missing asset lineage, inaccessible motion and frame gaps.
- [ ] BR-132-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-132/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Authoring owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-133

**Prepare consented speech and narration**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R3 · P2 · wave 20 · planned · artifacts/voice

**Dependents** BR-134

**Write scope** `spec/artifacts/voice.md`, `tests/acceptance/BR-133/`, `crates/bridge-artifacts/src/voice.rs`

**Exclusive group** scope/artifacts. No claim or execution authority is granted.

**Prerequisites** [BR-127](../../docs/backlog/r3-artifacts.md#br-127). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A28 Artifacts · [docs/ARTIFACTS.md](../../docs/ARTIFACTS.md) · Licensed sources, isolated test editors and human review.

**Output** Keep transcript, pronunciation overrides, consent scope, retakes, captions and export metadata. Record the boundary, changes, explicit exclusions and case IDs in `spec/artifacts/voice.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-133-P · Rebuild one segment with a synthetic voice and compare alignment, intelligibility and duration.
- [ ] BR-133-N · Stop on revoked consent, speaker mismatch or unlicensed input.
- [ ] BR-133-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-133/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Authoring owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-134

**Verify multi-format review and publishing**

PLANNED_HOLD · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R3 · P1 · wave 22 · planned · artifacts/publication

**Dependents** None in this snapshot

**Write scope** `spec/artifacts/publication.md`, `tests/acceptance/BR-134/`, `crates/bridge-artifacts/src/publication.rs`

**Exclusive group** scope/artifacts. No claim or execution authority is granted.

**Prerequisites** [BR-128](../../docs/backlog/r3-artifacts.md#br-128), [BR-129](../../docs/backlog/r3-artifacts.md#br-129), [BR-130](../../docs/backlog/r3-artifacts.md#br-130), [BR-132](../../docs/backlog/r3-artifacts.md#br-132), [BR-133](../../docs/backlog/r3-artifacts.md#br-133), [BR-113](../../docs/backlog/r2-connectors.md#br-113). Use each accepted output at its reviewed revision.

**Inputs** Bridge design requirement · A28 Artifacts · [docs/ARTIFACTS.md](../../docs/ARTIFACTS.md) · Licensed sources, isolated test editors and human review.

**Output** Link one source revision to a pack of slides, document, workbook and media with preview, approval and channel receipts. Record the boundary, changes, explicit exclusions and case IDs in `spec/artifacts/publication.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-134-P · Change a source quantity and compare all affected exports and downstream acknowledgments.
- [ ] BR-134-N · Hold contradictory totals and stale approvals. Local export alone never marks publication.
- [ ] BR-134-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-134/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Authoring owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No expansion of R1, live tenant data, service activation, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

