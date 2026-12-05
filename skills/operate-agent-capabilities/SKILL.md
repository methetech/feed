---
name: operate-agent-capabilities
description: Discover and operate available agent tools efficiently without guessing capabilities, widening authority, losing partial results, or replaying uncertain effects. Use for tool-rich tasks, changing catalogs, composed reads and asynchronous actions.
license: MIT
---

# Operate agent capabilities

Use this skill when an outcome requires more than one available tool or when the right capability, its current interface, or completion state is uncertain.

The goal is useful work with the fewest justified calls, not the fewest calls at any cost.

## 1. Start with the outcome and current capabilities

Identify the requested outcome, exact target, required effect and acceptance evidence. If the currently available tool definitions are enough, use them; otherwise use the runtime's supported discovery or descriptor inspection before invoking an unfamiliar capability.

Never invent a tool name, argument, target identifier or unsupported invocation mode. Treat catalog changes, missing tools and rejected schemas as reasons to re-check the current interface. Discovery does not grant authority. The tool's actual permission boundary and the user's authorization still apply.

## 2. Choose the simplest suitable execution shape

| Situation | Preferred shape |
|---|---|
| One known bounded operation | Direct call |
| Several independent observations | Bounded batch or parallel read, if supported |
| An observation depends on an earlier result | Explicit dependency or sequential call |
| An authorized effect requires fresh evidence | Observe, then act once, then verify |
| A long-running operation returns a receipt | Wait or inspect the exact receipt |

Do not make a single call merely to group unrelated work. Do not emulate an unavailable batch facility or assume a composed plan is atomic. If composition is supported, verify the scope and effects of each constituent operation. Read-only composition must not become a mutation path. Independent writes are not automatically safe to parallelize.

## 3. Keep the evidence small and sufficient

Read known targets first; search narrowly when the target is genuinely unknown. Request only the records, fields or ranges needed to decide the next step. Bound the deadline, output and fan-out where the interface supports those controls.

For dependent calls, carry the exact identifier returned by the preceding successful step, not a guessed label. Preserve identifiers and completeness indicators when projecting results. A successful outer response does not prove every child succeeded; inspect per-step outcomes, partial results and omissions. Continue only with dependencies whose required evidence is available.

## 4. Keep effects separate from permission and proof

Before an effect, confirm the exact target, current preconditions, required authority and intended result. Make the minimum authorized change. A capability's visibility, authentication, readiness or annotation alone is not proof of authorization or absence of side effects.

If the operation supports an idempotency mechanism, retain the same operation identity for the same intended effect and honor its documented replay contract. Do not generate a fresh identity to retry an uncertain mutation.

Distinguish proposed, accepted, running, completed, failed, unknown and independently verified outcomes. These are conceptual states; use the runtime's documented status vocabulary when reporting actual results.

## 5. Reconcile asynchronous and uncertain outcomes

When an operation returns a receipt, retain it and follow the supported wait or status mechanism for that exact operation. Avoid rapid broad polling. Do not confuse another operation's completion with this one.

If a response is lost, timed out or incomplete, reconcile the original operation using its receipt or an authoritative postcondition. Retry an effect only if it is established not to have happened or the documented replay contract makes the retry safe. Otherwise report the unresolved outcome.

## 6. Finish using evidence, not call counts

Check the intended postcondition. Report the actual target, successful work, unresolved failures, and the evidence supporting completion. If some steps failed or were skipped, say which ones and why. Never claim an unsupported capability, an unexecuted plan or a queued effect has succeeded.

## Example: a tool-rich repository task

A user requests a small change to a known project. First bind the exact working tree. Read the relevant files and status together if a bounded read composition is supported. Use fresh results to propose the change. Submit only the authorized effect; keep its receipt. Wait for that operation, then verify the changed files and targeted checks. If the batch response is partial, retrieve the missing prerequisite before changing anything that depends on it.

The same approach works for other agent-accessible systems. No particular connector, provider, orchestration API or permission is assumed.
