# BR-005 · Independent target replay

[Matrix and instructions](../../../spec/baseline/targets.md) · [Technical receipt](receipt.json) · [Release gates](../../../docs/RELEASE-GATES.md)

The technical candidate is `08c17b18f9fb73a02b337484d059130960c34033` with tree `b65cb159eb3e8b7fab14db8d5ac8485c35eea888`. This follow-up adds the technical receipt and explanation only. Protected acceptance remains pending.

For each group, sort the basenames and concatenate UTF-8 lines of basename, tab, lowercase file SHA-256 and LF. Use SHA-256 over the joined bytes.

- Artifact — `reference.py`, `verify.py`.
- Fixtures — `oracle.json`, `test_targets.py`.

The expected detailed matrix has 28,463 bytes with SHA-256 `c94647dbe1b4cd5d06cbc98880c61e7d740bc2c286fbd62285b103db13b00a7e` including the trailing LF. The compact sorted JSON without that LF has SHA-256 `23b88041f46ea7ad7a8323e75ab014aedd36d5d293d481da9426aeadc1ab2ab3`.

## Results and limitations

The first local run could not create temporary fixtures for three tests on read-only storage. A clean run with disposable writable fixtures passed all 11. The cases and assertions were unchanged.

The earlier candidate `28cd4d017b560aea1f446db85749353da6987445` matched all 27 source digests and the 70 target and channel rows. The initial specification described a runner label too broadly and linked to a future receipt. The latter triggered a broken-link planning failure on an intermediate tree. The corrected specification identifies the shared runner label and points to the existing replay directory. The planning check passed after the correction.

Independent replay finished on the corrected candidate at 2027-01-02 13:39:46 UTC on Linux x86-64 with Python 3.12.16. Only two specification lines had changed. All 11 tests passed. The verifier matched the 27 source digests, eight build and smoke IDs, six package leaves and 70 review cells. Eight false evidence claims and three damaged captures returned GAP. The valid synthetic exercise retained HOLD with zero runtime coverage. The restored matrix and comparison matched the originals byte for byte. All 87 input files and archive bytes remained unchanged.

No real artifact, host, signature, entitlement, installed wrapper, store or supported product minimum is established by this comparison. All 70 rows remain blocked. The host pair exercise uses invented inputs only. No upstream code ran.
