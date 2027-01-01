# BR-001 · Reproduction record

[Comparison rules](../../../spec/baseline/pin.md) · [Case receipts](receipt.json) · [Evidence policy](../../../docs/QA.md)

The receipts bind the candidate `ad936477eba2c63b16a37f60eceb84db94dc85ce` before the evidence-only commit. The subsequent CI guard checks that candidate’s files and receipt without changing the verifier or either measured suite. The artifact digest covers `verify.py`. The fixture digest covers `reference.lock.json`. The timestamp records assembly of the local observations in UTC. Each case remains **BLOCKED** for independent reproduction and acceptance. A green hosted job does not sign the receipt.

| Observation | Scope and result |
| --- | --- |
| Reference identity | Independent read-only inspections resolved the same tag, commit, tree, release, twelve uploaded asset tuples, eight target IDs and build and smoke mapping. Both attempts remain visible. |
| Independent byte comparisons | Computed the SHA-256 of the public commit archive, verified its revision and counted 13,061 regular files without extraction. All twelve release file sizes and digests matched. Eight disposable standalone files passed the CLI with their corresponding targets and revision. Compared the checksum list against the ten reconstructed entries. The three other auxiliary files were hashed separately in memory. |
| Rejections and recovery | The Linux x64 file failed under the musl target. Flipping one byte failed the digest check. A truncated job capture failed and restoring the complete input reproduced identical output. No reference program ran. |
| Hosted-test inventory | Eleven CLI test methods and five authorization test methods run via `python3 -I -B ci/check_planning.py`. The synthetic tests require no downloads. Real public input comparisons were performed separately. |
| Local coverage | Python 3.12.16 line events from a separate instrumented repeat of 65 verifier invocations reached 177 of 179 positive line numbers in the verifier's compiled code objects. The two remaining success lines record actual archive and binary matches. The separate uninstrumented byte checks exercised both. This measure excludes the authorization validator and describes neither branch nor product coverage. |

## Reviewer replay

1. Check the three receipt IDs and candidate tree. Compare the candidate and proposed tip to confirm that only evidence and its CI guard changed. Empty suites, missing records, unreviewed acceptance and changed digests must fail the complete CI entry point. Recompute both file digests and verify the source links and cutoff in the [reference freeze](../../../spec/baseline/pin.md).
2. Run the offline entry points from a clean checkout. Collect new independent metadata outside the repository and compare the public archive and checksum list. Recheck each target against its own file and the recorded commit. Never execute an input or reuse a cached addon. Keep capture files private.
3. Repeat the refusal and recovery cases from the comparison rules. Record all mismatches, unresolved provenance and effect counts. A missing host or changed source is a hold. Keep signature validation, runtime behavior, native host testing and licensing review separate.
4. Only an independent verifier can record accepted results. Leave issue and downstream acceptance unchanged until the evidence is reconciled and reviewed.
