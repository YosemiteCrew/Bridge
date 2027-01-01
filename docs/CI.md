# Inactive GitHub Actions preparation

All six YAML files reside in [.github/workflow-templates](../.github/workflow-templates/). No active workflow file is supplied. They describe future jobs and **cannot pass on a planning-only tree**. Core prerequisites include a reviewed Cargo workspace, lockfiles, audited tools, compatible runner images, configured approvals and available no-additional-cost capacity. Keep disabled until a separate activation decision. Missing prerequisites are BLOCKED.

| Template | Intended behavior once activated |
| --- | --- |
| [rust-pr](../.github/workflow-templates/rust-pr.yml) | Read-only pull request, merge queue and manual validation. Classify changes, check docs, format, strict Clippy, tests, coverage, contracts, supply and extended differential checks. A final always-run gate checks each outcome |
| [cache-prime](../.github/workflow-templates/cache-prime.yml) | Reviewed default branch only. Populate exact verified dependency archives. PR jobs restore only |
| [sonar](../.github/workflow-templates/sonar.yml) | Protected manual coverage generation followed by a separate restricted official scanner and exact revision gate |
| [signed rehearsal](../.github/workflow-templates/signed-rehearsal.yml) | Protected offline validation of preapproved signed inputs and recovery. No store, registry or artifact upload |
| [native](../.github/workflow-templates/native.yml) | Eight native cells with two concurrent matrix entries, independent clean-host checks and a separately approved provenance job |
| [companions](../.github/workflow-templates/companions.yml) | Later iOS, Android, web and supported Windows handheld preparation. Distinct channel receipt checks without publication |

## Three synthetic decision proofs

1. A prose-only PR with an available base still gets the required verdict. The extended differential job is explicitly N/A. All mandatory core results must pass once a real workspace exists.
2. A shared input, missing or unresolvable base, empty diff or merge group runs all checks. Remove or fail one expected result and require a failing verdict. Do not use a workflow-level path filter.
3. The future signing rehearsal consumes preapproved signed packages for the exact reviewed SHA in an isolated staging area. Verify signatures, restored previous version and zero external uploads, including on failure. Require cleanup. This rehearsal does not create a signing identity or claim a store result.

[Sonar Cloud Rust](https://docs.sonarsource.com/sonarqube-cloud/analyzing-source-code/languages/rust) requires CI-based analysis for Clippy and coverage import. Produce and validate both reports for the reviewed commit. A scanner success without both import receipts is insufficient.

## Preconditions and tool contracts

BR-091 must provide a reviewed runner bootstrap before activation. The proposed **bridge-ci** executable is a future versioned tool, absent here. Use pinned, independently distributed tools outside the checkout. Do not rely on a mutable runner PATH. Standard hosted images alone do not supply these custom commands. Prove support for the selected labels and resolve any image gap before enabling jobs. PR validation must use disposable isolated hosted capacity without persistent credentials. Keep inactive if no eligible runner exists. Build scripts and PR content are untrusted. Disable ambient service credentials, isolate network access, require review for changed workflow definitions, restrict token permissions and prohibit privileged PR paths.

| Command group | Minimum exit-zero contract |
| --- | --- |
| doctor, host, preflight | Verify image, included capacity, exact revision, applicable locks, release approvals, tools, SDKs, native architecture and independent test inventory. Fail missing inputs. Capacity must also be verified before scheduling |
| dependencies, feature-matrix | Verify cached archives against the lock and seed missing items from approved offline inputs. Test all supported feature sets and strict lint |
| docs, tests, coverage, differential | Validate links, DAG and workflows, compare discovered versus selected tests, enforce declared branch and line policy, reject missing LCOV and compare fixture outcomes |
| contracts, supply | Validate schema compatibility and peer transcripts. Verify advisory freshness and license rules, run local defensive static checks, redact diagnostics, produce nonempty CycloneDX evidence |
| sonar-inputs, sonar-policy, sonar-receipt | Bind approved origin, organization, project and revision. Reject configuration overrides and unreviewed hooks. Validate imported coverage and signed or independently retrieved gate result |
| package, verify, installer | Stage only the approved bundle and manifest. Require independently signed inputs where applicable. Check provenance chain, digest, signatures and target. Observe clean install, upgrade, smoke, rollback, removal and unchanged profile |
| subjects, provenance | Accept only the fixed eight expected bundle and receipt pairs. Validate signed observations and safe paths. Produce a checksums manifest and verify the attestation identity, workflow and digest set |
| rehearsal, verify-rehearsal | Verify preapproved signed inputs on the matching host, block external transfers, confirm local digest and recovery before cleanup |
| apple, android, web, windows, channel | Resolve locked project inputs, validate generated artifacts, require the applicable device, signing, beta and recovery receipts from a separately approved process. Never synthesize missing results |

Each command must reject unsupported options, zero-case execution, changed inputs and incomplete evidence. Output a machine-readable receipt under [QA](QA.md). Store only sanitized approved files in internal artifacts. The unsigned mobile preparation stage does not produce distribution-ready signed packages. Host signing, beta acceptance, external distribution and rollback remain distinct gated activities. See [PLATFORMS](PLATFORMS.md).

## Trust and speed

Keep PR checks unconditional at workflow level. Only explicit prose changes can skip the extended differential suite. No required core check may be skipped. Default to full checks on uncertainty. Require the final aggregator and independent release evidence. Configure parallel job limits at runner or repository level before enabling fan-out. Cancel superseded PR runs only. Review release queues manually because concurrency can replace pending requests. Use complete new runs after interruption.

Cache dependency archives only. Exact keys include OS, architecture, Rust target, toolchain, lock and configuration digest. No fallback prefixes, mutable executables or shared PR writes. Do not trust caches for authorization. Manual artifact names include commit, run ID, attempt and target where applicable. Require digest-error handling and an independently checked manifest. No automatic external publication. Retain short-lived internal artifacts only after approval.

The Sonar environment must require a separate reviewer, a trusted default branch, an approved server and a configured project. Use the SONAR_TOKEN secret only in the scanner step. Review external data transfer, network restrictions, scanner signature verification, required GPG support and an approved coverage mapping. Verify the exact Rust edition, coverage and quality gate on the same SHA. Do not send source by default. Separate provenance authorization requires eligible [GitHub attestations](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations). Grant OIDC and attestation write only in the isolated job. No registry push or store deployment.

Benchmark before setting speed budgets. Split queue, setup, compile, fixture, test and artifact spans by cache state and target. Compare like-for-like completion and failures under [QA](QA.md). Reuse the [public lessons](PIPELINE-EVIDENCE.md).

## Source pins

- [actions/checkout · 3d3c42e5aac5ba805825da76410c181273ba90b1](https://github.com/actions/checkout/tree/3d3c42e5aac5ba805825da76410c181273ba90b1)
- [actions/cache · caa296126883cff596d87d8935842f9db880ef25](https://github.com/actions/cache/tree/caa296126883cff596d87d8935842f9db880ef25)
- [actions/upload-artifact · cf430e030ddbb5b0abf93d22962f4752f3646cd9](https://github.com/actions/upload-artifact/tree/cf430e030ddbb5b0abf93d22962f4752f3646cd9)
- [actions/download-artifact · 9000827ccba6bdab643e8b6fd33ac0654aef8333](https://github.com/actions/download-artifact/tree/9000827ccba6bdab643e8b6fd33ac0654aef8333)
- [actions/attest · 1e69f48acb82d1966a394da916b4c1698aa569d6](https://github.com/actions/attest/tree/1e69f48acb82d1966a394da916b4c1698aa569d6)
- [SonarSource/sonarqube-scan-action · c7ee0f9df90b7aa20e8dcf9695dcfe2e7da5b4f2](https://github.com/SonarSource/sonarqube-scan-action/tree/c7ee0f9df90b7aa20e8dcf9695dcfe2e7da5b4f2)

Recheck action source and transitive dependencies before activation. Review [workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), [secure use](https://docs.github.com/en/actions/reference/security/secure-use) and [Sonar Rust coverage parameters](https://docs.sonarsource.com/sonarqube-server/2026.1/analyzing-source-code/test-coverage/test-coverage-parameters). Syntax validation does not prove runtime compatibility.
