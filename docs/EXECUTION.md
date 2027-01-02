# Execution waves

**R1 · Reference acceptance transition.** This table describes the state after independent review and merge into protected `dev`. Until then, use the current protected index. BR-002 through BR-005 share one exclusive group. A ready item still requires live reconciliation and a reservation. [Machine-readable snapshot](BACKLOG.json) · [Claim and priority rules](../AGENTS.md)

The table is topologically ordered. Select only after the active release, dependency, evidence, scope and claim checks. An independent lane need not wait for unrelated work in an earlier wave. The proposal reserves logical paths before source files exist. Review actual paths before claiming. Shared scaffolding, parent manifests or cross-slice edits require a separately reconciled scope. A planned item remains ineligible until explicitly promoted to ready. All 152 issue URLs in the [structured backlog](BACKLOG.json) are bound to verified stable IDs. The [tracker](https://github.com/YosemiteCrew/Bridge/issues/1) includes the full map. A URL is a reference, not permission to work.

| Wave | Release | Priority | Stable ID | State | Scope | Depends on | Unlocks |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | R1 | P0 | [BR-001](https://github.com/YosemiteCrew/Bridge/issues/2) · [spec](backlog/r1-baseline.md#br-001) | done | baseline/pin | None | BR-002, BR-003, BR-004, BR-005 |
| 2 | R1 | P0 | [BR-002](https://github.com/YosemiteCrew/Bridge/issues/3) · [spec](backlog/r1-baseline.md#br-002) | ready | baseline/rights | BR-001 | BR-006, BR-009, BR-034, BR-065, BR-071, BR-086, BR-088, BR-093 |
| 2 | R1 | P0 | [BR-003](https://github.com/YosemiteCrew/Bridge/issues/4) · [spec](backlog/r1-baseline.md#br-003) | ready | baseline/surfaces | BR-001 | BR-007, BR-087, BR-089 |
| 2 | R1 | P0 | [BR-004](https://github.com/YosemiteCrew/Bridge/issues/5) · [spec](backlog/r1-baseline.md#br-004) | ready | baseline/suites | BR-001 | BR-006, BR-007 |
| 2 | R1 | P0 | [BR-005](https://github.com/YosemiteCrew/Bridge/issues/6) · [spec](backlog/r1-baseline.md#br-005) | ready | baseline/targets | BR-001 | BR-006, BR-007, BR-009, BR-075, BR-088 |
| 3 | R1 | P0 | [BR-006](https://github.com/YosemiteCrew/Bridge/issues/7) · [spec](backlog/r1-baseline.md#br-006) | blocked | qa/reference | BR-002, BR-004, BR-005 | BR-008 |
| 3 | R1 | P0 | [BR-007](https://github.com/YosemiteCrew/Bridge/issues/8) · [spec](backlog/r1-baseline.md#br-007) | blocked | qa/coverage | BR-003, BR-004, BR-005 | BR-008, BR-010, BR-091 |
| 3 | R1 | P0 | [BR-009](https://github.com/YosemiteCrew/Bridge/issues/10) · [spec](backlog/r1-baseline.md#br-009) | blocked | runtime/build | BR-002, BR-005 | BR-014, BR-019, BR-022, BR-031, BR-088, BR-091 |
| 4 | R1 | P0 | [BR-008](https://github.com/YosemiteCrew/Bridge/issues/9) · [spec](backlog/r1-baseline.md#br-008) | blocked | qa/oracles | BR-006, BR-007 | BR-014, BR-019, BR-022, BR-055, BR-090, BR-092, BR-097 |
| 4 | R1 | P0 | [BR-010](https://github.com/YosemiteCrew/Bridge/issues/11) · [spec](backlog/r1-baseline.md#br-010) | blocked | core/mission | BR-007 | BR-011, BR-012, BR-013, BR-014, BR-024 |
| 4 | R1 | P0 | [BR-091](https://github.com/YosemiteCrew/Bridge/issues/92) · [spec](backlog/r1-release.md#br-091) | blocked | ci/bootstrap | BR-009, BR-007 | BR-092, BR-093, BR-096 |
| 5 | R1 | P0 | [BR-011](https://github.com/YosemiteCrew/Bridge/issues/12) · [spec](backlog/r1-baseline.md#br-011) | blocked | core/policy | BR-010 | BR-012, BR-013, BR-017, BR-019, BR-021, BR-087 |
| 5 | R1 | P0 | [BR-014](https://github.com/YosemiteCrew/Bridge/issues/15) · [spec](backlog/r1-core.md#br-014) | blocked | session/journal | BR-008, BR-009, BR-010 | BR-015, BR-016, BR-017, BR-023, BR-024, BR-078, BR-085 |
| 5 | R1 | P0 | [BR-092](https://github.com/YosemiteCrew/Bridge/issues/93) · [spec](backlog/r1-release.md#br-092) | blocked | ci/checks | BR-091, BR-008 | BR-094, BR-095 |
| 5 | R1 | P0 | [BR-093](https://github.com/YosemiteCrew/Bridge/issues/94) · [spec](backlog/r1-release.md#br-093) | blocked | ci/supply | BR-091, BR-002 | BR-094, BR-095, BR-096 |
| 6 | R1 | P0 | [BR-012](https://github.com/YosemiteCrew/Bridge/issues/13) · [spec](backlog/r1-baseline.md#br-012) | blocked | core/routing | BR-010, BR-011 | BR-023, BR-024, BR-026, BR-030, BR-033, BR-036, BR-049, BR-051 |
| 6 | R1 | P0 | [BR-013](https://github.com/YosemiteCrew/Bridge/issues/14) · [spec](backlog/r1-baseline.md#br-013) | blocked | core/effects | BR-010, BR-011 | BR-029, BR-047, BR-048, BR-061, BR-073, BR-083 |
| 6 | R1 | P0 | [BR-016](https://github.com/YosemiteCrew/Bridge/issues/17) · [spec](backlog/r1-core.md#br-016) | blocked | session/tree | BR-014 | BR-018, BR-028, BR-050, BR-059 |
| 6 | R1 | P0 | [BR-017](https://github.com/YosemiteCrew/Bridge/issues/18) · [spec](backlog/r1-core.md#br-017) | blocked | session/artifacts | BR-014, BR-011 | BR-018, BR-027, BR-032, BR-072, BR-076 |
| 6 | R1 | P0 | [BR-019](https://github.com/YosemiteCrew/Bridge/issues/20) · [spec](backlog/r1-core.md#br-019) | blocked | config/resolution | BR-008, BR-009, BR-011 | BR-020, BR-021, BR-022, BR-029, BR-051, BR-061, BR-078, BR-085, BR-086 |
| 6 | R1 | P0 | [BR-094](https://github.com/YosemiteCrew/Bridge/issues/95) · [spec](backlog/r1-release.md#br-094) | blocked | ci/sonar | BR-092, BR-093 | BR-106 |
| 6 | R1 | P1 | [BR-015](https://github.com/YosemiteCrew/Bridge/issues/16) · [spec](backlog/r1-core.md#br-015) | blocked | session/migrations | BR-014 | BR-018, BR-027 |
| 6 | R1 | P1 | [BR-095](https://github.com/YosemiteCrew/Bridge/issues/96) · [spec](backlog/r1-release.md#br-095) | blocked | ci/latency | BR-092, BR-093 | BR-106 |
| 7 | R1 | P0 | [BR-022](https://github.com/YosemiteCrew/Bridge/issues/23) · [spec](backlog/r1-core.md#br-022) | blocked | cli/dispatch | BR-008, BR-009, BR-019 | BR-023, BR-055, BR-080, BR-086, BR-088 |
| 7 | R1 | P0 | [BR-024](https://github.com/YosemiteCrew/Bridge/issues/25) · [spec](backlog/r1-core.md#br-024) | blocked | runtime/turn | BR-010, BR-012, BR-014 | BR-025, BR-027, BR-029, BR-050, BR-051, BR-055 |
| 7 | R1 | P1 | [BR-018](https://github.com/YosemiteCrew/Bridge/issues/19) · [spec](backlog/r1-core.md#br-018) | blocked | session/transfer | BR-015, BR-016, BR-017 | BR-083 |
| 7 | R1 | P1 | [BR-020](https://github.com/YosemiteCrew/Bridge/issues/21) · [spec](backlog/r1-core.md#br-020) | blocked | config/settings | BR-019 | BR-106 |
| 7 | R1 | P1 | [BR-021](https://github.com/YosemiteCrew/Bridge/issues/22) · [spec](backlog/r1-core.md#br-021) | blocked | config/discovery | BR-019, BR-011 | BR-063, BR-065, BR-066, BR-068, BR-080 |
| 8 | R1 | P0 | [BR-023](https://github.com/YosemiteCrew/Bridge/issues/24) · [spec](backlog/r1-core.md#br-023) | blocked | cli/print | BR-022, BR-014, BR-012 | BR-050 |
| 8 | R1 | P0 | [BR-029](https://github.com/YosemiteCrew/Bridge/issues/30) · [spec](backlog/r1-core.md#br-029) | blocked | runtime/tools | BR-013, BR-019, BR-024 | BR-030, BR-031, BR-035, BR-037, BR-039, BR-040, BR-042, BR-044, BR-057, BR-062, BR-063, BR-068, BR-072, BR-074, BR-075 |
| 8 | R1 | P0 | [BR-051](https://github.com/YosemiteCrew/Bridge/issues/52) · [spec](backlog/r1-interfaces.md#br-051) | blocked | providers/catalog | BR-012, BR-019, BR-024 | BR-052 |
| 8 | R1 | P0 | [BR-055](https://github.com/YosemiteCrew/Bridge/issues/56) · [spec](backlog/r1-interfaces.md#br-055) | blocked | protocol/rpc-wire | BR-008, BR-022, BR-024 | BR-056, BR-059 |
| 8 | R1 | P1 | [BR-025](https://github.com/YosemiteCrew/Bridge/issues/26) · [spec](backlog/r1-core.md#br-025) | blocked | runtime/queue | BR-024 | BR-026, BR-028, BR-053, BR-056, BR-060, BR-069, BR-080 |
| 8 | R1 | P1 | [BR-027](https://github.com/YosemiteCrew/Bridge/issues/28) · [spec](backlog/r1-core.md#br-027) | blocked | runtime/context | BR-015, BR-017, BR-024 | BR-028, BR-054 |
| 8 | R1 | P1 | [BR-088](https://github.com/YosemiteCrew/Bridge/issues/89) · [spec](backlog/r1-experience.md#br-088) | blocked | distribution/channel | BR-022, BR-009, BR-002, BR-005 | BR-096 |
| 9 | R1 | P0 | [BR-030](https://github.com/YosemiteCrew/Bridge/issues/31) · [spec](backlog/r1-core.md#br-030) | blocked | runtime/approvals | BR-029, BR-012 | BR-036, BR-037, BR-045, BR-049, BR-052, BR-057, BR-059, BR-062, BR-063, BR-066, BR-074, BR-075, BR-077, BR-078, BR-083, BR-087 |
| 9 | R1 | P0 | [BR-031](https://github.com/YosemiteCrew/Bridge/issues/32) · [spec](backlog/r1-tools.md#br-031) | blocked | native/files | BR-029, BR-009 | BR-032, BR-033, BR-034, BR-037, BR-045 |
| 9 | R1 | P0 | [BR-096](https://github.com/YosemiteCrew/Bridge/issues/97) · [spec](backlog/r1-release.md#br-096) | blocked | ci/native | BR-088, BR-091, BR-093 | BR-097 |
| 9 | R1 | P1 | [BR-026](https://github.com/YosemiteCrew/Bridge/issues/27) · [spec](backlog/r1-core.md#br-026) | blocked | runtime/schedule | BR-025, BR-012 | BR-038, BR-041, BR-054, BR-067, BR-084 |
| 9 | R1 | P1 | [BR-028](https://github.com/YosemiteCrew/Bridge/issues/29) · [spec](backlog/r1-core.md#br-028) | blocked | runtime/checkpoints | BR-016, BR-025, BR-027 | BR-056, BR-066, BR-069 |
| 9 | R1 | P1 | [BR-080](https://github.com/YosemiteCrew/Bridge/issues/81) · [spec](backlog/r1-experience.md#br-080) | blocked | terminal/composer | BR-022, BR-021, BR-025 | BR-081, BR-089 |
| 10 | R1 | P0 | [BR-032](https://github.com/YosemiteCrew/Bridge/issues/33) · [spec](backlog/r1-tools.md#br-032) | blocked | tools/files | BR-031, BR-017 | BR-035, BR-042, BR-060, BR-072 |
| 10 | R1 | P0 | [BR-052](https://github.com/YosemiteCrew/Bridge/issues/53) · [spec](backlog/r1-interfaces.md#br-052) | blocked | providers/eligibility | BR-051, BR-030 | BR-053, BR-068, BR-073, BR-076, BR-079 |
| 10 | R1 | P0 | [BR-087](https://github.com/YosemiteCrew/Bridge/issues/88) · [spec](backlog/r1-experience.md#br-087) | blocked | policy/restrictions | BR-003, BR-011, BR-030 | BR-106 |
| 10 | R1 | P0 | [BR-097](https://github.com/YosemiteCrew/Bridge/issues/98) · [spec](backlog/r1-release.md#br-097) | blocked | ci/installer | BR-096, BR-008 | BR-098, BR-099, BR-100, BR-101, BR-102, BR-103, BR-104, BR-105 |
| 10 | R1 | P1 | [BR-033](https://github.com/YosemiteCrew/Bridge/issues/34) · [spec](backlog/r1-tools.md#br-033) | blocked | tools/search | BR-031, BR-012 | BR-106 |
| 10 | R1 | P1 | [BR-034](https://github.com/YosemiteCrew/Bridge/issues/35) · [spec](backlog/r1-tools.md#br-034) | blocked | native/syntax | BR-031, BR-002 | BR-106 |
| 10 | R1 | P1 | [BR-037](https://github.com/YosemiteCrew/Bridge/issues/38) · [spec](backlog/r1-tools.md#br-037) | blocked | native/shell | BR-029, BR-030, BR-031 | BR-038 |
| 10 | R1 | P1 | [BR-045](https://github.com/YosemiteCrew/Bridge/issues/46) · [spec](backlog/r1-tools.md#br-045) | blocked | workspace/isolation | BR-031, BR-030 | BR-046, BR-068 |
| 10 | R1 | P1 | [BR-056](https://github.com/YosemiteCrew/Bridge/issues/57) · [spec](backlog/r1-interfaces.md#br-056) | blocked | protocol/rpc-commands | BR-055, BR-025, BR-028 | BR-057, BR-058 |
| 10 | R1 | P1 | [BR-059](https://github.com/YosemiteCrew/Bridge/issues/60) · [spec](backlog/r1-interfaces.md#br-059) | blocked | protocol/acp-sessions | BR-055, BR-016, BR-030 | BR-060 |
| 10 | R1 | P1 | [BR-063](https://github.com/YosemiteCrew/Bridge/issues/64) · [spec](backlog/r1-interfaces.md#br-063) | blocked | extensions/registry | BR-021, BR-029, BR-030 | BR-064, BR-065 |
| 10 | R1 | P1 | [BR-066](https://github.com/YosemiteCrew/Bridge/issues/67) · [spec](backlog/r1-experience.md#br-066) | blocked | coordination/plans | BR-028, BR-030, BR-021 | BR-067, BR-081 |
| 10 | R1 | P1 | [BR-075](https://github.com/YosemiteCrew/Bridge/issues/76) · [spec](backlog/r1-experience.md#br-075) | blocked | interaction/desktop | BR-030, BR-029, BR-005 | BR-082 |
| 10 | R1 | P1 | [BR-078](https://github.com/YosemiteCrew/Bridge/issues/79) · [spec](backlog/r1-experience.md#br-078) | blocked | memory/policy | BR-014, BR-019, BR-030 | BR-079 |
| 10 | R1 | P1 | [BR-083](https://github.com/YosemiteCrew/Bridge/issues/84) · [spec](backlog/r1-experience.md#br-083) | blocked | collaboration/share | BR-018, BR-030, BR-013 | BR-084 |
| 11 | R1 | P0 | [BR-035](https://github.com/YosemiteCrew/Bridge/issues/36) · [spec](backlog/r1-tools.md#br-035) | blocked | native/edit | BR-032, BR-029 | BR-036 |
| 11 | R1 | P1 | [BR-038](https://github.com/YosemiteCrew/Bridge/issues/39) · [spec](backlog/r1-tools.md#br-038) | blocked | runtime/jobs | BR-037, BR-026 | BR-039, BR-040, BR-044, BR-061, BR-074, BR-084 |
| 11 | R1 | P1 | [BR-042](https://github.com/YosemiteCrew/Bridge/issues/43) · [spec](backlog/r1-tools.md#br-042) | blocked | editor/lsp-read | BR-032, BR-029 | BR-043 |
| 11 | R1 | P1 | [BR-053](https://github.com/YosemiteCrew/Bridge/issues/54) · [spec](backlog/r1-interfaces.md#br-053) | blocked | providers/adapters | BR-052, BR-025 | BR-054 |
| 11 | R1 | P1 | [BR-057](https://github.com/YosemiteCrew/Bridge/issues/58) · [spec](backlog/r1-interfaces.md#br-057) | blocked | protocol/rpc-host | BR-056, BR-029, BR-030 | BR-058, BR-064, BR-077, BR-081 |
| 11 | R1 | P1 | [BR-060](https://github.com/YosemiteCrew/Bridge/issues/61) · [spec](backlog/r1-interfaces.md#br-060) | blocked | protocol/acp-updates | BR-059, BR-025, BR-032 | BR-106 |
| 11 | R1 | P1 | [BR-065](https://github.com/YosemiteCrew/Bridge/issues/66) · [spec](backlog/r1-interfaces.md#br-065) | blocked | extensions/packages | BR-063, BR-002, BR-021 | BR-079, BR-089 |
| 11 | R1 | P1 | [BR-068](https://github.com/YosemiteCrew/Bridge/issues/69) · [spec](backlog/r1-experience.md#br-068) | blocked | delegation/admit | BR-021, BR-045, BR-052, BR-029 | BR-069 |
| 11 | R1 | P1 | [BR-072](https://github.com/YosemiteCrew/Bridge/issues/73) · [spec](backlog/r1-experience.md#br-072) | blocked | retrieval/readers | BR-017, BR-032, BR-029 | BR-073 |
| 12 | R1 | P0 | [BR-036](https://github.com/YosemiteCrew/Bridge/issues/37) · [spec](backlog/r1-tools.md#br-036) | blocked | tools/preview | BR-035, BR-030, BR-012 | BR-043, BR-046, BR-050 |
| 12 | R1 | P1 | [BR-039](https://github.com/YosemiteCrew/Bridge/issues/40) · [spec](backlog/r1-tools.md#br-039) | blocked | guests/python | BR-038, BR-029 | BR-041 |
| 12 | R1 | P1 | [BR-040](https://github.com/YosemiteCrew/Bridge/issues/41) · [spec](backlog/r1-tools.md#br-040) | blocked | guests/javascript | BR-038, BR-029 | BR-041, BR-064 |
| 12 | R1 | P1 | [BR-044](https://github.com/YosemiteCrew/Bridge/issues/45) · [spec](backlog/r1-tools.md#br-044) | blocked | editor/dap | BR-029, BR-038 | BR-106 |
| 12 | R1 | P1 | [BR-054](https://github.com/YosemiteCrew/Bridge/issues/55) · [spec](backlog/r1-interfaces.md#br-054) | blocked | providers/recovery | BR-053, BR-026, BR-027 | BR-067, BR-085, BR-090 |
| 12 | R1 | P1 | [BR-058](https://github.com/YosemiteCrew/Bridge/issues/59) · [spec](backlog/r1-interfaces.md#br-058) | blocked | protocol/clients | BR-056, BR-057 | BR-098, BR-099, BR-100, BR-101, BR-102, BR-103, BR-104, BR-105 |
| 12 | R1 | P1 | [BR-061](https://github.com/YosemiteCrew/Bridge/issues/62) · [spec](backlog/r1-interfaces.md#br-061) | blocked | protocol/mcp-host | BR-013, BR-019, BR-038 | BR-062 |
| 12 | R1 | P1 | [BR-069](https://github.com/YosemiteCrew/Bridge/issues/70) · [spec](backlog/r1-experience.md#br-069) | blocked | delegation/pool | BR-068, BR-025, BR-028 | BR-070, BR-071, BR-081 |
| 12 | R1 | P1 | [BR-073](https://github.com/YosemiteCrew/Bridge/issues/74) · [spec](backlog/r1-experience.md#br-073) | blocked | retrieval/search | BR-072, BR-052, BR-013 | BR-106 |
| 12 | R1 | P1 | [BR-074](https://github.com/YosemiteCrew/Bridge/issues/75) · [spec](backlog/r1-experience.md#br-074) | blocked | interaction/browser | BR-029, BR-030, BR-038 | BR-106 |
| 12 | R1 | P1 | [BR-079](https://github.com/YosemiteCrew/Bridge/issues/80) · [spec](backlog/r1-experience.md#br-079) | blocked | memory/backends | BR-078, BR-065, BR-052 | BR-106 |
| 12 | R1 | P1 | [BR-084](https://github.com/YosemiteCrew/Bridge/issues/85) · [spec](backlog/r1-experience.md#br-084) | blocked | collaboration/broadcast | BR-083, BR-038, BR-026 | BR-106 |
| 13 | R1 | P0 | [BR-050](https://github.com/YosemiteCrew/Bridge/issues/51) · [spec](backlog/r1-tools.md#br-050) | blocked | validation/first-turn | BR-023, BR-024, BR-036, BR-016 | BR-090 |
| 13 | R1 | P1 | [BR-041](https://github.com/YosemiteCrew/Bridge/issues/42) · [spec](backlog/r1-tools.md#br-041) | blocked | guests/helpers | BR-039, BR-040, BR-026 | BR-076 |
| 13 | R1 | P1 | [BR-043](https://github.com/YosemiteCrew/Bridge/issues/44) · [spec](backlog/r1-tools.md#br-043) | blocked | editor/lsp-write | BR-042, BR-036 | BR-106 |
| 13 | R1 | P1 | [BR-046](https://github.com/YosemiteCrew/Bridge/issues/47) · [spec](backlog/r1-tools.md#br-046) | blocked | workspace/vcs | BR-045, BR-036 | BR-047, BR-048, BR-049, BR-070 |
| 13 | R1 | P1 | [BR-062](https://github.com/YosemiteCrew/Bridge/issues/63) · [spec](backlog/r1-interfaces.md#br-062) | blocked | protocol/mcp-surfaces | BR-061, BR-029, BR-030 | BR-106 |
| 13 | R1 | P1 | [BR-064](https://github.com/YosemiteCrew/Bridge/issues/65) · [spec](backlog/r1-interfaces.md#br-064) | blocked | extensions/guest | BR-063, BR-040, BR-057 | BR-106 |
| 13 | R1 | P1 | [BR-067](https://github.com/YosemiteCrew/Bridge/issues/68) · [spec](backlog/r1-experience.md#br-067) | blocked | coordination/goals | BR-066, BR-054, BR-026 | BR-071 |
| 13 | R1 | P1 | [BR-081](https://github.com/YosemiteCrew/Bridge/issues/82) · [spec](backlog/r1-experience.md#br-081) | blocked | terminal/views | BR-080, BR-066, BR-069, BR-057 | BR-082 |
| 13 | R1 | P1 | [BR-085](https://github.com/YosemiteCrew/Bridge/issues/86) · [spec](backlog/r1-experience.md#br-085) | blocked | operations/stats | BR-019, BR-014, BR-054 | BR-086 |
| 14 | R1 | P1 | [BR-047](https://github.com/YosemiteCrew/Bridge/issues/48) · [spec](backlog/r1-tools.md#br-047) | blocked | connectors/github | BR-046, BR-013 | BR-106 |
| 14 | R1 | P1 | [BR-048](https://github.com/YosemiteCrew/Bridge/issues/49) · [spec](backlog/r1-tools.md#br-048) | blocked | connectors/gitlab | BR-046, BR-013 | BR-106 |
| 14 | R1 | P1 | [BR-049](https://github.com/YosemiteCrew/Bridge/issues/50) · [spec](backlog/r1-tools.md#br-049) | blocked | review/changes | BR-046, BR-030, BR-012 | BR-070 |
| 14 | R1 | P1 | [BR-071](https://github.com/YosemiteCrew/Bridge/issues/72) · [spec](backlog/r1-experience.md#br-071) | blocked | coordination/experiments | BR-067, BR-069, BR-002 | BR-089 |
| 14 | R1 | P1 | [BR-076](https://github.com/YosemiteCrew/Bridge/issues/77) · [spec](backlog/r1-experience.md#br-076) | blocked | media/methods | BR-052, BR-041, BR-017 | BR-077 |
| 14 | R1 | P1 | [BR-082](https://github.com/YosemiteCrew/Bridge/issues/83) · [spec](backlog/r1-experience.md#br-082) | blocked | terminal/access | BR-081, BR-075 | BR-098, BR-099, BR-100, BR-101, BR-102, BR-103, BR-104, BR-105 |
| 14 | R1 | P1 | [BR-086](https://github.com/YosemiteCrew/Bridge/issues/87) · [spec](backlog/r1-experience.md#br-086) | blocked | operations/utilities | BR-022, BR-019, BR-002, BR-085 | BR-089 |
| 14 | R1 | P1 | [BR-090](https://github.com/YosemiteCrew/Bridge/issues/91) · [spec](backlog/r1-experience.md#br-090) | blocked | validation/speed | BR-050, BR-008, BR-054 | BR-106 |
| 15 | R1 | P1 | [BR-070](https://github.com/YosemiteCrew/Bridge/issues/71) · [spec](backlog/r1-experience.md#br-070) | blocked | delegation/merge | BR-069, BR-046, BR-049 | BR-106 |
| 15 | R1 | P1 | [BR-077](https://github.com/YosemiteCrew/Bridge/issues/78) · [spec](backlog/r1-experience.md#br-077) | blocked | media/live | BR-076, BR-057, BR-030 | BR-106 |
| 15 | R1 | P1 | [BR-089](https://github.com/YosemiteCrew/Bridge/issues/90) · [spec](backlog/r1-experience.md#br-089) | blocked | cli/discovery | BR-003, BR-080, BR-065, BR-071, BR-086 | BR-098, BR-099, BR-100, BR-101, BR-102, BR-103, BR-104, BR-105 |
| 16 | R1 | P1 | [BR-098](https://github.com/YosemiteCrew/Bridge/issues/99) · [spec](backlog/r1-release.md#br-098) | blocked | targets/x86_64-unknown-linux-gnu | BR-097, BR-082, BR-089, BR-058 | BR-106 |
| 16 | R1 | P1 | [BR-099](https://github.com/YosemiteCrew/Bridge/issues/100) · [spec](backlog/r1-release.md#br-099) | blocked | targets/aarch64-unknown-linux-gnu | BR-097, BR-082, BR-089, BR-058 | BR-106 |
| 16 | R1 | P1 | [BR-100](https://github.com/YosemiteCrew/Bridge/issues/101) · [spec](backlog/r1-release.md#br-100) | blocked | targets/x86_64-unknown-linux-musl | BR-097, BR-082, BR-089, BR-058 | BR-106 |
| 16 | R1 | P1 | [BR-101](https://github.com/YosemiteCrew/Bridge/issues/102) · [spec](backlog/r1-release.md#br-101) | blocked | targets/aarch64-unknown-linux-musl | BR-097, BR-082, BR-089, BR-058 | BR-106 |
| 16 | R1 | P1 | [BR-102](https://github.com/YosemiteCrew/Bridge/issues/103) · [spec](backlog/r1-release.md#br-102) | blocked | targets/x86_64-apple-darwin | BR-097, BR-082, BR-089, BR-058 | BR-106 |
| 16 | R1 | P1 | [BR-103](https://github.com/YosemiteCrew/Bridge/issues/104) · [spec](backlog/r1-release.md#br-103) | blocked | targets/aarch64-apple-darwin | BR-097, BR-082, BR-089, BR-058 | BR-106 |
| 16 | R1 | P1 | [BR-104](https://github.com/YosemiteCrew/Bridge/issues/105) · [spec](backlog/r1-release.md#br-104) | blocked | targets/x86_64-pc-windows-msvc | BR-097, BR-082, BR-089, BR-058 | BR-106, BR-142 |
| 16 | R1 | P1 | [BR-105](https://github.com/YosemiteCrew/Bridge/issues/106) · [spec](backlog/r1-release.md#br-105) | blocked | targets/aarch64-pc-windows-msvc | BR-097, BR-082, BR-089, BR-058 | BR-106, BR-142 |
| 17 | R1 | P0 | [BR-106](https://github.com/YosemiteCrew/Bridge/issues/107) · [spec](backlog/r1-release.md#br-106) | blocked | validation/closure | BR-020, BR-033, BR-034, BR-043, BR-044, BR-047, BR-048, BR-060, BR-062, BR-064, BR-070, BR-073, BR-074, BR-077, BR-079, BR-084, BR-087, BR-090, BR-094, BR-095, BR-098, BR-099, BR-100, BR-101, BR-102, BR-103, BR-104, BR-105 | BR-107 |
| 18 | R1 | P0 | [BR-107](https://github.com/YosemiteCrew/Bridge/issues/108) · [spec](backlog/r1-release.md#br-107) | blocked | validation/r1 | BR-106 | BR-108, BR-112, BR-127, BR-135 |
| 19 | R2 | P0 | [BR-108](https://github.com/YosemiteCrew/Bridge/issues/109) · [spec](backlog/r2-factory.md#br-108) | planned | factory/leases | BR-107 | BR-109, BR-110 |
| 19 | R2 | P0 | [BR-112](https://github.com/YosemiteCrew/Bridge/issues/113) · [spec](backlog/r2-connectors.md#br-112) | planned | connectors/registry | BR-107 | BR-113, BR-114, BR-115, BR-116, BR-117, BR-118, BR-119, BR-120, BR-121, BR-122, BR-123, BR-124, BR-125, BR-126 |
| 19 | R3 | P0 | [BR-127](https://github.com/YosemiteCrew/Bridge/issues/128) · [spec](backlog/r3-artifacts.md#br-127) | planned | artifacts/graph | BR-107 | BR-128, BR-129, BR-130, BR-131, BR-133 |
| 20 | R2 | P0 | [BR-109](https://github.com/YosemiteCrew/Bridge/issues/110) · [spec](backlog/r2-factory.md#br-109) | planned | factory/reconcile | BR-108 | BR-111, BR-113 |
| 20 | R2 | P1 | [BR-110](https://github.com/YosemiteCrew/Bridge/issues/111) · [spec](backlog/r2-factory.md#br-110) | planned | experience/mission | BR-108 | BR-111, BR-135 |
| 20 | R3 | P2 | [BR-128](https://github.com/YosemiteCrew/Bridge/issues/129) · [spec](backlog/r3-artifacts.md#br-128) | planned | artifacts/slides | BR-127 | BR-134 |
| 20 | R3 | P2 | [BR-129](https://github.com/YosemiteCrew/Bridge/issues/130) · [spec](backlog/r3-artifacts.md#br-129) | planned | artifacts/documents | BR-127 | BR-134 |
| 20 | R3 | P2 | [BR-130](https://github.com/YosemiteCrew/Bridge/issues/131) · [spec](backlog/r3-artifacts.md#br-130) | planned | artifacts/sheets | BR-127 | BR-134 |
| 20 | R3 | P2 | [BR-131](https://github.com/YosemiteCrew/Bridge/issues/132) · [spec](backlog/r3-artifacts.md#br-131) | planned | artifacts/images | BR-127 | BR-132 |
| 20 | R3 | P2 | [BR-133](https://github.com/YosemiteCrew/Bridge/issues/134) · [spec](backlog/r3-artifacts.md#br-133) | planned | artifacts/voice | BR-127 | BR-134 |
| 21 | R2 | P0 | [BR-113](https://github.com/YosemiteCrew/Bridge/issues/114) · [spec](backlog/r2-connectors.md#br-113) | planned | connectors/proposals | BR-112, BR-109 | BR-114, BR-115, BR-116, BR-117, BR-118, BR-119, BR-120, BR-121, BR-122, BR-123, BR-124, BR-125, BR-126, BR-134, BR-145 |
| 21 | R4 | P0 | [BR-135](https://github.com/YosemiteCrew/Bridge/issues/136) · [spec](backlog/r4-clients.md#br-135) | planned | clients/contract | BR-107, BR-110 | BR-136, BR-138, BR-140, BR-142 |
| 21 | R2 | P1 | [BR-111](https://github.com/YosemiteCrew/Bridge/issues/112) · [spec](backlog/r2-factory.md#br-111) | planned | factory/scheduler | BR-109, BR-110 | BR-145 |
| 21 | R3 | P2 | [BR-132](https://github.com/YosemiteCrew/Bridge/issues/133) · [spec](backlog/r3-artifacts.md#br-132) | planned | artifacts/motion | BR-131 | BR-134 |
| 22 | R5 | P0 | [BR-145](https://github.com/YosemiteCrew/Bridge/issues/146) · [spec](backlog/r5-quality.md#br-145) | planned | enterprise/governance | BR-111, BR-113 | BR-146, BR-147 |
| 22 | R3 | P1 | [BR-134](https://github.com/YosemiteCrew/Bridge/issues/135) · [spec](backlog/r3-artifacts.md#br-134) | planned | artifacts/publication | BR-128, BR-129, BR-130, BR-132, BR-133, BR-113 | None |
| 22 | R2 | P2 | [BR-114](https://github.com/YosemiteCrew/Bridge/issues/115) · [spec](backlog/r2-connectors.md#br-114) | planned | connectors/teams | BR-112, BR-113 | None |
| 22 | R2 | P2 | [BR-115](https://github.com/YosemiteCrew/Bridge/issues/116) · [spec](backlog/r2-connectors.md#br-115) | planned | connectors/jira | BR-112, BR-113 | None |
| 22 | R2 | P2 | [BR-116](https://github.com/YosemiteCrew/Bridge/issues/117) · [spec](backlog/r2-connectors.md#br-116) | planned | connectors/confluence | BR-112, BR-113 | None |
| 22 | R2 | P2 | [BR-117](https://github.com/YosemiteCrew/Bridge/issues/118) · [spec](backlog/r2-connectors.md#br-117) | planned | connectors/github-app | BR-112, BR-113 | BR-146 |
| 22 | R2 | P2 | [BR-118](https://github.com/YosemiteCrew/Bridge/issues/119) · [spec](backlog/r2-connectors.md#br-118) | planned | connectors/gitlab-events | BR-112, BR-113 | BR-146 |
| 22 | R2 | P2 | [BR-119](https://github.com/YosemiteCrew/Bridge/issues/120) · [spec](backlog/r2-connectors.md#br-119) | planned | connectors/slack | BR-112, BR-113 | None |
| 22 | R2 | P2 | [BR-120](https://github.com/YosemiteCrew/Bridge/issues/121) · [spec](backlog/r2-connectors.md#br-120) | planned | connectors/workspace | BR-112, BR-113 | None |
| 22 | R2 | P2 | [BR-121](https://github.com/YosemiteCrew/Bridge/issues/122) · [spec](backlog/r2-connectors.md#br-121) | planned | connectors/crm | BR-112, BR-113 | None |
| 22 | R2 | P2 | [BR-122](https://github.com/YosemiteCrew/Bridge/issues/123) · [spec](backlog/r2-connectors.md#br-122) | planned | connectors/erp | BR-112, BR-113 | None |
| 22 | R4 | P2 | [BR-136](https://github.com/YosemiteCrew/Bridge/issues/137) · [spec](backlog/r4-clients.md#br-136) | planned | clients/ios | BR-135 | BR-137 |
| 22 | R4 | P2 | [BR-138](https://github.com/YosemiteCrew/Bridge/issues/139) · [spec](backlog/r4-clients.md#br-138) | planned | clients/android | BR-135 | BR-139 |
| 22 | R4 | P2 | [BR-140](https://github.com/YosemiteCrew/Bridge/issues/141) · [spec](backlog/r4-clients.md#br-140) | planned | clients/web | BR-135 | BR-141, BR-143 |
| 22 | R2 | P3 | [BR-123](https://github.com/YosemiteCrew/Bridge/issues/124) · [spec](backlog/r2-connectors.md#br-123) | planned | connectors/itsm | BR-112, BR-113 | None |
| 22 | R2 | P3 | [BR-124](https://github.com/YosemiteCrew/Bridge/issues/125) · [spec](backlog/r2-connectors.md#br-124) | planned | connectors/s3 | BR-112, BR-113 | None |
| 22 | R2 | P3 | [BR-125](https://github.com/YosemiteCrew/Bridge/issues/126) · [spec](backlog/r2-connectors.md#br-125) | planned | connectors/azure | BR-112, BR-113 | None |
| 22 | R2 | P3 | [BR-126](https://github.com/YosemiteCrew/Bridge/issues/127) · [spec](backlog/r2-connectors.md#br-126) | planned | connectors/gcs | BR-112, BR-113 | None |
| 22 | R4 | P3 | [BR-142](https://github.com/YosemiteCrew/Bridge/issues/143) · [spec](backlog/r4-clients.md#br-142) | planned | clients/windows-choice | BR-135, BR-104, BR-105 | BR-143 |
| 23 | R5 | P1 | [BR-146](https://github.com/YosemiteCrew/Bridge/issues/147) · [spec](backlog/r5-quality.md#br-146) | planned | enterprise/delivery | BR-145, BR-117, BR-118 | BR-148 |
| 23 | R5 | P1 | [BR-147](https://github.com/YosemiteCrew/Bridge/issues/148) · [spec](backlog/r5-quality.md#br-147) | planned | enterprise/records | BR-145 | BR-148 |
| 23 | R4 | P2 | [BR-137](https://github.com/YosemiteCrew/Bridge/issues/138) · [spec](backlog/r4-clients.md#br-137) | planned | distribution/ios | BR-136 | BR-144 |
| 23 | R4 | P2 | [BR-139](https://github.com/YosemiteCrew/Bridge/issues/140) · [spec](backlog/r4-clients.md#br-139) | planned | distribution/android | BR-138 | BR-144 |
| 23 | R4 | P2 | [BR-141](https://github.com/YosemiteCrew/Bridge/issues/142) · [spec](backlog/r4-clients.md#br-141) | planned | distribution/web | BR-140 | BR-144 |
| 23 | R4 | P3 | [BR-143](https://github.com/YosemiteCrew/Bridge/issues/144) · [spec](backlog/r4-clients.md#br-143) | planned | distribution/windows | BR-142, BR-140 | BR-144 |
| 24 | R5 | P0 | [BR-148](https://github.com/YosemiteCrew/Bridge/issues/149) · [spec](backlog/r5-quality.md#br-148) | planned | quality/intended-use | BR-147, BR-146 | BR-149 |
| 24 | R4 | P1 | [BR-144](https://github.com/YosemiteCrew/Bridge/issues/145) · [spec](backlog/r4-clients.md#br-144) | planned | distribution/channels | BR-137, BR-139, BR-141, BR-143 | None |
| 25 | R5 | P1 | [BR-149](https://github.com/YosemiteCrew/Bridge/issues/150) · [spec](backlog/r5-quality.md#br-149) | planned | quality/qualification | BR-148 | BR-150 |
| 26 | R5 | P1 | [BR-150](https://github.com/YosemiteCrew/Bridge/issues/151) · [spec](backlog/r5-quality.md#br-150) | planned | quality/change | BR-149 | None |

[BR-151](https://github.com/YosemiteCrew/Bridge/issues/152) · [spec](backlog/publication.md#br-151) is the separate blocked owner gate. BR-000 is the tracker. Neither is a candidate for engineering selection.

## Synthetic selection cases

| Fixture | Eligible decision |
| --- | --- |
| no active release | Select none |
| predecessor not accepted | Select none |
| same file already reserved | Select none |
| expired claim is fenced | Select none |
| unknown claim is fenced | Select none |
| priority before ID | BR-022 |
| stable ID breaks equal rank | BR-003 |
| unavailable lane does not block peers | BR-004 |
| later release unavailable | Select none |
| earlier wave first | BR-003 |
| group already reserved | Select none |
| claimed entry excluded | Select none |

See the [fixture inputs](BACKLOG.json) for overrides. The planning check runs all twelve cases. Use `--explain-next` for the offline forecast. It grants no claims and starts no work.
