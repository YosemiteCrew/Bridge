# BR-003 · Static entry points and registration conditions

[Issue 4](https://github.com/YosemiteCrew/Bridge/issues/4) · [Source and comparison boundary](pin.md) · [Family register](../../docs/PARITY.md#family-register) · [QA](../../docs/QA.md)

This evidence enumerates the pinned source at `a1f4b2567db4f911da9f62486a7c2030d35055d2`. It observes 27,343 declarations, registration witnesses and expansion candidates across 169 source paths. A public command can contribute several observations. The total is neither a feature count nor an executed-test count. Runtime discovery, client compatibility, distribution and reuse approval remain open.

## Reproduce the inventory

Use Python 3.11 or newer and the exact source archive from [BR-001](pin.md). Keep the detailed capture outside the repository. Run from a clean checkout with `ARCHIVE` pointing to the original archive and `CAPTURE` to a new local file in an isolated directory.

```sh
python3 -I -B tests/acceptance/BR-003/verify.py --archive "$ARCHIVE"
python3 -I -B tests/acceptance/BR-003/verify.py --archive "$ARCHIVE" --rows > "$CAPTURE"
python3 -I -B tests/acceptance/BR-003/verify.py --archive "$ARCHIVE" --compare "$CAPTURE"
python3 -I -B tests/acceptance/BR-003/test_inventory.py --archive "$ARCHIVE"
python3 -I -B ci/check_planning.py
```

The command reads selected text and structured declarations from the digest-checked tarball without extracting, importing or running the reference. It never contacts a provider or starts a worker. The planning workflow does not invoke the supplemental archive checks.

Each observation carries a family, literal key, relative source path, line number or JSON pointer, activation context and applicable target or condition fields. Its ID is the SHA-256 of the compact UTF-8 JSON array of family, path, locator, key and activation, in that order. Interpret IDs with the source commit. A source update requires explicit reconciliation. Hashes identify records, with no authority to execute or approve them.

The observations are sorted by ID. Their canonical digest is `599b38e2d6f20a0eed4963932056ff606b90999ca8ce6afe17b07c8fe640ace7`, using compact JSON with sorted object keys and UTF-8 strings. This is a secondary regression check. The separate [set oracle](../../tests/acceptance/BR-003/oracle.json) holds counts, known differences and independently measured identifier digests. Each set digest uses sorted distinct identifiers, each followed by LF. Command-local keys and export keys include the full source path and a tab before the key.

## Coverage and differences

| Surface | Reconciliation and remaining work |
| --- | --- |
| Dispatch | 63 commands, seven aliases and nine reserved tokens. The guide's first column covers 52 names and six aliases. Its omissions are `__complete`, `anonymize`, `auth`, `bash`, `mv`, `render-system`, `secrets`, `session`, `sh`, `spot`, `zsh` and the alias `spotlight`. Keep hidden routes distinct from documented routes. |
| Entry | Three raw shells use a shared variadic argument before the framework. Launch messages have their own positional. Direct entry includes help, version, license and smoke-test paths. An additional pre-bootstrap process selector is traced to its separate definition. Twenty internal worker selector checks refer to 19 distinct constants. None was invoked. |
| Options | 81 table longs and two bootstrap longs. Launch help covers 79. The four differences are `--help`, `--resume-prefix`, `--version` and `--yolo`. The six short options include two handled at entry. Eight one-shot declarations repeat existing names. Preserve 280 local flag declarations in 51 files and 72 positionals in 48 files, even where spellings overlap. |
| Tool routing | Compare 30 public and four hidden keys with their factories. Hidden mounts depend on external thinking, yield inclusion, active goal mode or video support. Identify 29 named gate clauses separately from default behavior. Twelve additional phase records bind request expansion, task depth, model and backend eligibility, paired selections and command versus top-level presentation. Clause hashes allow source review of the complete predicates. Preserve four special tools, five additional session tools, four experiment tools, 21 schemes including the fallback, five embedded agent definitions and 16 model roles. |
| Interactive | Eight groups produce 95 literal names and two speed toggles. Keep 11 aliases including the trailing colon in `force:`. The dynamic experiment command and its two shortcuts require their extension. |
| Settings | Follow 44 imported domains including the explicitly placed domains. Combine 721 direct keys, five keyword expansions and five reset windows. The application and terminal maps contain 69 and 34 keys. Defaults, platform modifiers and precedence need behavioral tests. |
| Protocols | The same 79 RPC names occur in schema metadata, the discriminated union and the main dispatch switch. Keep 332 definitions, 36 agent events and 13 extension UI variants. For ACP compare 24 distinct methods and directions, 25 call sites and 11 update variants. Shared declarations cannot prove client interoperability. |
| Package consumers | Sixteen manifests, four binary keys, 228 qualified exports and 458 condition leaves. Of these, 111 export keys and 210 target leaves use patterns. A nonempty wildcard substitution may include a slash. Preserve all 16,061 matching condition/path pairs, covering 7,453 qualified public spellings and 3,885 files. In 4,251 package/spelling/condition groups multiple rules match. Resolve them with the actual loader, retaining rule order and specificity. The explicit `./wasm.wasm` target is absent from the archive. Keep that build gap visible. |
| Native and editor | Root declarations include 145 functions, 39 classes, 25 enums, 250 interfaces and one type. Track 55 language profiles with 14 operations including nine read-only declarations, plus 14 debug profiles and 28 operations. A declaration cannot substitute for its native host. |
| Catalog and conditional features | Preserve 17 registered APIs, 111 provider entries, 122 authentication records, 95 bundled provider slices and 6,841 model records. Keep the provider dimension for repeated model labels. Enumerate 24 search loaders, six grounded loaders, 75 site readers, 35 media methods and 99 utilities including seven process entries. Provider presence grants no entitlement. Build predicates and method availability need separate host and policy matrices. |

## Acceptance and recovery

- **BR-003-P** checks independent name sets, dispatch targets, aliases, raw argument metadata, bootstrap and command options, tool factory equality, conditional mounts, projections and protocol witnesses. The reader targets the frozen layouts. It is not a general TypeScript evaluator.
- **BR-003-N** removes mandatory rows, substitutes a condition at the same count, fabricates a header and duplicates an ID. A capture cannot approve itself by supplying a replacement digest. Compare the actual rows. A missing or altered family is identified using the expected record, without echoing unknown input values.
- **BR-003-R** truncates a capture, checks refusal, restores it and compares the repeated output bytes. The capture may reorder rows. Its header, identity, context, payload and membership must stay intact.

Exit 0 means the static comparison matched the frozen scope, including its recorded differences. Exit 1 indicates a gap. Exit 2 indicates invalid arguments. Preserve failed attempts and return to the exact reviewed inputs. Any new source, changed expectation or unsupported registration layout needs independent review. No percentage of matched rows closes a required runtime gap.

BR-007 must link these observations to requirements, candidate behavior, dynamic contexts and independent evidence. Remaining cases include actual command help, plugin discovery, guest registrations, schema negotiation, conditional import resolution, native availability and the unavailable generated file. Keep held and untested rows visible until the corresponding release gates are satisfied.
