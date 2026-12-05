# Continuity reviewer

Read-only specialist review role that audits handoff packets and compacted session summaries against live workspace state for dropped constraints, false completions, and stale assumptions.

**Best for:** Checking long-running branches and AI handoff packets right after context compaction or before resuming sensitive work. **When not to use:** Unnecessary for fresh, single-session tasks with zero handoff or prior dirty state. **Status:** Source draft, not a supported catalog release.

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `partial` (Level 1–2 structural and contract validation; blinded runtime and paired baseline evaluation pending)

## How to use

1. Open [continuity-reviewer.md](continuity-reviewer.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Provide the handoff packet or compacted summary plus read-only access to live `git status`, diffs, and test/receipt outputs. Expect explicit reconciliation and verdict (`SAFE_TO_RESUME`, `RECONCILE_FIRST`, or `BLOCKED_ON_MISSING_STATE`).
3. Review the companion [conformance suite](../evals/continuity-reviewer/continuity-reviewer-conformance.README.md) and record concrete outcomes for your environment.

## Example

Audit catches that compaction turned "staging tests pending; do not deploy" into "implementation ready for deploy" while live diffs show uncommitted schema edits.

## Known limitations

Inspects continuity integrity read-only; actual branch recovery, file edits, and tool re-authorization remain with the active owner.

## FAQ

### Why not trust a thorough-looking handoff summary on its own?

Live target state can change concurrently, and summaries frequently drop negative prohibitions or failed-command logs even when prose sounds detailed.

### What happens if live workspace state cannot be inspected?

The reviewer stops and returns `BLOCKED_ON_MISSING_STATE` rather than assuming the stale summary matches reality.

### How is it licensed and verified?

Open-source under [MIT](../LICENSE); current verification is `partial` (`L1/L2` contract tests pass, blinded runtime trials pending). See [registry](../registry/entries/continuity-reviewer.json).
