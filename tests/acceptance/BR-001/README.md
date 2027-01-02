# BR-001 · Reproduction record

[Comparison rules](../../../spec/baseline/pin.md) · [Case receipts](receipt.json) · [Evidence policy](../../../docs/QA.md)

The receipts bind the candidate `ad936477eba2c63b16a37f60eceb84db94dc85ce` before the evidence-only commit. The subsequent CI guard checks that candidate’s files and receipt without changing the verifier or either measured suite. The artifact digest covers `verify.py`. The fixture digest covers `reference.lock.json`. The timestamp records assembly of the local observations in UTC. Each initial receipt recorded **BLOCKED** pending independent reproduction and acceptance. A green hosted job does not sign the receipt.

| Observation | Scope and result |
| --- | --- |
| Reference identity | Independent read-only inspections resolved the same tag, commit, tree, release, twelve uploaded asset tuples, eight target IDs and build and smoke mapping. Both attempts remain visible. |
| Independent byte comparisons | Computed the SHA-256 of the public commit archive, verified its revision and counted 13,061 regular files without extraction. All twelve release file sizes and digests matched. Eight disposable standalone files passed the CLI with their corresponding targets and revision. Compared the checksum list against the ten reconstructed entries. The three other auxiliary files were hashed separately in memory. |
| Rejections and recovery | The Linux x64 file failed under the musl target. Flipping one byte failed the digest check. A truncated job capture failed and restoring the complete input reproduced identical output. No reference program ran. |
| Hosted-test inventory | Eleven CLI test methods and five authorization test methods run via `python3 -I -B ci/check_planning.py`. The synthetic tests require no downloads. Real public input comparisons were performed separately. |
| Local coverage | Python 3.12.16 line events from a separate instrumented repeat of 65 verifier invocations reached 177 of 179 positive line numbers in the verifier's compiled code objects. The two remaining success lines record actual archive and binary matches. The separate uninstrumented byte checks exercised both. This measure excludes the authorization validator and describes neither branch nor product coverage. |

## Separate reproduction

The [approval on PR 154](https://github.com/YosemiteCrew/Bridge/pull/154#pullrequestreview-6586272429) covered `c94a411be7fbdd741c964a3ecf820f5a39442f34`. Its [merge](https://github.com/YosemiteCrew/Bridge/commit/ebefb29702ccd977c2f67ee377485ec572ae2e53) retained Git tree `69594ca6d84c55645551de5e664a137d0a854736`. The [original candidate](https://github.com/YosemiteCrew/Bridge/commit/ad936477eba2c63b16a37f60eceb84db94dc85ce) and that merge had identical verifier, reference lock and test bytes. The approval contained no account of independent testing.

On 2027-01-01 at 21:59:12 UTC, a separate automated verifier reproduced all three cases from clean inputs on Linux x86-64 with Python 3.12.16. The [independent receipts](independent.json) are bound to the original fixture and candidate. The original blocked observations remain byte-for-byte intact.

- All twelve uploaded files matched in size and SHA-256. The CLI checked eight native files, the archive, the ten-entry checksum list and two workflow attempts. No reference binary was run.
- Eight wrong revisions, a cached addon, an ABI swap, a single flipped bit, a changed lock and missing or altered failure evidence were refused. Six additional mutations were rejected by the merged CI guard.
- A truncated job capture failed. Clean restoration reproduced output SHA-256 `0220f8bf70a7b7e7abcf30216c714dfd65539e258247e8bb61a2dc59a153561d`. File-state checks and a Python audit replay observed no verifier writes. System-call tracing was unavailable.

This is a static technical result. The acceptance change requires its own review before it can govern later work. It does not qualify platform behavior, signatures, legal rights or distribution. The planning checker rebuilds the prior reservation from the proposed transition and checks its complete canonical digest before rerunning the original graph and negative assertions.

## Reviewer replay

1. Check the three receipt IDs and candidate tree. Compare the candidate and proposed tip to confirm that only evidence and its CI guard changed. Empty suites, missing records, unreviewed acceptance and changed digests must fail the complete CI entry point. Recompute both file digests and verify the source links and cutoff in the [reference freeze](../../../spec/baseline/pin.md).
2. Run the offline entry points from a clean checkout. Collect new independent metadata outside the repository and compare the public archive and checksum list. Recheck each target against its own file and the recorded commit. Never execute an input or reuse a cached addon. Keep capture files private.
3. Repeat the refusal and recovery cases from the comparison rules. Record all mismatches, unresolved provenance and effect counts. A missing host or changed source is a hold. Keep signature validation, runtime behavior, native host testing and licensing review separate.
4. Only an independent verifier can record accepted results. Leave issue and downstream acceptance unchanged until the evidence is reconciled and reviewed.
