# Instructions for contributors and agents

This tree is a specification. A work item or CI template grants no authority to execute, contact services, publish, sign, modify settings or incur charges.

1. Locate the stable BR identifier in [ROADMAP](ROADMAP.md). Read its predecessor specifications, source anchors, negative cases and environment. If a predecessor is absent, stale or unresolved, record the blocker. Do not infer completion from a closed issue.
2. Confirm the approved scope, exact base revision, available capacity and decision owner. Claim only the selected slice under separate execution authorization. Isolate changes, retain unrelated work and stop on changed inputs.
3. Freeze independent expected results and a synthetic negative case before implementation. Record unknowns. Never run upstream installers, unreviewed scripts or live account tests as part of planning.
4. Keep scheduling, policy, session state, model routing and core effects in Rust. Guest libraries or interpreters receive only explicit capabilities. R1 follows the pinned behavior and named exceptions. Avoid unrelated expansion.
5. Follow [security and privacy](docs/SECURITY-PRIVACY.md). Keep credentials, real users, local paths, proprietary content and raw records out of source, logs and issues. Do not automate high-impact approvals.
6. Verify exact revisions under [QA](docs/QA.md). Submit the scoped diff, versions, case-level gaps, recovery plan and redacted receipt. Another reviewer owns the acceptance decision. An absent environment is blocked.
7. Leave workflow templates inactive. Never move files into active directories, enable jobs, change access, push, merge or release solely because a document describes those steps.

## How to select work

Read the [structured backlog](docs/BACKLOG.json) and [execution waves](docs/EXECUTION.md). Reconcile both with the live issue, evidence and claim records. Null issue URLs, unknown remote state, disabled execution or a missing active release mean stop. BR-000 tracks progress. BR-151 is an owner review. Neither is eligible for engineering selection.

1. Select only **ready** work in the active release at the approved revision. Verify every predecessor is done with independently accepted evidence. A closed issue or completed percentage cannot replace proof. Enforce earlier release gates. Planned, blocked, claimed and done entries are ineligible.
2. Check scope, authority, available host, eligible route and independent reviewer. Block a lane with unavailable resources and continue evaluating other independent eligible lanes. Do not bypass an earlier required gate.
3. Compare normalized repository paths and exclusive groups with every claim and worktree. Exact, ancestor, descendant, case-equivalent and aliased paths conflict. If resolution is uncertain, stop that scope. Expired and unknown claims stay fenced until a human reconciles ownership. Never automatically take over.
4. Sort eligible entries by priority P0 to P3, then lowest dependency wave, then lowest numeric BR ID. Select one. Waves show the earliest possible layer. Unrelated earlier work does not impose a barrier.
5. Atomically reserve the ID, owner role, epoch, expiry, base SHA, write scope and group through the approved coordination system. On contention refresh the snapshot. Re-read the claim, issue, worktree, exact base and prerequisite evidence before editing. Stop on any mismatch.
6. Limit edits to the reviewed scope. A missing shared file or manifest requires an approved scope revision and renewed claim. Stop and reconcile stale inputs. A separate reviewer checks evidence before done. Never self-approve. Reopening a predecessor invalidates dependent acceptance.

P0 covers critical safety, release gates and the first verified path. P1 covers other required release behavior. P2 covers planned expansion once its train opens. P3 covers later qualification and lower-urgency expansion. Priority never removes an obligation. The state progression is planned, blocked or ready after review, claimed by atomic reservation, then done after acceptance. Uncertainty returns a claim to blocked with a durable record. No item starts ready.
