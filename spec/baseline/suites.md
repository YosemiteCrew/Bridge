# BR-004 · Test discovery and independent replacements

[Evidence A24](../../docs/PARITY.md#family-register) · [Quality rules](../../docs/QA.md) · [Independent replay](../../tests/acceptance/BR-004/README.md)

## Reproduce the collection

Use Python 3.11 or newer and a reviewer-local, byte-identical archive of the [verification pin](../../docs/PARITY.md). Pass an existing regular file. Redirection below is optional and stays outside the checkout. Keep the detailed capture restricted. The verifier reads the pinned archive in memory and never extracts files, executes a reference command or contacts a service.

```sh
python3 -I -B tests/acceptance/BR-004/verify.py --archive "$ARCHIVE"
python3 -I -B tests/acceptance/BR-004/verify.py --archive "$ARCHIVE" --rows > "$CAPTURE"
python3 -I -B tests/acceptance/BR-004/verify.py --archive "$ARCHIVE" --compare "$CAPTURE"
python3 -I -B tests/acceptance/BR-004/test_suites.py --archive "$ARCHIVE"
```

The oracle binds the archive bytes and 33 overlapping path sets. Each set uses SHA-256 over sorted, unique, exact relative paths encoded as UTF-8 with a final LF per path. A row binds the archive revision, path, original file digest, group memberships, primary selector disposition, static reason and proposed replacement. Identify a lexical observation by the file binding, kind, one-based line and one-based byte column. The verifier orders rows by path and computes a second regression digest over compact UTF-8 JSON with sorted keys. Comparison ignores only top-level row order. A changed predicate, invented case, duplicate path, incorrect archive or new field fails closed. Exit codes are 0 for static agreement, 1 for a gap and 2 for an invalid invocation.

## Cross-check at the pin

| Independent discovery | Selection and remaining obligation |
| --- | --- |
| 3,734 JS and TS names | 3,628 TS, 105 TSX and one JS. 3,727 names are in a test or tests directory. Match the full path, including case. |
| 1,079 workspace and 111 integration candidates | Seven package directories, four native or integration directories and one explicitly named project test. The runner uses package working directories. Package scripts and root discovery may differ. |
| 2,355 recursive agent cases by filename | Require the test subtree and exact .test.ts suffix. Native markers win for 1,033 files, then UI 290, singleton 169 and runtime 524. The native fallback adds 339. The union with both preceding package lanes is 3,545. |
| 189 names outside those lanes | 72 TSX, one JS and one other TS file outside the agent collector. Also 55 in the evaluation package, 45 statistics cases, 11 relay cases and four scripts. Of the 55, both test configurations deliberately exclude 43 benchmark inputs. Keep all reasons visible. |
| 4,653 files under test or tests | The union of JS names, non-vendored Rust markers, integration tree, SDK names and fixtures contains 5,505 paths. The directory census adds 249, taking it to 5,754. Include the residual helpers and data even without a filename marker. |
| 925 Rust files with direct markers | 895 non-vendored crate files, 25 vendored and five SDK files, with 9,790 lexical attributes in total. A further 56 non-vendored files mention the test configuration without a direct attribute. |
| 64 crate integration files | 15 edit, 41 shell and one version-control immediate roots. The seven nested files need a module consumer. Only three shell roots have explicit graph sources. The other 54 stay open even though Cargo can discover them. |
| 16 SDK files | Eight Go, four Python and four Rust. The Go fake is a helper. Keep the additional inline Rust frame case, Unix gates, ignored smoke cases and opt-in dependencies distinct. One standalone Python script suite lies outside the SDK. |
| 853 fixture-directory files | 268 lie outside the test directories. Also classify 22 test-data paths, 34 corpus paths and 79 extra source files mentioning the test library. Preserve overlaps. The expanded register has **5,860 unique paths**, all open. |

## Selectors and conditions

Follow the root package commands to `scripts/ci-test-ts.ts` lines 87–204, 238–335 and 555–599. Compare the six CI modes in `.github/workflows/ci.yml` lines 618–707. The local TS selection and local combined command have different Rust obligations. Timing history changes chunk placement. Preserve one singleton process, the five-file UI ceiling and ten-file runtime and native ceilings as reference context. CI needs the matching native addon even for workspace jobs. Keep smoke and installer commands at lines 722 and 738 in the distribution lane. They do not count as named suite execution.

Reconcile Cargo members against `scripts/run-rs-task.ts` lines 27–86 and 120–145, `.config/nextest.toml` and the crate build rules. The local Rust wrapper can skip for a proven unaffected base. Unknown changes, explicit force or hosted Actions require the work. Check 19 workspace members, five exclusions, separate documentation tests and disabled auto-discovery on three manifests. Seven vendored marker files remain candidates. The CI Rust validation job at lines 266–305 runs the crate graph on non-PR events. Its 18 test rules include 14 crate rules, a relay and three integration roots. Crate-level inclusion alone proves no module reachability. Keep default features distinct from optional ones. The shell safepoint benchmark switch is unsuitable for test coverage.

Treat 302 JS files with condition hints, 19 Rust files with direct ignores across the archive, and 22 non-vendored Rust files with direct or conditional ignore hints as overlapping discovery sets. Preserve two skip aliases, four caching wrappers gated in a helper, two profiling wrappers and a type-only file. Inspect the local locator lists for platform, environment, feature, inline fixture and table-driven cases. A lexical hit can refer to a comment, string or ordinary method. A missing hit cannot clear a dynamic predicate. Propagate enclosing and imported conditions, enumerate parameter combinations and resolve generated cases in the separately reviewed execution graph.

## Replacement policy

Every original fixture stays on hold. A source digest identifies origin and cannot establish redistribution rights. Build new synthetic inputs with an independent oracle. Map each path and locator into reviewed behavior IDs before executing a replacement. Reconcile importer, generated instances, OS, permissions, feature flags and skip reasons. Reject unknown or skipped rows as parity proof.

| Replacement family | Independent proof to require |
| --- | --- |
| Terminal, fresh profile, state replay | Drive an isolated PTY or pipe with fixed time and inputs. Compare output, persisted state, cancellation cleanup and one restart. Detect order-dependent singleton leakage. |
| Local process, Rust units, integration | Observe status, files and process cleanup on matching native hosts. Include one malformed input, denied capability and retry. Compare Cargo discovery with explicit build targets and documentation tests. |
| SDK and synthetic peer | Use inert local frames and fake clocks with no credentials. Compare framing, unknown variants, cancellation and duplicate response handling. Unavailable dependencies stay blocked. |
| Type checks, benchmark data and helpers | Require a compile assertion, a fresh data fixture or an identified consumer respectively. Reject a type error, mutated fixture or missing consumer. Do not run benchmark task repositories as suite setup. |

## Independent acceptance boundary

- **BR-004-P** compares exact path sets, partitions and fingerprints across all four discovery axes.
- **BR-004-N** holds outside-selector JS, TSX and Rust rows open, including omitted roots and conditional aliases. A same-count substitution must change the decision.
- **BR-004-R** rejects truncated or incomplete records and reproduces the original bytes on restoration without changing inputs.

This is a static baseline. No reference tests ran. Runtime discovery, helper expansion, rights clearance, native host execution, downstream mapping and acceptance decisions remain separate gates. A changed source, selector, oracle, fixture or predecessor requires a new independent replay.
