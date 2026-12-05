# Evidence-first change loop

**Family:** Workflow
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

This workflow is a provider-neutral loop for making changes through tools, agents, local automation, or a human-operated review queue without overstating what happened.

## State model

```text
OBSERVE -> PLAN -> PROPOSE -> EFFECT -> VERIFY -> RECONCILE
   ^                                             |
   +---------------------------------------------+
```

The arrows describe information flow, not automatic authority. A system may be allowed to observe and propose while a different local system or person owns the effect.

## OBSERVE

Capture the smallest fresh evidence needed to understand the target:

- exact repository/resource identity;
- current version, revision, or freshness marker;
- dirty/uncommitted state when applicable;
- relevant source/configuration;
- existing failures, queues, claims, or pending operations that affect the task.

If identity is ambiguous, stop here.

## PLAN

Write a bounded intent:

- what should change;
- what must not change;
- which paths/resources are in scope;
- what evidence would prove success;
- what conditions require stopping rather than improvising.

Do not treat the plan as an executed action.

## PROPOSE

Prepare the smallest reviewable change or typed action request.

Prefer explicit inputs over environment-dependent magic. Preserve version/precondition evidence when the target can change between observation and application.

At this stage the result is still a proposal, even if it has been placed in a queue.

## EFFECT

Let the component that actually owns authority perform the effect. Keep authority local to the appropriate boundary instead of assuming that tool visibility, catalog presence, authentication, or UI access grants permission.

Record a durable operation identity or receipt when available.

## VERIFY

Read fresh post-effect evidence. Verification should test the intended result and important negative conditions, not merely repeat that a request was submitted.

Examples:

- repository diff/status matches the intended paths;
- a parser or schema accepts the changed document;
- focused tests pass;
- a remote object reports the expected version;
- a denied path remains denied.

## RECONCILE

Classify the outcome using evidence:

- `verified_success`
- `verified_failure`
- `not_applied`
- `stale_evidence`
- `unknown_outcome`

For `stale_evidence`, observe again. For `unknown_outcome`, inspect authoritative state before retrying. Never turn a timeout or disconnected client into an assumed failure when the effect may have continued elsewhere.

## Stop conditions

Stop the loop instead of improvising when:

- the target identity changed;
- the source changed after the proposal was prepared;
- a newer conflicting decision or ownership claim appeared;
- required authority is absent or ambiguous;
- verification would require unsafe expansion of scope;
- the action outcome is unknown and replay may duplicate a mutation.

## Why this is useful

This loop scales from a one-file patch to a multi-tool agent workflow because it separates epistemic state from execution state. It makes a system easier to audit, safer to resume, and less likely to claim success from stale or incomplete evidence.
