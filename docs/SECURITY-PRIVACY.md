# Security and privacy boundaries

Start with least privilege. Separate read, propose, approve, execute, verify and publish. Bind a decision to identity, tenant, destination, operation, payload digest, expected version and expiration. Re-evaluate on resume and on policy changes. The proposer cannot approve high-impact actions. Provide a human stop and a clear route to recovery.

Use synthetic fixtures and local doubles. Restrict security work to defensive controls, safe denials, dependency hygiene, permission review and evidence integrity. Record any unsupported restricted capability as an unavailable source ID. Do not include operational detail or active testing against third parties.

Never place credentials, identifiers tied to people, private links, environment dumps, customer records, raw traces, real screenshots or sensitive documents in code, commits, issues, comments, build artifacts or public examples. Record secret references as presence or absence only. Keep even sanitized evidence subject to owner review. Refuse untrusted configuration overrides and unapproved data egress.

Isolate guests and adapters. An isolated workspace protects changes but does not by itself restrict network, process or file access. Use explicit resource limits, read roots, write staging, data retention rules and child cleanup. Document mandatory dependencies and unsupported hosts.

If sensitive material is suspected, stop publication. Notify the designated owner through an approved confidential route, preserve the minimum necessary evidence, obtain remediation authorization and re-review all reachable copies. Never describe the sensitive detail in a public issue. See [public readiness](PUBLIC-READINESS.md).
