# Effect and evidence states

**Family:** Policy
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft
**Enforcement:** Reference policy; adopters must implement enforcement in their own runtime.

This policy prevents operator interfaces and agents from collapsing intent, execution, and proof into a single misleading “success” state.

## Required states

A system that can request or perform effects should be able to represent these concepts separately:

- `observed` — state was read from a named source;
- `requested` — an effect was requested but has not been accepted;
- `accepted` — the responsible system accepted responsibility for the request;
- `queued` — work is waiting to run;
- `running` — execution is in progress;
- `succeeded` — the executor reports successful completion;
- `failed` — the executor reports a terminal failure;
- `unknown` — the final effect cannot currently be determined;
- `verified` — a fresh independent postcondition confirms the intended result;
- `stale` — evidence is too old or refers to a superseded version.

These labels may be adapted to a product vocabulary, but their meanings must not be merged accidentally.

## Rules

### Queueing is not execution

A queue receipt proves that a request entered a queue. It does not prove that the effect ran, succeeded, or remains relevant.

### Executor success is not verification

An executor may report success while the target changes immediately afterward or while the reported operation affected the wrong scope. Verification requires fresh evidence tied to the intended target and postcondition.

### Timeout does not prove failure

A timeout, lost connection, or client restart can make the outcome unknown while the underlying effect continues. Represent that uncertainty and reconcile authoritative state before retrying a non-idempotent action.

### Freshness is part of evidence

Evidence should carry enough context to judge freshness, such as an observed version, revision, sequence, generation, timestamp, or other target-specific marker. A newer target state can invalidate earlier conclusions.

### Availability is not authority

A visible tool, connected provider, authenticated session, enabled button, or discovered capability does not itself prove user consent or execution authority.

### Presentation does not create permission

An operator UI can explain, request, review, or display an effect. Permission must come from the runtime or human boundary that actually owns the action.

## Recommended receipt shape

A public implementation can use a small receipt such as:

```json
{
  "operation_id": "op_example_001",
  "target": "repository:example",
  "state": "verified",
  "requested_at": "2026-01-01T12:00:00Z",
  "observed_version": "example-revision",
  "evidence": [
    {
      "kind": "postcondition",
      "summary": "Expected file exists and focused validation passed."
    }
  ]
}
```

The example is illustrative. It is not a wire protocol or a claim that a particular service uses these exact fields.

## UI guidance

Prefer language that tells the operator exactly what is known:

- “Queued” instead of “Done” when only queue evidence exists.
- “Applied; verification pending” when execution is known but the postcondition is not.
- “Outcome unknown; reconciling” after a disconnect with no terminal receipt.
- “Stale — refresh required” when evidence no longer describes the current target.
- “Verified” only after fresh evidence confirms the intended result.

## Conformance expectations

An implementation following this policy should pass at least these tests:

1. a queued request is never rendered as verified;
2. a timeout can enter `unknown` without triggering an automatic mutating retry;
3. stale evidence is distinguishable from current evidence;
4. authority and capability availability are reported separately;
5. verification references the same target and intended postcondition as the original request.
