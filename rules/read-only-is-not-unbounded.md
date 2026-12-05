# Read-only is not unbounded

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

A capability can be read-only and still be unsafe.

Read operations can consume unbounded time or memory, traverse outside the intended target, inherit dangerous environment state, follow mutable references, expose confidential output, or trigger hidden network behavior. Treat "does not write" as one property, not as the complete security model.

## Required bounds

For a read-only local capability, define the smallest useful contract for each of these:

1. **Target identity** — require the exact root, resource, or object intended by the caller. Do not silently widen to a parent, sibling, or similarly named target.
2. **Operation shape** — allow known operations and explicit arguments rather than an open-ended command surface.
3. **Input size** — bound caller-controlled input before execution.
4. **Output size** — cap retained output and fail closed on overflow rather than growing memory or temporary files without limit.
5. **Deadline** — use one bounded deadline for the whole logical read, including any internal sub-reads.
6. **Environment** — pass only environment values needed for the operation; do not inherit unrelated configuration that can change meaning or trigger credentials, network access, hooks, or helpers.
7. **Path containment** — reject traversal, unexpected absolute paths, path-pattern expansion, and other syntax that widens the authorized scope.
8. **Reference identity** — when a read depends on a file or descriptor that may change while being opened, verify that the object read is the object that was inspected.
9. **Error behavior** — malformed, ambiguous, truncated, or unsupported input should fail closed instead of returning a plausible partial result.
10. **Privacy boundary** — apply output masking or minimization before returning information across a trust boundary.

## Total budgets, not per-step resets

If one logical read needs several internal operations, a fresh full timeout or output allowance for every step can multiply the caller's effective authority.

Prefer one overall budget. Each sub-operation receives only the remaining allowance.

## Avoid hidden side effects

When the purpose is observation, disable optional behaviors that can mutate state, prompt for credentials, fetch remote objects, acquire avoidable locks, run hooks, or consult unrelated global configuration.

If such behavior cannot be disabled or proven absent, the capability is not safely read-only merely because its documented verb sounds observational.

## Parse defensively

Structured command output is still untrusted input.

Reject:

- truncated records;
- unknown status/type codes;
- unsafe or ambiguous path forms;
- malformed encodings;
- records that require a companion field but do not contain it.

Do not guess what malformed output "probably" meant.

## Concurrency invariant

Repeated or parallel reads should not change the observed resource merely because they were performed. Where practical, verify that read-only operations leave relevant mutation-sensitive state unchanged.

## Completion test

Before calling a read capability bounded, verify that it has an exact target, a narrow operation set, containment, finite input/output/time budgets, minimized environment, deterministic failure behavior, and no required mutation or hidden remote work.

If any of those properties is unknown, describe the capability as unverified rather than "safe because read-only."
