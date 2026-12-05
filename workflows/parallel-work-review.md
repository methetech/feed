# Parallel work review

**Family:** Workflow
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this workflow to split genuinely independent workstreams, run blinded independent checks, and merge outputs without write collisions or false completion claims.

## Flow

```text
VALIDATE_INDEPENDENCE -> PARTITION_SCOPES -> EXECUTE_SLICES -> BLINDED_REVIEW -> INTEGRATE_AND_VERIFY
```

## 1. VALIDATE_INDEPENDENCE

Confirm parallel execution actually earns its coordination overhead:

- tasks touch genuinely independent files, modules, or read-only inspection angles;
- no single deterministic tool answers the question cheaper and faster;
- one integration owner holds final synthesis and user-facing reporting responsibility.

If slices are tightly coupled, execute sequentially instead.

## 2. PARTITION_SCOPES

Issue concrete work packets specifying for each slice:

- exact objective, target revision, and read scope;
- **disjoint write scope** (or isolated branch/worktree) plus explicit no-touch paths;
- required deliverable and verification evidence;
- stop conditions (never overwrite concurrent edits or invoke blanket resets).

## 3. EXECUTE_SLICES

Run slices independently within their declared bounds. Do not treat "worker finished" or silence as merged proof; collect concrete diffs, files touched, test outputs, and unresolved gaps from each slice.

## 4. BLINDED_REVIEW

For high-impact changes or contested findings, run an independent review pass over raw diffs, requirements, and observed outputs **before** sharing the producer's narrative. Classify any disagreement (*factual dispute*, *interface mismatch*, *priority trade-off*) and resolve factual disputes with a bounded discriminating check rather than majority vote.

## 5. INTEGRATE_AND_VERIFY

Merge outputs under a single controlled write pass (or guarded patch/commit flow):

- check cross-boundary imports, shared schemas, registries, and formatting;
- run focused integration tests covering both new behavior and protected invariants;
- preserve any consequential dissent and reopen triggers;
- dissolve temporary worker overhead once verified.

## Stop conditions

Halt integration and reconcile before writing if two slices touched overlapping lines without a concurrency guard, a preimage changed mid-flight, or cross-slice verification fails.
