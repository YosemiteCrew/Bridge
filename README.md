# Bridge

Bridge is a Rust-native agent harness in the planning stage. The goal is to let a person describe an outcome, review what an agent proposes to change and verify what happened. A mission keeps its decisions, files and evidence together, even across interruptions.

**There is no installable release yet.** The [roadmap tracker](https://github.com/YosemiteCrew/Bridge/issues/1) links the entire backlog. Every work item has a stable ID, prerequisites, a proposed write scope and independent acceptance criteria.

## The first release

Imagine asking Bridge to fix a failing test. It should locate the relevant code, present a scoped edit, wait for any required approval, run the agreed checks and save the result. If the session stops halfway through, reopening it should show which changes were made and which decisions are still pending.

The first milestone covers the local terminal, native file and code tools, recoverable sessions, model routing, delegated work and interoperable clients. The release decision requires evidence for every approved capability and supported platform.

Later milestones add persistent workers, governed connections to business systems, editable documents and media with sources, and companion experiences on mobile and web. High-impact actions require human oversight.

## Project guide

| Start here | Decision |
| --- | --- |
| [Roadmap](ROADMAP.md) | Find a stable requirement ID, predecessor and acceptance case |
| [Agent instructions](AGENTS.md) | Check scope and safe operating boundaries |
| [Design](docs/ARCHITECTURE.md) · [Interaction](docs/INTERACTION.md) | Follow one mission through the system |
| [Parity](docs/PARITY.md) · [QA](docs/QA.md) · [Release](docs/RELEASE-GATES.md) | Identify missing proof before a decision |
| [CI](docs/CI.md) · [Platforms](docs/PLATFORMS.md) | Check planning validation and future release requirements |
| [Policy](docs/SECURITY-PRIVACY.md) · [Provider eligibility](docs/PROVIDER-ENTITLEMENTS.md) | Understand permission and cost boundaries |
| [Connectors](docs/CONNECTORS.md) · [Artifacts](docs/ARTIFACTS.md) · [Quality systems](docs/GXP.md) | Review later delivery tracks |
| [Rights](docs/LICENSING.md) · [Disclosure review](docs/PUBLIC-READINESS.md) | Check distribution terms and publication controls |

See [contributing](CONTRIBUTING.md) before proposing changes. Treat every submitted example and attachment as public.

## Planning checks

Run `python3 -I -B ci/check_planning.py` from the repository root. It checks documentation links, issue bindings, dependency order, license identity and reviewed pipeline definitions. No account, provider request or Rust build is required. See [CI activation](docs/CI.md) for each workflow's prerequisites.

## License

Bridge's original material is licensed under the [GNU Affero General Public License, version 3 only](LICENSE) (`AGPL-3.0-only`). See [licensing and source delivery](docs/LICENSING.md) for third-party terms.
