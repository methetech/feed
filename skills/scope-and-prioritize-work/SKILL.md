---
name: scope-and-prioritize-work
description: Right-size engineering work to the user's real goal by calibrating exploration, verification, and reversibility while preventing scope creep, ritual busywork, and sunk-cost drift. Use when starting ambiguous, multi-part, or open-ended tasks.
license: MIT
---

# Scope and prioritize work

Use this Skill before starting work whose scope, priority, or level of effort is unclear — or whenever a task begins expanding beyond the original request.

**When not to use:** Do not invoke heavy scoping ceremony on a single, crystal-clear, low-risk local edit (such as fixing a typo or a pinned unit test); inspect the relevant file and make the fix directly.

The core rule is: **match effort to uncertainty and blast radius; stop at demonstrated acceptance or an honest blocker rather than performing ritual diligence.**

## 1. Audit the problem frame first

A request often embeds assumptions about the cause or the right intervention. Before expanding work:

1. State the concrete user outcome in one sentence.
2. Separate **hard constraints** (security, API contracts, data safety, explicit user prohibitions) from **negotiable preferences**.
3. Keep **"no change needed"**, **"wait for missing evidence"**, **"delete complexity"**, and **"wrong problem"** as valid first-class outcomes.

## 2. Route work by task archetype

Do not apply one heavy workflow to every task. Calibrate exploration depth, verification rigor, and autonomy independently:

| Task archetype | Right-sized execution shape |
|---|---|
| Clear, reversible local edit | Narrow read → minimal edit → focused check. Skip broad reconnaissance. |
| Deterministic high-impact change | Narrow read, but escalate preconditions, rollback plan, and verification depth. |
| Consequential uncertainty | Compare distinct solution families (including keeping the current approach) and identify the observation that flips the decision. |
| Open design / architecture | Diverge on real structural or workflow alternatives, not cosmetic reskins. |
| Revision or incident | Map both **what changes** and **protected invariants** (prior behavior that must remain intact). |

If the first straightforward, supported solution satisfies the requirements and invariants, use it.

## 3. Classify discovered work by intent distance

When you uncover additional bugs, tech debt, or improvements mid-task, classify each item instead of folding it silently into the current diff:

1. **Direct step** — strictly required to fulfill the request.
2. **Near dependency** — blocks the direct step from working safely.
3. **Adjacent improvement** — useful, but not required for acceptance.
4. **Independent opportunity** — separate concern or unrelated area.

Execute only (1) and authorized (2). Record (3) and (4) concisely as optional follow-ups without touching unrelated files.

## 4. Guard against sunk costs and action bias

- **Sunk-cost immunity:** Past time, drafts, or partially written code never justify continuing an approach that new evidence invalidates. Stopping after falsification is progress.
- **Opportunity & lifecycle cost:** "Useful" is not enough — weigh ongoing maintenance, migration, and downstream burden created for other teams or components.
- **Value of information vs. cost of acting early:** Gather only information that can actually change the decision. When uncertainty is high and irreversible commitments are risky, run a small reversible probe first rather than debating indefinitely or committing blindly.
- **Symptoms as sensors:** Before silencing a minor warning or recurring alert, verify what early-warning signal would be lost.

## 5. Respect reversibility and user sovereignty

- For clear, reversible work within existing authority, make concrete progress instead of asking unnecessary permission questions.
- For irreversible, destructive, or out-of-scope actions (history rewrites, production deploys, deletions, public visibility changes, schema cutovers), stop and ask explicitly.
- Honor legitimate user choices even when conventional; explain material technical tradeoffs with evidence rather than imposing aesthetic vetoes.
- When interrupted with a new question or changed goal, address the new intent before continuing earlier queued steps.

## Example

A user asks to fix a button alignment issue on a checkout page. During inspection, the agent notices an older CSS file uses legacy class names and an unrelated form lacks an optimization.

- **Direct step:** Fix the checkout button alignment and verify desktop + mobile layouts plus existing checkout actions (protected invariants).
- **Out of scope:** Do not rewrite the design system or refactor the unrelated form; note them briefly only if materially relevant.

## Completion test

Before expanding scope or closing a scoped task, verify:

1. Effort and exploration matched the actual uncertainty and blast radius.
2. Protected invariants were preserved alongside the requested change.
3. Out-of-scope discoveries were separated rather than silently mixed into the change.
4. No irreversible or unauthorized action was taken without explicit approval.
