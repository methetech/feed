# Review a capability contract

Use this prompt to review a proposed agent/tool capability contract before implementation or release.

## Input

Provide the capability's intended behavior, request/result shape, effect class, target identity, authority model, failure semantics, and any compatibility fixtures already defined.

## Task

Review the contract as a logical interface, not as an implementation.

Check these areas explicitly:

### Identity and targeting

- Is the capability/version identity unambiguous?
- Is the intended target bound explicitly?
- Can a caller widen scope through paths, IDs, optional fields, or unknown fields?
- Are operation identities stable enough to reconcile an uncertain outcome?

### Authority

- What does authentication prove?
- What separately grants authority for this exact effect?
- Which local or resource-owner policy can still deny the operation?
- Does possession of a signed request, token, UI approval, or tool descriptor accidentally become sufficient authority by itself?

### Freshness and replay

- Are expiry/freshness semantics defined where needed?
- Can an accepted request be replayed?
- Are preconditions bound to the exact state that was reviewed?
- What happens if state changes between review and effect?

### Effects and bounds

- Is the effect class explicit: read, write, execute, external/network, or composite?
- Are filesystem, process, network, output, time, and cancellation bounds defined at the right layer?
- Can optional runtime behavior silently expand the declared effect?

### Result and receipt semantics

- Can the caller distinguish accepted, running, completed, failed, and unknown outcomes?
- Is a timeout correctly treated as uncertainty rather than proof of failure?
- Can results and receipts be tied back to the exact operation and target?
- Is privacy filtering/minimization applied before evidence crosses a trust boundary?

### Compatibility and errors

- Are unsupported versions/capabilities rejected rather than guessed?
- Is the error vocabulary bounded enough for deterministic handling?
- Are transport/serialization choices incorrectly being treated as semantic requirements?
- Are deliberately deferred decisions identified instead of being filled in by assumption?

### Fixtures

- Are there positive fixtures for accepted request/result/receipt shapes?
- Are denial fixtures included for identity mismatch, unsupported capability, stale precondition, expiry, replay, and local-policy denial when applicable?
- Do fixtures use synthetic identities and data?
- Are fixture-only fields clearly separated from the actual contract?

## Output

Return:

1. **Contract summary** — what the capability promises and does not promise.
2. **Authority gaps** — anything authenticated/visible but not safely authorized.
3. **Ambiguities** — semantics an implementation could interpret differently.
4. **Missing denial cases** — negative paths that need explicit treatment.
5. **Deferred decisions** — choices that should remain intentionally open.
6. **Minimum acceptance fixtures** — the smallest synthetic test matrix needed before implementation.
7. **Verdict** — `READY_FOR_IMPLEMENTATION`, `NEEDS_CONTRACT_REVISION`, or `HOLD_FOR_SECURITY_REVIEW` with concise reasons.

When reviewing receipts or evidence transfers, explicitly state whether minimization happens before the evidence crosses the trust boundary. Treat unknown filtering timing as an unresolved contract gap; a filter applied only after exposure does not satisfy the boundary. Include a synthetic denial or redaction fixture when the boundary is material.

Do not invent cryptographic formats, transport details, infrastructure topology, or implementation internals merely to make the contract look complete.
