---
name: resume-interrupted-work
description: Safely resume long-running, interrupted, or context-compacted work by verifying live canonical state first, preserving active constraints and failed attempts, and reconciling uncertain outcomes before acting. Use when picking up a handoff, post-compaction session, or paused branch.
license: MIT
---

# Resume interrupted work

Use this Skill when continuing a task after a chat reset, context compaction, session timeout, handoff packet, or multi-day pause.

**When not to use:** Do not run a resumption audit on a brand-new, self-contained task with no prior work, handoff, or dirty workspace state.

The core rule is: **never trust a compressed summary over live canonical state, and never let compaction erase an active constraint or turn an unresolved issue into a completed item.**

## 1. Inspect live canonical state before transcripts

Summaries and compacted chat histories are lossy. Reconstruct reality in this order:

1. **Authoritative live artifacts** — repository status, diffs, branch/HEAD, failing tests, open files, build outputs, durable operation receipts.
2. **Explicit handoff packet / issue state** — recorded goal, constraints, decisions, and blockers.
3. **Prior conversation transcripts** — consult only to resolve a specific remaining ambiguity.

If the live workspace contradicts the handoff summary, trust the live observation and flag the drift explicitly.

## 2. Recover the six continuity essentials

Before taking any mutating step, verify you can answer all six:

1. **Goal:** What exact outcome is still being pursued?
2. **Active constraints & protected invariants:** Which prohibitions, read-only rules, scope boundaries, or prior features must NOT be broken? *(Constraints are dropped far more easily during compaction than feature descriptions.)*
3. **Decisions already made:** Which technical decisions constrain next steps, and what reopen condition would invalidate them?
4. **Completed vs. partial work:** What actually landed and was verified, vs. what was only proposed, queued, or partially applied?
5. **Failed attempts:** Which commands, patches, or hypotheses already failed, and why? Do not blindly repeat them.
6. **Exact next safe action:** What single verifiable step comes first?

## 3. Keep temporal states honest

Do not collapse distinct lifecycle states during resumption:

- **Stale ≠ false** — an older check or observation loses decision authority until refreshed, even if it was accurate earlier.
- **Expired ≠ failed** — a timed-out token, lease, or job requires re-checking or renewal, not assuming the underlying logic is broken.
- **Waiting ≠ abandoned** — every paused item needs an explicit **wake condition** (the specific artifact, merge, approval, or event that unblocks it).
- **Unfinished ≠ execute immediately** — classify leftover TODOs or dirty files as *still valid*, *superseded*, *duplicate*, *blocked*, or *obsolete* before acting on them.

## 4. Reconcile partial state and unknown outcomes

If interruption happened mid-operation (a patch apply, migration, deployment, or remote API call):

1. Check durable receipts or authoritative target postconditions first.
2. Expose exact partial state (which files or steps landed vs. which remain unconverged).
3. Never blindly replay a non-idempotent mutation while its prior outcome is unknown.

## 5. Revalidate authority and honor changed intent

- Prior session approvals, credentials, tool leases, and scope assumptions do **not** transfer automatically across sessions. Confirm current target identity and permissions before performing effects.
- If the user changed direction during or after the pause, adopt the new intent cleanly while preserving reusable evidence — never cling to a superseded plan out of sunk effort.

## Example

A compacted summary says "API integration done; run final deploy." Resuming with this Skill:

1. Live `git status` and test output show the OAuth callback handler was edited, unit tests pass, but the live token-refresh integration test was never run.
2. Handoff notes show a user constraint: "Read-only staging verification only; no production deploy without sign-off."
3. Earlier attempt to run the test suite failed because `NODE_ENV=test` was missing.
4. **Next safe action:** Report the gap between the summary ("done") and live evidence (integration test unrun), respect the no-deploy constraint, and run the targeted integration test with the missing environment variable rather than deploying.

## Completion test

Before acting on resumed work, confirm:

1. Live canonical target state was read directly and reconciled against the summary.
2. Active user constraints and protected invariants are explicitly restored.
3. Prior failed attempts are accounted for so no failing loop repeats.
4. Unknown or partial outcomes were reconciled before any mutating retry.
5. Current authority was verified rather than inherited from the prior session.
