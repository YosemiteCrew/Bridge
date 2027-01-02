# Delivery map

[Live tracker](https://github.com/YosemiteCrew/Bridge/issues/1) · [152 linked issues](docs/BACKLOG.json) · [Dependency order](docs/EXECUTION.md)

**R1 reference freeze.** 150 engineering and quality slices, one independent publication review and one tracking issue. The [independent reproduction](tests/acceptance/BR-001/README.md) covers the reference freeze. Only a reviewed merge of the acceptance change to `dev` makes BR-002 through BR-005 eligible for reservation. These four slices share one exclusive group. Product workflows remain inactive. IDs are stable across migrations. Use each verified issue URL in the backlog. Recheck its marker before editing.

## Sequence

1. Freeze the reference, rights, target matrix and expected behavior. Build independent fixtures and lock the dependency graph.
2. Prove the first offline journey in [BR-050](docs/backlog/r1-tools.md#br-050). Work on the remaining approved capability families against the same contracts. Include CI assurance and native packaging from the first build.
3. Reconcile the complete dependency closure in [BR-106](docs/backlog/r1-release.md#br-106) and record the separate release decision in [BR-107](docs/backlog/r1-release.md#br-107). A missing required row is a hold.
4. After R1, progress the mission, integration, artifact, companion and governance tracks when their dependencies permit. R-numbers express release priority. They are not dates.
5. [BR-151](docs/backlog/publication.md#br-151) reviews publication after sanitized planning and inert CI setup. It is independent of shipping software. It never authorizes a visibility change by itself.

## Two-week operating cycle

Days 1–2 select the smallest unblocked work with frozen tests and available reviewers. Days 3–9 build in bounded parallel lanes and capture paired observations. Days 10–12 reproduce independently on target hosts and reconcile negative cases. Days 13–14 record ship or hold, unresolved IDs, incidents, regressions, lead time and next scopes. Repeat as needed. First cycle aims at source freeze, contracts and the narrow offline path subject to evidence.

Report accepted outcomes per engineer or eligible worker hour, escaped defects, reviewed capability closures, blocked time, p95 decision time, rerun rate and resource use. Compare to a historical year only with a common baseline and quality bar. Continuous operation requires authorized worker identities, hard budgets and a stop. No calendar or speed guarantee.

## Work index

- [R1 · Reference, ownership and contracts](docs/backlog/r1-baseline.md) · BR-001 through BR-013
- [R1 · Durable core and routing](docs/backlog/r1-core.md) · BR-014 through BR-030
- [R1 · Native tools and first journey](docs/backlog/r1-tools.md) · BR-031 through BR-050
- [R1 · Providers, protocols and extensions](docs/backlog/r1-interfaces.md) · BR-051 through BR-065
- [R1 · Coordination, media, terminal and operations](docs/backlog/r1-experience.md) · BR-066 through BR-090
- [R1 · CI, distributions and decision](docs/backlog/r1-release.md) · BR-091 through BR-107
- [R2 · Persistent missions](docs/backlog/r2-factory.md) · BR-108 through BR-111
- [R2 · Governed integrations](docs/backlog/r2-connectors.md) · BR-112 through BR-126
- [R3 · Editable sourced artifacts](docs/backlog/r3-artifacts.md) · BR-127 through BR-134
- [R4 · Mobile, handheld and web](docs/backlog/r4-clients.md) · BR-135 through BR-144
- [R5 · Enterprise and deployment assurance](docs/backlog/r5-quality.md) · BR-145 through BR-150
- [Publication · Independent visibility review](docs/backlog/publication.md) · BR-151

See [QA](docs/QA.md), [decision gates](docs/RELEASE-GATES.md) and the [source and target register](docs/PARITY.md). A reopened blocker invalidates dependent evidence.

## Selection and ownership

Read [execution waves](docs/EXECUTION.md), the [structured backlog](docs/BACKLOG.json) and [claim rules](AGENTS.md) before selecting any item. See the explicit authorization list and live claim before work. A release selection alone grants no execution rights.
