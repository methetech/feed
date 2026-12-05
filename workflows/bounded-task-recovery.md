# Bounded task recovery

**Family:** Workflow
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this workflow to safely resume an interrupted, context-compacted, or handed-off engineering task without losing constraints, repeating failed attempts, or clobbering partial work.

## Flow

```text
INSPECT_LIVE_STATE -> RECONCILE_SUMMARY -> RESTORE_CONSTRAINTS -> REVALIDATE_AUTHORITY -> EXECUTE_NEXT_SLICE -> CHECKPOINT
```

Each transition depends on observable state, not assumed continuity.

## 1. INSPECT_LIVE_STATE

Read authoritative artifacts before reading long chat history:

- exact repository, branch/revision, `git status`, and current diffs;
- recent test outputs, build artifacts, and durable operation receipts;
- any open handoff packet or issue notes.

Stop immediately if target identity is ambiguous.

## 2. RECONCILE_SUMMARY

Compare the compressed summary or handoff against live reality:

- separate what actually landed and passed verification from what was only proposed, queued, or partially applied;
- classify leftover TODOs or dirty files as *still valid*, *superseded*, *duplicate*, *blocked*, or *obsolete*;
- reconcile any unknown outcome of an earlier non-idempotent operation before considering a retry.

## 3. RESTORE_CONSTRAINTS

Explicitly reload constraints that compaction commonly drops:

- user prohibitions, read-only limits, untouched paths, and no-deploy rules;
- protected pre-existing invariants that must not regress;
- prior failed attempts and observed error causes so dead ends are not repeated;
- concrete wake conditions for any waiting or externally blocked item.

## 4. REVALIDATE_AUTHORITY

Confirm that current permissions, tool availability, and user intent still match the plan. Never inherit approvals, leases, or credentials from a previous session. If user intent changed during the pause, narrow or supersede the old plan cleanly.

## 5. EXECUTE_NEXT_SLICE

Perform one concrete, bounded, verifiable step aligned with the current goal and constraints, then verify the actual postcondition.

## 6. CHECKPOINT

If work remains incomplete or context nears limits again, emit a fresh handoff using [context-handoff](../prompts/context-handoff.md) capturing updated evidence, constraints, failures, wake conditions, and one exact next action.

## Stop conditions

Stop and ask the owner rather than improvising when live state contradicts the handoff on an irreversible action, target identity is unresolved, or required permissions are absent.
