# R1 · Native tools and first journey

[Delivery map](../../ROADMAP.md) · [Quality contract](../QA.md)

## BR-031

**Extract filesystem and scan libraries**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 9 · blocked · native/files

**Dependents** BR-032, BR-033, BR-034, BR-037, BR-045

**Write scope** `spec/native/files.md`, `tests/acceptance/BR-031/`, `crates/bridge-native/src/files.rs`

**Exclusive group** scope/native. No claim or execution authority is granted.

**Prerequisites** [BR-029](../../docs/backlog/r1-core.md#br-029), [BR-009](../../docs/backlog/r1-baseline.md#br-009). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/edit/src/lib.rs) · A07 Files · [docs/PARITY.md](../../docs/PARITY.md) · Synthetic trees, path and file semantics by OS.

**Output** Integrate the approved VFS and XFS libraries behind scoped paths, ignore handling and invalidation. Record the boundary, changes, explicit exclusions and case IDs in `spec/native/files.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-031-P · Match directory listings and cache refresh across Unicode and case-sensitive fixtures.
- [ ] BR-031-N · Reject a disallowed root and never return stale files after rename.
- [ ] BR-031-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-031/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Native tools owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-032

**Restore file read and write semantics**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 10 · blocked · tools/files

**Dependents** BR-035, BR-042, BR-060, BR-072

**Write scope** `spec/tools/files.md`, `tests/acceptance/BR-032/`, `crates/bridge-tools/src/files.rs`

**Exclusive group** scope/tools. No claim or execution authority is granted.

**Prerequisites** [BR-031](../../docs/backlog/r1-tools.md#br-031), [BR-017](../../docs/backlog/r1-core.md#br-017). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/edit/src/lib.rs) · A07 Files · [docs/PARITY.md](../../docs/PARITY.md) · Synthetic trees, path and file semantics by OS.

**Output** Cover selectors, ranges, grouped reads, metadata, writes, permission preservation and externalized output. Record the boundary, changes, explicit exclusions and case IDs in `spec/tools/files.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-032-P · Compare bytes and limits for empty, long, binary, mixed-newline and multibyte files.
- [ ] BR-032-N · A concurrent writer, denied target or short write cannot silently corrupt the original.
- [ ] BR-032-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-032/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Native tools owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-033

**Match lexical and semantic search**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · tools/search

**Dependents** BR-106

**Write scope** `spec/tools/search.md`, `tests/acceptance/BR-033/`, `crates/bridge-tools/src/search.rs`

**Exclusive group** scope/tools. No claim or execution authority is granted.

**Prerequisites** [BR-031](../../docs/backlog/r1-tools.md#br-031), [BR-012](../../docs/backlog/r1-baseline.md#br-012). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/edit/src/lib.rs) · A07 Files · [docs/PARITY.md](../../docs/PARITY.md) · Synthetic trees, path and file semantics by OS.

**Output** Cover grep, glob, semantic find, ignores, context ranges and optional judge capability detection. Record the boundary, changes, explicit exclusions and case IDs in `spec/tools/search.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-033-P · Compare ordered matches and precise locations to an independent small repository index.
- [ ] BR-033-N · Differentiate unreadable input, zero results and unavailable semantic ranking without fallback charges.
- [ ] BR-033-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-033/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Native tools owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-034

**Support syntax-aware matching and rewrite**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · native/syntax

**Dependents** BR-106

**Write scope** `spec/native/syntax.md`, `tests/acceptance/BR-034/`, `crates/bridge-native/src/syntax.rs`

**Exclusive group** scope/native. No claim or execution authority is granted.

**Prerequisites** [BR-031](../../docs/backlog/r1-tools.md#br-031), [BR-002](../../docs/backlog/r1-baseline.md#br-002). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/edit/src/lib.rs) · A07 Files · [docs/PARITY.md](../../docs/PARITY.md) · Synthetic trees, path and file semantics by OS.

**Output** Bind AST libraries, linked parsers, optional grammar assets and structured replacements. Record the boundary, changes, explicit exclusions and case IDs in `spec/native/syntax.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-034-P · Select and rewrite exactly one matching node per language fixture and preserve untouched bytes.
- [ ] BR-034-N · Unsupported grammar, bad asset digest or stale tree must not attempt a new download or edit.
- [ ] BR-034-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-034/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Native tools owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-035

**Port deterministic edit strategies**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 11 · blocked · native/edit

**Dependents** BR-036

**Write scope** `spec/native/edit.md`, `tests/acceptance/BR-035/`, `crates/bridge-native/src/edit.rs`

**Exclusive group** scope/native. No claim or execution authority is granted.

**Prerequisites** [BR-032](../../docs/backlog/r1-tools.md#br-032), [BR-029](../../docs/backlog/r1-core.md#br-029). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/edit/src/lib.rs) · A07 Files · [docs/PARITY.md](../../docs/PARITY.md) · Synthetic trees, path and file semantics by OS.

**Output** Support replace, patch, apply_patch, hashline and sloppy with notebook edits and accurate target metadata. Record the boundary, changes, explicit exclusions and case IDs in `spec/native/edit.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-035-P · Test each strategy using independently prepared expected files, including repeated nearly identical lines.
- [ ] BR-035-N · A stale hash or wrong-neighbor hunk must fail without changing unrelated content.
- [ ] BR-035-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-035/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Native tools owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-036

**Stage previews, conflicts and model-assisted edits**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 12 · blocked · tools/preview

**Dependents** BR-043, BR-046, BR-050

**Write scope** `spec/tools/preview.md`, `tests/acceptance/BR-036/`, `crates/bridge-tools/src/preview.rs`

**Exclusive group** scope/tools. No claim or execution authority is granted.

**Prerequisites** [BR-035](../../docs/backlog/r1-tools.md#br-035), [BR-030](../../docs/backlog/r1-core.md#br-030), [BR-012](../../docs/backlog/r1-baseline.md#br-012). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/edit/src/lib.rs) · A07 Files · [docs/PARITY.md](../../docs/PARITY.md) · Synthetic trees, path and file semantics by OS.

**Output** Port magic and disabled modes, streaming diff, conflict handling, approve, resolve, reject and rollback limits. Record the boundary, changes, explicit exclusions and case IDs in `spec/tools/preview.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-036-P · Compare preview and accepted bytes, including hooks, only after verifying the reviewed version.
- [ ] BR-036-N · A changed file, invalid model grant or rejected candidate causes no write.
- [ ] BR-036-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-036/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Native tools owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-037

**Integrate embedded shell and utility dispatch**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · native/shell

**Dependents** BR-038

**Write scope** `spec/native/shell.md`, `tests/acceptance/BR-037/`, `crates/bridge-native/src/shell.rs`

**Exclusive group** scope/native. No claim or execution authority is granted.

**Prerequisites** [BR-029](../../docs/backlog/r1-core.md#br-029), [BR-030](../../docs/backlog/r1-core.md#br-030), [BR-031](../../docs/backlog/r1-tools.md#br-031). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/shell/Cargo.toml) · A08 Execution · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Approved disposable runtime image and inert local programs.

**Output** Wrap the approved shell and built-in libraries, native aliases, process fallback and feature-gated extras. Record the boundary, changes, explicit exclusions and case IDs in `spec/native/shell.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-037-P · Compare stdin, pipeline output, cwd, environment and exit codes for each available utility class.
- [ ] BR-037-N · Unavailable utilities, denied commands and unapproved host fallback stop locally.
- [ ] BR-037-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-037/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Guest runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-038

**Supervise PTYs, jobs and subprocess cleanup**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 11 · blocked · runtime/jobs

**Dependents** BR-039, BR-040, BR-044, BR-061, BR-074, BR-084

**Write scope** `spec/runtime/jobs.md`, `tests/acceptance/BR-038/`, `crates/bridge-runtime/src/jobs.rs`

**Exclusive group** scope/runtime. No claim or execution authority is granted.

**Prerequisites** [BR-037](../../docs/backlog/r1-tools.md#br-037), [BR-026](../../docs/backlog/r1-core.md#br-026). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/shell/Cargo.toml) · A08 Execution · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Approved disposable runtime image and inert local programs.

**Output** Cover direct execution, terminal streams, timeouts, spill, background, notifications and descendant ownership. Record the boundary, changes, explicit exclusions and case IDs in `spec/runtime/jobs.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-038-P · Cancel a harmless long pipeline and verify complete output drain, no remaining owned child and responsive input.
- [ ] BR-038-N · A blocked consumer or disconnected terminal must not leave a detached task running.
- [ ] BR-038-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-038/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Guest runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-039

**Support isolated Python Eval**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · guests/python

**Dependents** BR-041

**Write scope** `spec/guests/python.md`, `tests/acceptance/BR-039/`, `crates/bridge-guests/src/python.rs`

**Exclusive group** scope/guests. No claim or execution authority is granted.

**Prerequisites** [BR-038](../../docs/backlog/r1-tools.md#br-038), [BR-029](../../docs/backlog/r1-core.md#br-029). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/shell/Cargo.toml) · A08 Execution · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Approved disposable runtime image and inert local programs.

**Output** Provide a retained optional Python kernel, scripts, callbacks, helper calls, reset and capability reporting. Record the boundary, changes, explicit exclusions and case IDs in `spec/guests/python.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-039-P · Two cells share state within one session. Reset clears it and a second session never sees it.
- [ ] BR-039-N · Missing interpreter, a dependency request or revoked callback returns a scoped error and no install.
- [ ] BR-039-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-039/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Guest runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-040

**Support isolated JavaScript Eval**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · guests/javascript

**Dependents** BR-041, BR-064

**Write scope** `spec/guests/javascript.md`, `tests/acceptance/BR-040/`, `crates/bridge-guests/src/javascript.rs`

**Exclusive group** scope/guests. No claim or execution authority is granted.

**Prerequisites** [BR-038](../../docs/backlog/r1-tools.md#br-038), [BR-029](../../docs/backlog/r1-core.md#br-029). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/shell/Cargo.toml) · A08 Execution · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Approved disposable runtime image and inert local programs.

**Output** Provide an explicit guest worker for retained JS evaluation, helpers and callbacks outside the Rust orchestration path. Record the boundary, changes, explicit exclusions and case IDs in `spec/guests/javascript.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-040-P · Evaluate two inert cells and compare preserved state, reset and cancellation to the reference.
- [ ] BR-040-N · The core still starts without a JS runtime and never loads a guest without authorization.
- [ ] BR-040-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-040/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Guest runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-041

**Align cross-language helper behavior**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 13 · blocked · guests/helpers

**Dependents** BR-076

**Write scope** `spec/guests/helpers.md`, `tests/acceptance/BR-041/`, `crates/bridge-guests/src/helpers.rs`

**Exclusive group** scope/guests. No claim or execution authority is granted.

**Prerequisites** [BR-039](../../docs/backlog/r1-tools.md#br-039), [BR-040](../../docs/backlog/r1-tools.md#br-040), [BR-026](../../docs/backlog/r1-core.md#br-026). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/crates/shell/Cargo.toml) · A08 Execution · [docs/SECURITY-PRIVACY.md](../../docs/SECURITY-PRIVACY.md) · Approved disposable runtime image and inert local programs.

**Output** Cover shell calls, completion, judge, agent, wait, workpool, kernel-defined tools and cross-language result envelopes. Record the boundary, changes, explicit exclusions and case IDs in `spec/guests/helpers.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-041-P · Compare paired Python and JS fixtures for normalized results, timeouts and jobs.
- [ ] BR-041-N · Nested calls cannot bypass grants, limits or guest termination.
- [ ] BR-041-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-041/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Guest runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-042

**Preserve language-server discovery and reads**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 11 · blocked · editor/lsp-read

**Dependents** BR-043

**Write scope** `spec/editor/lsp-read.md`, `tests/acceptance/BR-042/`, `crates/bridge-editor/src/lsp_read.rs`

**Exclusive group** scope/editor. No claim or execution authority is granted.

**Prerequisites** [BR-032](../../docs/backlog/r1-tools.md#br-032), [BR-029](../../docs/backlog/r1-core.md#br-029). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/lsp/index.ts) · A09 Editor · [docs/PARITY.md](../../docs/PARITY.md) · Local LSP and DAP peers with negotiated features.

**Output** Resolve profiles, roots, server startup, capability queries, references, definitions, hover, symbols and diagnostics. Record the boundary, changes, explicit exclusions and case IDs in `spec/editor/lsp-read.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-042-P · Check all 55 profiles for declared configuration and run position-sensitive fake peers plus available approved servers.
- [ ] BR-042-N · A server crash or mismatched offset must produce a precise error without unrelated mutations.
- [ ] BR-042-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-042/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Editor owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-043

**Validate editor mutations and diagnostics**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 13 · blocked · editor/lsp-write

**Dependents** BR-106

**Write scope** `spec/editor/lsp-write.md`, `tests/acceptance/BR-043/`, `crates/bridge-editor/src/lsp_write.rs`

**Exclusive group** scope/editor. No claim or execution authority is granted.

**Prerequisites** [BR-042](../../docs/backlog/r1-tools.md#br-042), [BR-036](../../docs/backlog/r1-tools.md#br-036). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/lsp/index.ts) · A09 Editor · [docs/PARITY.md](../../docs/PARITY.md) · Local LSP and DAP peers with negotiated features.

**Output** Cover rename, file moves, formatting, code actions, post-write diagnostics, reload and request handling. Record the boundary, changes, explicit exclusions and case IDs in `spec/editor/lsp-write.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-043-P · Compare a multi-file rename preview and final bytes to a separate oracle for all applicable LSP actions.
- [ ] BR-043-N · Reject stale revisions and partial application. Surface any recovery action explicitly.
- [ ] BR-043-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-043/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Editor owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-044

**Handle debug adapters with inert test peers**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 12 · blocked · editor/dap

**Dependents** BR-106

**Write scope** `spec/editor/dap.md`, `tests/acceptance/BR-044/`, `crates/bridge-editor/src/dap.rs`

**Exclusive group** scope/editor. No claim or execution authority is granted.

**Prerequisites** [BR-029](../../docs/backlog/r1-core.md#br-029), [BR-038](../../docs/backlog/r1-tools.md#br-038). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/lsp/index.ts) · A09 Editor · [docs/PARITY.md](../../docs/PARITY.md) · Local LSP and DAP peers with negotiated features.

**Output** Model 14 default profiles and 28 action selectors, capability negotiation, lifecycle and structured errors. Record the boundary, changes, explicit exclusions and case IDs in `spec/editor/dap.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-044-P · Use a toy paused program or inert replies to check state, stepping, output and cleanup.
- [ ] BR-044-N · Sensitive actions remain unavailable outside approved inert tests. Unsupported requests must leave state unchanged.
- [ ] BR-044-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-044/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Editor owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-045

**Extract isolation and worktree operations**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 10 · blocked · workspace/isolation

**Dependents** BR-046, BR-068

**Write scope** `spec/workspace/isolation.md`, `tests/acceptance/BR-045/`, `crates/bridge-workspace/src/isolation.rs`

**Exclusive group** scope/workspace. No claim or execution authority is granted.

**Prerequisites** [BR-031](../../docs/backlog/r1-tools.md#br-031), [BR-030](../../docs/backlog/r1-core.md#br-030). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/task/agents.ts) · A10 Delegation · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Isolated trees and deterministic child agents.

**Output** Support snapshot and copy backends, worktree lifecycle, ownership, diffs and cleanup by target. Record the boundary, changes, explicit exclusions and case IDs in `spec/workspace/isolation.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-045-P · Exercise each advertised backend and safe fallback on a disposable project with two independent changes.
- [ ] BR-045-N · A stale owner, failed clone or cleanup race must not overwrite the source workspace.
- [ ] BR-045-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-045/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Coordination owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-046

**Port local Git and JJ behavior**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 13 · blocked · workspace/vcs

**Dependents** BR-047, BR-048, BR-049, BR-070

**Write scope** `spec/workspace/vcs.md`, `tests/acceptance/BR-046/`, `crates/bridge-workspace/src/vcs.rs`

**Exclusive group** scope/workspace. No claim or execution authority is granted.

**Prerequisites** [BR-045](../../docs/backlog/r1-tools.md#br-045), [BR-036](../../docs/backlog/r1-tools.md#br-036). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/commit/pipeline.ts) · A11 Review · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Disposable Git or JJ trees and forge doubles.

**Output** Bind local VCS APIs, CLI-only exceptions, revision selection, diffs, status and conflict reporting. Record the boundary, changes, explicit exclusions and case IDs in `spec/workspace/vcs.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-046-P · Compare known commit graph, staged files and working tree after isolated operations.
- [ ] BR-046-N · A dirty base or unsupported signing path must not silently alter or publish history.
- [ ] BR-046-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-046/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Review owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-047

**Verify GitHub tool and URI semantics**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 14 · blocked · connectors/github

**Dependents** BR-106

**Write scope** `spec/connectors/github.md`, `tests/acceptance/BR-047/`, `crates/bridge-connectors/src/github.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-046](../../docs/backlog/r1-tools.md#br-046), [BR-013](../../docs/backlog/r1-baseline.md#br-013). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/commit/pipeline.ts) · A11 Review · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Disposable Git or JJ trees and forge doubles.

**Output** Cover 12 registered operations, PR and issue references, checkout, search, watch and controlled mutations in a fake service. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/github.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-047-P · A synthetic PR fixture resolves the right repository, head, checks and staged intent.
- [ ] BR-047-N · Wrong remote, expired authority or missing acknowledgment prevents a second write.
- [ ] BR-047-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-047/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Review owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-048

**Verify GitLab tool and URI semantics**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 14 · blocked · connectors/gitlab

**Dependents** BR-106

**Write scope** `spec/connectors/gitlab.md`, `tests/acceptance/BR-048/`, `crates/bridge-connectors/src/gitlab.rs`

**Exclusive group** scope/connectors. No claim or execution authority is granted.

**Prerequisites** [BR-046](../../docs/backlog/r1-tools.md#br-046), [BR-013](../../docs/backlog/r1-baseline.md#br-013). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/commit/pipeline.ts) · A11 Review · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Disposable Git or JJ trees and forge doubles.

**Output** Cover 21 operations, project paths, MR discussions, CI read and change proposals in a fake service. Record the boundary, changes, explicit exclusions and case IDs in `spec/connectors/gitlab.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-048-P · Check nested project IDs, pipeline status and discussion version against known fixtures.
- [ ] BR-048-N · A stale MR, retry without authority or ambiguous destination must produce no remote mutation.
- [ ] BR-048-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-048/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Review owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-049

**Produce reviewed change and commit proposals**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P1 · wave 14 · blocked · review/changes

**Dependents** BR-070

**Write scope** `spec/review/changes.md`, `tests/acceptance/BR-049/`, `crates/bridge-review/src/changes.rs`

**Exclusive group** scope/review. No claim or execution authority is granted.

**Prerequisites** [BR-046](../../docs/backlog/r1-tools.md#br-046), [BR-030](../../docs/backlog/r1-core.md#br-030), [BR-012](../../docs/backlog/r1-baseline.md#br-012). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/coding-agent/src/commit/pipeline.ts) · A11 Review · [docs/CONNECTORS.md](../../docs/CONNECTORS.md) · Disposable Git or JJ trees and forge doubles.

**Output** Support prioritized findings, verdict, selective staging, split plans, conventional messages and changelog proposals. Record the boundary, changes, explicit exclusions and case IDs in `spec/review/changes.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-049-P · A hand-labeled diff produces precise findings and preserves unrelated staged and unstaged files.
- [ ] BR-049-N · Changed head, failed checks or a self-approved proposal must block commitment.
- [ ] BR-049-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-049/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Review owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

## BR-050

**Prove the first end-to-end vertical slice**

BLOCKED_DEPENDENCIES · All listed dependencies must have accepted evidence. Separate authorization is required to begin.

**Queue** R1 · P0 · wave 13 · blocked · validation/first-turn

**Dependents** BR-090

**Write scope** `spec/validation/first-turn.md`, `tests/acceptance/BR-050/`

**Exclusive group** scope/validation. No claim or execution authority is granted.

**Prerequisites** [BR-023](../../docs/backlog/r1-core.md#br-023), [BR-024](../../docs/backlog/r1-core.md#br-024), [BR-036](../../docs/backlog/r1-tools.md#br-036), [BR-016](../../docs/backlog/r1-core.md#br-016). Use each accepted output at its reviewed revision.

**Inputs** [OMP v19.9.1 at a1f4b2567db4f911da9f62486a7c2030d35055d2](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/agent/src/agent-loop.ts) · A05 Runtime · [docs/ARCHITECTURE.md](../../docs/ARCHITECTURE.md) · Local synthetic provider, injected clock and interruption.

**Output** Demonstrate one offline intent, proposed edit, human decision, exact verification, persisted evidence and resume. Record the boundary, changes, explicit exclusions and case IDs in `spec/validation/first-turn.md`. Keep restricted evidence outside the repository.

**Independent acceptance**

- [ ] BR-050-P · Replay twice from clean profiles with byte-identical outcomes and one durable decision.
- [ ] BR-050-N · Reject the proposal once and interrupt after a successful save once. Neither path may duplicate the effect.
- [ ] BR-050-R · Repeat from clean inputs with one interruption or changed prerequisite. Compare durable state and effect count. For static reviews, invalidate one record and repeat the decision.
- [ ] Attach a redacted `BR-050/receipt.json` using [docs/QA.md](../../docs/QA.md) with fixture digest, source and candidate revisions, environment, actual results and open gaps.

**Review** Runtime owns scope. A separate verifier must reproduce the expected results and check negative evidence. Close only on accepted evidence and owner sign-off. Reopen on dependency drift.

**Outside scope** No post-R1 expansion, live service effects, signing or publication. Follow [AGENTS.md](../../AGENTS.md) and [docs/RELEASE-GATES.md](../../docs/RELEASE-GATES.md).

