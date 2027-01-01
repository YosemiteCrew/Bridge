# Release decision

**Current decision — HOLD.** No product checks have run. Track visibility separately under [public readiness](PUBLIC-READINESS.md).

| Gate | Evidence that closes it | Hold conditions |
| --- | --- | --- |
| Reference | BR-001–008 pin, rights, source inventory, tests and independent oracles | Unclassified entry, stale source or unsafe fixture |
| Native core | BR-009–050 and guest independence evidence | JS-owned control, undocumented effects or broken offline recovery |
| Behavior | BR-051–090 plus all earlier families | Missing registration, consumer, entitlement decision, target, regression case or behavioral result |
| Build assurance | BR-091–097, reviewed tools, CI evidence, Sonar decision, SBOM and provenance | Skipped required job, false green, drift, unverifiable input or missing approval |
| Distribution | BR-098–105, actual package by target and channel | Emulation-only proof, missing signatures or failed install and rollback |
| Closure | BR-106 complete join and BR-107 independent decision | Any required non-pass, unapproved exception or changed candidate |

Compute the exact set of required IDs minus independently accepted passes for this revision, plus unknown, duplicate, invalid, expired and stale records. Require an empty result and a nonempty frozen scope. A percentage cannot authorize release. A documented exception cannot turn a failed required test into a pass. A narrower preview requires an explicit decision, visible exclusions and separate naming.

- [ ] Confirm exact source, notices, dependency lock, supported hosts and approved scope.
- [ ] Reproduce keyboard, offline, guest, integration and migration journeys under declared prerequisites.
- [ ] Verify provider posture, denial paths, recovery and high-impact human decisions.
- [ ] Confirm signed payloads, digest manifest, provenance, independent install and rollback on every required cell.
- [ ] Review performance, accessibility, regressions, open incidents, support readiness and rollback owner.
- [ ] Record reviewer, scope, UTC decision, immutable evidence and residual risk. Release operations require separate authority.

The synthetic multi-worker reconnect drill and expanded companions belong after R1. No post-R1 requirement can silently move the R1 target.

## License acceptance for exact releases

Apply the [source delivery rules](LICENSING.md) to the exact package or running build. Inspect the channel's distribution terms and verify the approved source bundle, notices and applicable build and installation material by digest. A stale source link must block promotion even if the server responds successfully. During rollback restore and verify the prior source offer with the prior executable. Channel-specific reviews are release requirements for future artifacts.
