# BR-001 · Reference freeze

[Issue 2](https://github.com/YosemiteCrew/Bridge/issues/2) · [Pinned source and inventory](../../docs/PARITY.md) · [Quality contract](../../docs/QA.md) · [Machine-readable evidence](../../tests/acceptance/BR-001/reference.lock.json)

## Boundary

The review cutoff is **2027-01-01 21:16:29 UTC**. The lightweight tag `v19.9.1` resolved directly to commit `a1f4b2567db4f911da9f62486a7c2030d35055d2`, tree `fd64feb37a8e37542fac988b9c66a7dc87a11ca9`. Both tag lookup and commit-by-tag must agree. Later changes require a separate comparison, explicit scope decision, renewed evidence and independent review. Never advance the reference when installing or refreshing a cache.

The commit-specific tar.gz is 105,743,869 bytes with 13,061 regular files. Its embedded revision matched the tag. The observed SHA-256 is `90554e398f838b38483c021d39e110cf4a351b2c639cc194706874b3e4c50571`. A differently packaged archive stops this comparison even if its tree appears identical. Reconcile the bytes and tree separately before accepting another archive.

Release **504557449**, published 2026-12-30 21:49:17 UTC, is mutable. Its target field is `main`. Only the resolved commit and exact artifact tuple identify the reference. The release and asset-list endpoints agreed on twelve uploaded records totaling 3,033,845,985 bytes. Eight standalone artifacts total 3,033,466,656 bytes.

| Target | Asset ID | Required host distinction |
| --- | ---: | --- |
| linux-x64 | 974257107 | glibc x86-64 |
| linux-arm64 | 974257095 | glibc arm64 |
| linux-musl-x64 | 974257094 | musl x86-64 |
| linux-musl-arm64 | 974257110 | musl arm64 |
| darwin-x64 | 974257103 | Intel macOS |
| darwin-arm64 | 974257096 | Apple silicon |
| win32-x64 | 974257097 | Windows x86-64 |
| win32-arm64 | 974257093 | Windows arm64 |

The lock records exact filenames, byte counts, SHA-256 values and build and smoke job IDs. The release matrix in `.github/workflows/ci.yml` lines 968–979 and `BUILD.bazel` lines 16–25 agree. One target cannot stand in for another. GNU and musl addon basenames overlap on the same architecture. No independent cached addon is admitted by this freeze.

The source repository's run **52841237630** failed Windows addon signing on attempt 1. Attempt 2 recorded eight successful build and smoke pairs and publication job **163592903942**. The 844-byte checksum list matched ten ordered entries, including the license and browser extension. Its own digest and the detached signature digest are separately recorded. Successful job records do not establish trust in a downloaded signature, attestation or native addon.

## Offline entry points

Run from the repository root with Python 3.10 or newer. No packages, network, executable launch, credential, download, archive extraction or workspace writes are required by the verifier. The test runner invokes the verifier in disposable directories.

```sh
python3 -I -B tests/acceptance/BR-001/verify.py
python3 -I -B tests/acceptance/BR-001/test_reference.py
python3 -I -B ci/check_planning.py
```

The first command validates the frozen evidence internally. To compare fresh observations, pass `--capture DIR`, `--archive PATH`, `--checksums PATH` or a complete triple of `--target ID --binary PATH --build-commit SHA`. Combine options to require every supplied comparison to match. A supplied cached addon is always refused. Actual bytes are streamed without extraction or execution. Exit 0 means only that the listed comparisons match. Exit 1 means a mismatch or unavailable input. Exit 2 means invalid usage. Never infer omitted comparisons from success. Reports contain no input paths or raw field values.

## Independent capture

Use the repository linked in [PARITY](../../docs/PARITY.md) as the origin. For the observed archive use its public codeload tar.gz endpoint with the full commit as the ref. Outside the worktree, save public JSON responses for these paths under that repository's REST API root. Keep captures outside source control. Reconcile pagination before supplying a complete asset list and job list. Treat new, missing or repeated assets, a moved tag or a changed run as drift. The verifier reads the expected public fields only. Direct API records can contain personal data. Do not attach them to reviews.

| Local name | API path |
| --- | --- |
| tag.json | `git/ref/tags/v19.9.1` |
| tagged.json | `commits/v19.9.1` |
| commit.json | `git/commits/a1f4b2567db4f911da9f62486a7c2030d35055d2` |
| release.json | `releases/tags/v19.9.1` with embedded assets |
| assets.json | `releases/504557449/assets?per_page=100` |
| first.json | `actions/runs/52841237630/attempts/1` |
| run.json | `actions/runs/52841237630/attempts/2` |
| jobs.json | `actions/runs/52841237630/attempts/2/jobs?per_page=100` |

## Frozen acceptance decisions

- **BR-001-P** · Two independent inspections must agree on the tag, tree, release, asset tuples, build mapping and cutoff. Replay a complete capture and compare the public archive and checksum bytes. A lock-only match is insufficient.
- **BR-001-N** · Refuse a same-version artifact with the wrong build revision, an unproven cached addon, target swaps, altered digests, incomplete captures and changed prerequisites. Emit no success after any failed comparison.
- **BR-001-R** · Interrupt by truncating a capture. Require refusal, restore a clean copy, then require a byte-identical verdict with no new state or effects. A failed attempt remains visible.

Binary acquisition, trustworthy build-origin and signature validation, redistribution rights, platform execution, runtime parity and performance are outside this static gate. The build revision argument is a comparison input, never proof of provenance. Recheck rights and isolated host prerequisites before running any release artifact. Keep all downstream work fenced until independent acceptance.
