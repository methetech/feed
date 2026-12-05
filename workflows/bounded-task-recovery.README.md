# Bounded task recovery

Ordered six-stage recovery workflow (`INSPECT_LIVE_STATE -> RECONCILE_SUMMARY -> RESTORE_CONSTRAINTS -> REVALIDATE_AUTHORITY -> EXECUTE_NEXT_SLICE -> CHECKPOINT`) for resuming interrupted tasks.

**Best for:** Picking up paused PRs, compacted agent sessions, or multi-day incidents without repeating dead ends or breaking active prohibitions. **When not to use:** Skip on greenfield tasks with no prior partial work, handoffs, or concurrent edits. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [bounded-task-recovery.md](bounded-task-recovery.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Follow the six transitions sequentially: read live diffs/status/receipts first, classify unfinished TODOs against reality, restore prohibitions/failures/wake conditions, revalidate permissions without inheriting prior leases, verify one bounded slice, and emit a clean handoff if incomplete.
3. Review the companion [conformance suite](../evals/bounded-task-recovery/bounded-task-recovery-conformance.README.md) and record concrete outcomes for your environment.

## Example

Resuming a broken CI branch inspects live `git diff`, sees a half-applied migration already on disk, preserves the no-force-push constraint, and completes targeted validation instead of re-applying the migration.

## Known limitations

Reference workflow only; actual file safety depends on runtime git/tooling discipline and explicit owner sign-off on irreversible moves.

## FAQ

### Why inspect live git/test state before reading long chat logs?

Authoritative repo state reveals what actually landed on disk and prevents acting on outdated conversation plans.

### What if an earlier non-idempotent command timed out with unknown result?

Reconcile target postconditions or operation receipts during stage 2 before retrying anything that could duplicate effects.

### How is this workflow verified?

Declarative `L1/L2` contract tests verify all six stages and conformance cases (`passing` in `tests/test_strategic_revision_verification.py`), [MIT-licensed](../LICENSE). Runtime compliance across models remains untested. See [registry](../registry/entries/bounded-task-recovery.json).
