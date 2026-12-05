# Failed attempts inform next attempts

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Every failed command, rejected hypothesis, preimage conflict, or inconclusive check is valuable negative knowledge. Preserve and use it so the next step changes causal strategy instead of repeating dead ends.

## Record why an attempt failed before trying again

When an action or hypothesis fails, capture four brief facts before choosing the next step:

1. **What was attempted** (exact target, input, or command shape).
2. **Observed failure signal** (exit code, error message, unexpected diff, or contradiction).
3. **Failure classification** (`connectivity`, `permission`, `conflict`, `schema`, `stale preimage`, or `implementation defect`).
4. **What that rules out** (or which assumption it falsifies).

## Change strategy instead of looping

- **Do not retry unchanged:** Repeating the identical failing step without a changed precondition or new diagnostic signal wastes budget and risks duplicate side effects.
- **Do not evade denials:** If an attempt fails due to a permission boundary, report the blocker rather than routing around it with another tool.
- **Keep negative knowledge across handoffs:** Include failed attempts and disproven hypotheses in continuation handoffs so a fresh session or post-compaction turn does not re-run the same dead path.
- **Drop sunk costs:** If evidence falsifies the current implementation direction, pivot cleanly instead of patching around a broken premise.

## Completion test

Before taking a follow-up attempt after a failure, confirm how the new step differs causally from what already failed and why prior negative evidence supports trying it.
