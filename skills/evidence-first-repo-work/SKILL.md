---
name: evidence-first-repo-work
description: Inspect and change a software repository without guessing, losing uncommitted work, or confusing a queued action with a verified result.
license: MIT
---

# Evidence-first repository work

Use this skill when a task depends on the real state of a repository rather than a pasted snippet or an assumed clean checkout.

The core rule is simple: **observe the exact target, make the smallest justified change, and require fresh evidence before claiming the effect happened.**

## 1. Bind the target before reasoning about it

Identify the repository and working tree you are actually inspecting. Record the branch or revision when available and include uncommitted changes in the task context.

Do not silently substitute a similarly named checkout, a stale clone, a different branch, or a clean remote view for the live working tree.

Stop and resolve identity first when the target is ambiguous.

## 2. Read before searching

When likely files are already known, read them together first. Use repository search when the relevant location is unknown or when a symbol, route, phrase, or behavior must be discovered.

Prefer this order:

1. exact target and current working-tree state;
2. known files that define the behavior;
3. current diff for affected files;
4. bounded search for missing context;
5. broader discovery only when the earlier evidence is insufficient.

Never infer unseen file content from filenames or neighboring code.

## 3. Preserve partial-read evidence

A partial read is not the same as a failed read. If some files are unavailable, ignored, unsupported, too large, or outside the allowed scope, keep the successful evidence and report what was skipped and why.

Do not silently turn missing evidence into a confident conclusion.

## 4. Separate observation, proposal, effect, and proof

Keep these states distinct:

- **observed** — current state was read;
- **proposed** — a change or action was prepared;
- **accepted/queued** — another system accepted the request;
- **executed/applied** — the effect was reported as performed;
- **verified** — fresh post-effect evidence confirms the intended result.

Never report `queued` as `applied`, `accepted` as `succeeded`, or a plan as an effect.

## 5. Make the smallest reviewable change

Prefer a narrow patch with a clear purpose over a broad rewrite. Preserve unrelated dirty work. Refresh the source if the file changed after you read it.

For every change, state:

- target paths;
- intended behavior;
- important assumptions;
- verification required after the effect.

## 6. Verify with explicit commands or checks

Describe verification as data rather than an opaque shell recipe when the environment supports it. A useful check records:

- a short title;
- executable plus argument vector;
- working directory;
- purpose;
- expected healthy result;
- timeout or other bound when relevant;
- whether network access or file mutation is expected.

Prefer read-only checks before mutating checks.

## 7. Reconcile uncertain outcomes

Timeout, disconnect, stale output, or a lost response can leave an action outcome unknown. Unknown is a real state.

Do not blindly retry a potentially mutating action. First inspect durable receipts, current state, or another authoritative postcondition. Retry only when the original effect is known not to have happened or when the operation is explicitly safe to replay.

## 8. Handoff visible state, not hidden reasoning

When work continues in another session, preserve a compact semantic checkpoint:

- current goal;
- user constraints;
- decisions and rejected alternatives that matter;
- assumptions;
- open questions;
- current plan;
- latest evidence/checkpoint;
- exact next action.

Do not require private chain-of-thought for continuity.

## Completion test

Before saying a repository task is complete, answer all four:

1. Did I inspect the intended live working tree, including relevant uncommitted changes?
2. Did I preserve unrelated work and avoid guessing about unread content?
3. Did the requested effect actually occur, rather than merely being queued or proposed?
4. Do I have fresh evidence that the resulting state satisfies the task?

If any answer is no or unknown, describe that state precisely instead of declaring completion.
