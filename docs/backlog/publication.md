# Publication · Independent visibility review

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-151

**Review the publication set before visibility changes**

BLOCKED_REMOTE_REVIEW · Complete the reviewed planning diff, remote readback and disclosure review.

**Queue** SETUP · P0 · wave 1 · blocked · publication/readiness

**Dependents** None in this snapshot

**Write scope** `spec/publication/readiness.md`

**Exclusive group** scope/publication. No claim or execution authority is granted.

**Prerequisites** No predecessor issue.

**Inputs** Bridge design requirement · A31 Publication · [docs/PUBLIC-READINESS.md](../../docs/PUBLIC-READINESS.md) · Exact target readback and independent review of all surfaces.

**Output** Inspect the exact repository and diff, refs, history, metadata, issue text, public links, Actions state, artifacts, licenses and ownership under PUBLIC-READINESS. Record the boundary, changes, explicit exclusions and case IDs in `spec/publication/readiness.md`. Keep restricted evidence outside the repository.

**Rights check** Check the published AGPL-3.0-only decision for original Bridge material and the separate upstream MIT attribution policy. No upstream implementation is included. Review future binary and store arrangements at their respective release gates. See [licensing](../../docs/LICENSING.md).

**Independent acceptance**

- [ ] BR-151-P · Two independent reviewers compare remote readback with the approved manifest and record the exact reviewed head and evidence timestamp.
- [ ] BR-151-N · Hold on any inaccessible surface or unexpected change. This review does not change visibility.
- [ ] BR-151-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-151/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Repository owner owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No setting changes or public release. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

