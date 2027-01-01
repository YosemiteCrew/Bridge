# Provider eligibility before execution

A listed model, authenticated identity, authorized integration, execution mode and funding source are separate facts. Require positive, current evidence for each. Unverified billing is **UNKNOWN**, a distinct blocked state. An included-only route must have enforceable controls against overage and paid fallback. Block mixed or indeterminate routes. Review current terms at release.

| Provider | Individual interactive | Unattended | Hosted or enterprise |
| --- | --- | --- | --- |
| OpenAI | Verify eligible product and registration, direct user authorization, workspace and granted capability. Identity alone is insufficient | Require expressly documented support for the exact execution model and principal. No inherited app privilege | Separate hosted authorization, tenancy, controls and billing proof. Open-source status alone grants none |
| Anthropic | Unmodified Claude Code native sign-in is separate from a Bridge integration. Never collect or relay consumer credentials into a third-party harness | Require a permitted worker arrangement. A native interactive session does not qualify the worker | Use a separately permitted commercial route only under an applicable agreement and approved cost policy |
| Kimi | Personal interactive Code use only where the client, method and service rules permit it | Membership routes cannot run scheduled or queued unattended work | Require a distinct approved service arrangement |
| Other or local | Verify destination, rights, declared capacity and billing | Require an eligible worker identity and controlled resources | Require contract, tenancy, data flow and independent policy checks |

Record role, mode, route, evidence origin, expiry and decision without values of credentials. Inspect inherited configuration by presence before child creation and before any request. Recheck on renewal, workspace switch and retry. Always pause the affected lane on a limit. Never silently substitute another funding source or provider.

## Inert acceptance

| Fixture | Required evidence |
| --- | --- |
| Two fake lanes, one reaches a limit | That lane pauses durably, no secondary request or paid fallback. The independent eligible lane continues |
| A dummy inherited API-key indicator conflicts with the intended route | Preflight denies before process launch or network request. Report presence only |
| An interactive-only identity is queued overnight | Admission denies before enqueue. No stored credential or background resumption |
| Valid identity with missing billing proof | Return BILLING_UNKNOWN with zero dispatches. Keep separate from exhausted and unauthorized |

Review [OpenAI guide](https://developers.openai.com/cookbook/articles/sign-in-with-chatgpt), [open-source integration](https://developers.openai.com/siwc/token-sharing-open-source) and [recovery](https://developers.openai.com/siwc/token-sharing-open-source/errors-and-recovery), [Anthropic compliance](https://code.claude.com/docs/en/legal-and-compliance) and [native access](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan), [Kimi Code](https://www.kimi.com/code/docs/en/) and [guidelines](https://www.kimi.com/code/docs/en/kimi-code/community-guidelines.html). No live provider evaluation is represented.
