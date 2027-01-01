# Independent quality contract

Use the source anchors in [PARITY](PARITY.md). Store a versioned graph with one immutable requirement ID per declaration, behavior, context, OS, channel and entitlement combination. Each row carries source path and locator, activation rule, BR owner, fixture, expected outputs and effects, negative and recovery probes, candidate digest, observed outcome and verifier. Require a reason, reviewer and expiry for any exception. A required restriction remains visible and blocks unconditional parity.

## Test design

1. Inventory parsers, registrations and public exports independently of docs, schemas and help. Also enumerate suites directly from the source tree. Compare exact sets and explain the symmetric difference. Expand conditional surfaces with a reviewed context table.
2. Review fixture rights and safety. Use disposable profiles, deterministic clocks, local peers and invented content. Freeze expected output and allowed effects before the candidate is run. Remove only declared volatile fields. Keep original digests and ordering.
3. Match stdout, stderr, exit, events, migration, files, process cleanup and permitted side effects. Test positive, refusal, malformed input, cancel, interruption, restart, idempotent retry and unavailable dependencies. Prove the checker fails for an incorrect fixture.
4. Compare independent client behavior on native hosts. Count discovered, selected, executed, passed, failed, skipped, timed out, blocked and missing cases by ID. A retry never erases an earlier failure. Quarantine requires disposition.
5. A different reviewer reruns the exact candidate from a clean input. Reopen affected decisions when inputs, policy, target or observed state change. Keep raw evidence in a controlled store. Publish only reviewed synthetic summaries.

## Receipt format

Use one JSON record per case in the named receipt file, as an array for multiple cases. This example intentionally has no successful observation.

```json
{
  "schema": 1,
  "issue": "BR-050",
  "case": "BR-050-N",
  "requirement": "offline-edit-refused",
  "source": "a1f4b2567db4f911da9f62486a7c2030d35055d2",
  "candidate_sha": null,
  "artifact_digest": null,
  "fixture_digest": null,
  "environment": {"target":"fixture","channel":"offline","policy_revision":1},
  "expected": {"writes":0,"decision":"denied"},
  "observed": null,
  "outcome": "UNTESTED",
  "gaps": ["no candidate"],
  "verifier_role": null,
  "observed_at_utc": null
}
```

PASS requires immutable nonempty inputs, accepted expected and observed equality, permitted effect trace, timestamp, independent role and zero required gaps. Other dispositions are FAIL, BLOCKED, UNTESTED or justified NOT_APPLICABLE. No generated receipt is a signature.

## Measure speed without changing the work

Keep machine, runtime, fixture, task graph, workload, model replay, quotas, feature set and cache state matched. Randomize paired order. Warm up separately. Start with at least 30 paired observations per stratum and increase samples for unstable tails. Report raw durations, median, p95, paired uncertainty, timeout and failure rate, peak memory, CPU, bytes, energy when available and completed useful tasks per hour. Separate model/network latency from local runtime. Measure cold launch, first usable input, first verified change, search, edit, compaction, resume and cancellation. Report baseline time divided by candidate time only for equivalent verified outcomes. Do not claim a win if the interval spans equality or quality changes.

For CI include queue, startup, restore, compile, test, evidence and longest dependency path. Record time to first actionable failure and all required results. Compare warm and cold inventories per target. Review regressions against predeclared budgets. Do not remove checks to meet a speed goal.
