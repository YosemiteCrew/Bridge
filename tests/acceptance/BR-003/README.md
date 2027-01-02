# BR-003 · Independent comparison

[Reproduction commands](../../../spec/baseline/surfaces.md) · [Technical observations](receipt.json) · [Evidence policy](../../../docs/QA.md)

The technical candidate is `1601b803b156b60e05843390a3342a21bc534540` with tree `b36b18f58b39f21d4e6b3ea68d3dd01991ad4e5b`. The separate evidence commit adds this explanation and the case receipt. There is no change to the protected queue or to authorization. The full inventory is reproducible from the pinned source. It is kept outside the repository.

For each group, sort the basenames, hash each file's bytes with SHA-256 and concatenate UTF-8 lines of basename, tab, lowercase SHA-256 and LF. Hash those lines with SHA-256.

- Artifact — `contracts.py`, `inventory.py`, `registrations.py`, `verify.py`.
- Fixtures — `oracle.json`, `test_inventory.py`. The oracle binds the archive and independently collected sets.

## Results and limitations

The initial development scan recognized 92 of the 99 build-gated utilities. It omitted the seven process declarations. The final reader covers all three declaration forms and preserves the build predicates.

Independent review of the first candidate `ac3943d263d4f832605645aad0cbaa7f8935d083` found a separate pre-bootstrap selector and missing condition inputs even though the original 13 tests passed. A new regression reproduced the missing selector. This earlier inventory remains incomplete. The corrected candidate adds both selector observations, twelve additional phase witnesses and the reviewed condition fingerprints. The earlier checks remain in the 14-test suite.

The expected detailed output is 7,456,062 bytes with SHA-256 `19dff833525bdf9af9eb8653ccb219cdc116a1c5bef6e1717306f77bc707705f`, including the final LF. Only the static, source-bound cases are assessed. The comparison retains the missing generated export target, the guide differences and overlapping patterns. It makes no claim that a loader resolves the target, that an entitlement is present, or that a product behavior passed.

Independent verification on Linux x86-64 with Python 3.12.16 at 2027-01-02 13:08:25 UTC reproduced all 14 tests on clean inputs. The nine independent sets, 27,343 locators across 169 paths, both process observations, 12 policy spans and 29 clause digests matched. Separate checks removed ten rows and altered eleven activations. These, an ID replacement and a truncated capture all returned GAP. Recovery was byte-identical. File-state checks observed zero durable input changes. No upstream program ran.
