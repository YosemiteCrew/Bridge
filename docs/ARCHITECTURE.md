# One mission, one authority boundary

The intended product has one core and several views. Terminal, protocol client and later companion surfaces submit intent to the same Rust state machine. A user can resume a task, inspect evidence and stop effects from any eligible view.

## First complete path

An offline request enters the CLI with a fixture model and a disposable tree. The runtime loads trusted configuration, opens a durable session and journals proposed edits. Policy evaluates purpose, resource, identity, grant, expiry and expected version. A person approves the exact preview. The broker applies once, verifies the result and stores the evidence. Resume after interruption must produce the same result. BR-050 demonstrates this path. It cannot close the rest of R1.

## Contract boundaries

| Contract | Required fields and behavior |
| --- | --- |
| Mission v1 | Stable ID, parent, intent, acceptance, owner role, policy version, allowed tools, budget, deadline, checkpoint and cancellation generation |
| Event v1 | Mission ID, sequence, causation, version, observed time, type and redacted evidence pointer. Append before acknowledgment and replay by cursor |
| Decision v1 | Subject role, scope, purpose, effect class, payload digest, expected resource version, expiry, policy and one-use approval |
| Connector v1 | Capabilities, tenant scope, read cursor, proposal, precondition, idempotency key, receipt, reconciliation and revoke |
| Artifact v1 | Object ID, revision, lineage, source anchors, rights, editor format, renderer version, preview digest, verification and delivery state |

Persist proposed, awaiting approval, executing, verifying, settled, paused, failed and canceled transitions. Store transport connectivity and remote publication separately. Unknown versions cannot authorize effects. Bind grants to one immutable proposal. An interrupted external call stays unresolved until authoritative readback.

## Rust ownership

The core owns policy, scheduling, model routing, tools, session durability and terminal rendering. Optional language workers run behind explicit grants and revocable IPC. See [native reuse and verification](PARITY.md#rust-ownership) for source provenance and the tests that establish this boundary.

## Later workers

An authoritative lease store assigns monotonically increasing epochs. Each effect checks epoch, base revision, cancellation and policy at commit. Journal the proposal and outbox entry before external work. After a lost acknowledgment read the destination before considering a retry. Quarantine divergent state and preserve the human decision. No worker can independently approve its own high-impact operation.
