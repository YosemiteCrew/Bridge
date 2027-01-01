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

Evaluate the pinned [workspace](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/Cargo.toml) and [lock](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/Cargo.lock). Direct-link candidates are ast, builtins, edit, iso, predict, shell, vcs, vfs, voice, web and xfs. Check feature flags, native dependencies, build scripts, upstream patches and rights per crate. Extract useful logic from the natives addon behind plain Rust interfaces. Trace every [declared native export](https://github.com/can1357/oh-my-pi/blob/a1f4b2567db4f911da9f62486a7c2030d35055d2/packages/natives/native/index.d.ts) to a direct link, extracted unit, rewritten unit or named gap.

Replace the TypeScript launch path, discovery, agent loop, session handling, policy, model adapters, tools, RPC and renderer in measured slices. Use the upstream build only as a future isolated comparison reference after review. Test local operation in an image without Node, Bun, package-manager bootstrap, N-API or embedded JS orchestration. Inspect linked payloads, child processes and startup traces. JS and Python Eval and JS extension semantics require optional scoped guest processes with IPC, cancellation, bounded I/O and revocation. An unavailable required guest capability remains a gap.

## Later workers

An authoritative lease store assigns monotonically increasing epochs. Each effect checks epoch, base revision, cancellation and policy at commit. Journal the proposal and outbox entry before external work. After a lost acknowledgment read the destination before considering a retry. Quarantine divergent state and preserve the human decision. No worker can independently approve its own high-impact operation.
