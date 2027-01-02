# BR-002 · Component rights and source delivery

[Issue 3](https://github.com/YosemiteCrew/Bridge/issues/3) · [Reference freeze](pin.md) · [License rules](../../docs/LICENSING.md) · [Acceptance contract](../../docs/QA.md)

**Scope** covers the clean, source-only Bridge tree at `de85451bd585a0f42c4df83c0e88ed5bac895f7e` and its comparison inputs. **Distribution remains on hold.** This review grants no rights, imports no implementation or license text, approves no package and changes no queue state. Recheck the actual contents of any later build. A future lock entry, eligible license or successful test cannot substitute for the shipped bill of materials.

## File ledger

The [offline verifier](../../tests/acceptance/BR-002/verify.py) reconstructs the ledger on demand. `baseline --rows` returns the complete local inventory. Keep detailed rows with review evidence. The default JSON report contains counts, hold reasons and the SHA-256 of the canonical ledger. The [frozen oracle](../../tests/acceptance/BR-002/oracle.json) binds the reviewed inputs. The first source inventory has digest `d47f37f64ed0b6102b2f414b6637fe69314599bb66883cf75a72988867804ab9`, using sorted UTF-8 path, tab, lowercase SHA-256 and LF per file.

| Population | Evidence and handling |
| --- | --- |
| Bridge source | 56 files, 791,564 bytes in tree `988d79671ffb85662c18d220111d912302615e4c`. Original material is AGPL-3.0-only. Retain the unmodified license document. Each row has a path, revision, file digest, length, license scope, notice, change state and source location. |
| Comparison archive | All 13,061 regular files are excluded from import. Each row records the exact revision, path, bytes, digest, screening category and hold. No exact file digest occurs in both populations. This cannot detect partial reuse, historical lineage or derived works. Review provenance separately. |
| Notices | 42 named files, 23 distinct digests, 948,228 bytes. The root MIT notice and separately obtained release license match byte for byte. The named-file rule includes LICENSE variants, UNLICENSE, NOTICE, third-party notices and the separate data notices and terms. It cannot inventory embedded headers or prove completeness of obligations. |
| Native workspace | 19 manifest/lock matches. Twelve inherit 19.9.1 and MIT. Seven vendored manifests have their own versions and terms. The lock holds 19 local, 940 registry and 25 Git entries. Check actual features, target selection, build outputs and transitive rights before reuse. |
| Other workspaces | 16 package manifests match the text lock. Twelve use 19.9.1. Four use 0.1.0, 16.3.6 or 0.0.1. The 358 lock resolutions include workspace references. Two SDK manifests declare 0.1.0 and MIT. The site and its vendored UI manifests provide no license field. A missing field requires further review. |
| Reference release | Twelve original asset records, 3,033,845,985 bytes. The lock supplies asset IDs, sizes and digests. Only the standalone license bytes are rechecked here. [BR-001 evidence](../../tests/acceptance/BR-001/README.md) covers the earlier comparisons. No released reference asset is distributed here. |

The native vendor set includes candle-metal-kernels 0.9.2 (MIT OR Apache-2.0), grep-searcher 0.1.18 (Unlicense OR MIT), jaq-core 3.1.2, jaq-json 2.0.3, jaq-std 3.0.4, napi 3.16.3 and tree-sitter-go 0.25.0 (the latter five declare MIT). These are manifest declarations. Preserve the selected terms, applicable notice files, file headers, changes and patch provenance in a separately reviewed import. No choice between alternative licenses is made here.

### Exclusions and unresolved rights

- The accessibility dependency manifest and lock resolve 4.14.1. Its covered-source statement and URLs point to 4.13.0. See the pinned `packages/coding-agent/package.json` line 609, `bun.lock` lines 110 and 789 and the adjacent third-party notice lines 121 and 150–153. Require the actual version, corresponding source, license and notice contents to agree before inclusion.
- Account for 16 compressed token tables, the model-specific data terms, four font files including the compressed font, the vendor WebAssembly file and nine patches. Review all other data, training or model terms, grammar licenses, media, codecs and native libraries per file. Screening categories are hints. Every unreviewed reference file stays excluded regardless of category.
- A later import must retain the complete MIT copyright and permission notice where applicable, plus all other applicable terms and notices. The current import set is empty. Adding a matching root notice alone cannot clear a proposed import.
- No Bridge application artifact, native installer, approved binary channel or network service was supplied. This static check cannot establish legal compatibility, trust in a reviewer, availability of a source server, adequate Installation Information, runtime behavior or platform support.

## Replay from an isolated checkout

Use Python 3.11 or newer with its standard library. Set `BASE` to a separate clean export of the exact Bridge revision above. Set `ARCHIVE` and `NOTICE` to the independently obtained commit tarball and standalone release LICENSE from the [pinned public source](../../docs/PARITY.md#pinned-compatibility-inventory). Compare their digests to the oracle before use. Supply local files only. The verifier reads the tarball without extracting or executing it. The ordinary planning job does not download inputs or run these supplemental tests.

```sh
python3 -I -B tests/acceptance/BR-002/verify.py baseline --base "$BASE" --archive "$ARCHIVE" --notice "$NOTICE"
python3 -I -B tests/acceptance/BR-002/test_baseline.py --base "$BASE" --archive "$ARCHIVE" --notice "$NOTICE"
python3 -I -B tests/acceptance/BR-002/test_packet.py
python3 -I -B ci/check_planning.py
```

The expected baseline ledger SHA-256 is `7dbd782f22d41293a486481120126ae54db4539ceb44ca77064f14c77793b51f`. A missing input, changed digest, altered source boundary or unexpected version stops the comparison. Preserve the failed attempt. Restore the exact inputs in isolation and rerun. Escalate a genuine version change for renewed scope and independent review.

## Offline packet contract

Run `python3 -I -B tests/acceptance/BR-002/verify.py packet --input "$CAPTURE" --ledger-sha256 "$REVIEWED_DIGEST"`. Supply the expected digest from a separate reviewed record. A digest computed from the received ledger alone establishes no trust. The [synthetic packet builder](../../tests/acceptance/BR-002/test_packet.py) illustrates the layout. It grants no review or release approval.

- `ledger.json` holds schema 1, revision, channel, target, `artifact_sha256`, components and source arrangement. Each component records name, actual version, origin, revision, kind, license, changes, file and notice digest maps, decision and review digest. Use `unmodified` or the digest of the change record. Link original evidence privately. Use a stable ASCII origin slug. The reference origin is reserved regardless of case or component kind, as is the pinned revision. The comparator recognizes MIT, Apache-2.0, Unlicense and AGPL-3.0-only, including flat AND or OR expressions. Every term must be recognized. Other license expressions need a separate review before this format can compare them.
- `bom.json` holds the same identity and independently captured components without decisions or review digests. Generate it from clean build inputs and shipped content. Reconcile every path and version, including embedded or generated assets, before preparing the packet. Unpack nested containers separately. This comparator treats an opaque file as a single item.
- `offer.json` records the same identity and the recipient-observed source arrangement. Compare the exact source revision, HTTPS locator, source and notice inventory digests and reviewed build, installation and interface materials. This narrow format expects an immutable revision segment in the URL. It does not implement every arrangement authorized by the license.
- `files/`, `notices/` and `source/` contain the unpacked payload, accompanying notices and reviewed source capture. The packet artifact digest is the sorted payload inventory digest. Bind the actual archive and installed or running digest separately at release. Use a disposable, stable snapshot of ordinary files only. Bounds are 32 MiB per file and 128 MiB per tree for this offline format. An unsupported capture stays on hold.
- Keep personal data, credentials, environment dumps and customer material out of the source and evidence. The few excluded-name checks cannot replace a separate content and privacy review. Apply the [source delivery and channel requirements](../../docs/LICENSING.md#source-delivery-and-release-proof) to each actual artifact, including promotion and rollback. A new running revision requires matching source. Restoring an earlier revision must restore its exact source arrangement.

Exit 0 means the requested comparison matched. Exit 1 holds a mismatch or unavailable input. Exit 2 indicates invalid arguments. Every result keeps `distribution_allowed` false. The packet format checks consistency of captured proof. A platform decision still requires independent recipient testing and review of the exact delivery terms.

## Independent cases

| ID | Acceptance observation |
| --- | --- |
| BR-002-P | Compare both inventories, exact MIT bytes, 19 native and 16 package versions, four auxiliary manifests and the positive synthetic packet. Verify counts and digest sets independently. |
| BR-002-N | Refuse an unmatched font, tokenizer or codec, an altered or missing notice, mismatched version, unresolved ownership, wrong source revision or inconsistent bill of materials. |
| BR-002-R | Interrupt one capture, change a prerequisite and restore clean inputs. Compare the repeated JSON, observed file state and effect count. Switch a synthetic revision, reject the old source offer and replay the exact earlier revision. |

Independent technical reproduction and the owner's acceptance remain distinct. Reopen on any input or policy drift. Neither a successful local test nor a receipt grants authority to publish.
