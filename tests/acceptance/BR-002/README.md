# BR-002 · Verification history

[Rights ledger and replay](../../../spec/baseline/rights.md) · [Case records](receipt.json) · [Review rules](../../../docs/QA.md)

These are offline technical observations. No application package was available. No live recipient, signing or publication test ran. A source match and the synthetic packet cases cannot approve distribution. The protected work index and independent owner decision govern readiness.

## Attempts

1. The first local packet suite used one filename for two different notices. It correctly returned a conflict before reaching the intended reference check. Giving each notice its own name exercised that refusal separately.
2. On candidate `09e01093736fdb136515b0198c6d511e809a83d3`, the initial 24 packet and six full-input tests passed. Independent verification found unexpected matches for `MIT AND UNKNOWN`, `MIT OR NOASSERTION` and a case variant of the reserved origin. **BR-002-N failed on that candidate.** The expanded regression suite reproduced nine failing subcases there. Distribution stayed disabled in every result.
3. Candidate `8f9c9869f91790276dace8ba601c7ef87de9cf8d` binds tree `c58990dc488fc96f1cf71e080aabd3dab828c58f`. It checks each expression term, the reserved origin without case sensitivity and the pinned revision independently of the component kind. It adds an accepted expression control. The full local run passed 30 planning checks, 27 packet tests and six baseline tests with no skips.

## Receipt binding

For each group, hash each file's exact bytes with SHA-256. Sort the following basenames in ascending order and concatenate a UTF-8 line of basename, tab, lowercase file hash and LF per file. The SHA-256 of those lines is the group digest.

- Artifact — `bundle.py`, `common.py`, `reference.py`, `verify.py`.
- Fixtures and assertions — `oracle.json`, `test_baseline.py`, `test_packet.py`. The oracle binds the exact external inputs. Reconstruct the base separately from the reviewed revision in the ledger.

Only the technical candidate precedes this evidence-only change. Local file comparisons observe durable input state. They do not prove the absence of transient system calls. The baseline report is deterministic and keeps the product release on hold.

At 2027-01-02 12:47:21 UTC a separate quality verifier reran the corrected candidate on clean exports, with Linux x86-64 and Python 3.12.16. All six full-input and 27 packet tests passed. The three earlier false matches returned HOLD. Interruption, notice change, missing assets, version drift, truncated bill of materials and stale offer were independently checked. Recovery and rollback reproduced identical output. No durable input changes were observed.

The baseline report SHA-256 including the final LF was `60c6d0c244bb80be6c14e370e7824b62c1fc5b6145cee43060ba97ab24a64cb9`. The canonical ledger SHA-256 was `7dbd782f22d41293a486481120126ae54db4539ceb44ca77064f14c77793b51f`. The earlier failures stay in this history. Affected cases must be repeated for any new candidate.
