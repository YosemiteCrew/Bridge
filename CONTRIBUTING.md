# Contributing

Read [AGENTS](AGENTS.md). Search open and closed items by stable ID before creating a proposal. Describe a single observable outcome, explicit exclusions, dependency IDs and a failure case.

Open ordinary PRs against `dev`. Only a reviewed promotion from `YosemiteCrew/Bridge:dev` may target `main`. Include the promoted revision, scope, evidence and recovery plan. Never push directly to either branch. Follow the [branch policy](docs/CI.md#branch-policy).

For an authorized change, isolate work on the approved base. Include only relevant files and a line-by-line reviewed diff. Keep public records synthetic. Retain required notices for reused material, pin dependencies and describe recovery. Do not submit credentials, logs containing personal data or sensitive reproductions.

A reviewer independent of the author verifies the exact revision, recomputes each negative case and checks notices, accessibility, applicable hosts, privacy and permission behavior. New tests need a demonstration that an incorrect fixture fails. No unexplained skips. Record a HOLD when a prerequisite cannot be checked. See [QA](docs/QA.md) and [release gates](docs/RELEASE-GATES.md).
