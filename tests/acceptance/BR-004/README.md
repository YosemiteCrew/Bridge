# BR-004 · Independent replay

[Collection and commands](../../../spec/baseline/suites.md) · [Technical receipt](receipt.json) · [Quality rules](../../../docs/QA.md)

Candidate `c5450edf865236f1bca055c3d0595ba0f19cf9a4` has tree `7e2a21edc72861baf5514c0bd1bb724c56c5ee3e`. This evidence commit adds only the case receipt and this explanation. No acceptance or backlog change is included.

Use SHA-256 for each basename group. Sort basenames and join the UTF-8 lines of basename, tab, lowercase file SHA-256 and LF. Hash the joined bytes.

- Artifact — `routing.py`, `verify.py`.
- Fixtures — `oracle.json`, `test_suites.py`.

## Independent comparison

Compare the full paths locally. The 5,754-path union of the primary suites, fixtures and test directories has SHA-256 `7b0a7b93a7e422c176327fd6101c16ca24d9ad707433000ed946b1665a7bf821`. This union includes helper files that would be missed by counting named tests alone. Supplemental searches bring the review register to 5,860 paths. The complete canonical output including the trailing LF has 2,809,579 bytes and SHA-256 `e20f3700a987b94b1611faeb127d72d60ba8e9a900cf37c33d59389772197d07`.

Initial development hit a fixed-indentation assumption in workflow parsing and an overly broad assumption about Cargo auto-discovery. The candidate resolves both and checks integration discovery against the actual owning manifests.

Independent replay on Linux x86-64 with Python 3.12.16 finished at 2027-01-02 13:23:31 UTC. All 11 tests passed on a clean export. A second clean export matched 33 path sets, 5,860 source digests and 71,738 lexical locations. Removal of three outside-selector paths and a separate equal-size change to three dispositions and an alias locator both returned GAP. A half-written capture also returned GAP. Restoration reproduced both outputs byte for byte. All 80 exported files, the archive and CLI input remained unchanged.

Every runtime row remains open. No upstream program, service, hosted check or installer is exercised by these static tests. A selected path, lexical marker or proposed replacement provides no runtime pass, reuse permission or qualification evidence.
