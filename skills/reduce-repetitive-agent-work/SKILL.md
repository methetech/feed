---
name: reduce-repetitive-agent-work
description: Identify repetitive, deterministic agent work that should graduate into verifiable scripts, schemas, or checks — while keeping open-ended judgment flexible, eliminating ritual busywork, and retiring brittle rules. Use when an agent repeats manual edits, multi-turn status loops, or mechanical checks.
license: MIT
---

# Reduce repetitive agent work

Use this Skill when an agent is repeating the same deterministic edits, checks, transformations, or verification rituals across files or sessions — or when guidance overhead is slowing work down without improving results.

**When not to use:** Do not build a custom script or rigid automation for a genuine one-off task, an exploratory prototype whose shape is still changing, or a judgment-heavy decision where automating prematurely would hide uncertainty.

The core principle is: **measure efficiency by verified progress per unit of inference and coordination — compile stable mechanical work downward into deterministic code, and keep open judgment flexible.**

## 1. Separate mechanical work from irreducible judgment

Repetition alone does not justify automation. Move a task from repeated natural-language prompting to a deterministic script, linter, schema check, or build step only when **all five** hold:

1. **Recurrence:** The operation happens repeatedly across files, PRs, or releases.
2. **Observable inputs:** Required inputs and preconditions are explicit and machine-readable.
3. **Low outcome variance:** Two competent engineers would expect the exact same output.
4. **Known failure modes:** Edge cases and invalid states can be rejected fail-closed.
5. **Stable boundary:** The rule is not changing every week.

Keep tasks involving value trade-offs, novel architecture, ambiguous user intent, or shifting product criteria as flexible human/agent judgment.

## 2. Eliminate ritual waste and micro-turns

Before adding any new tool or script, remove needless agent ceremony:

- **Skip broad reconnaissance** on routine, determinate local edits where target files are already known.
- **Batch independent bounded reads** instead of issuing sequential single-file reads.
- **Avoid status-only micro-turns:** Complete the largest coherent verified slice per turn rather than splitting one small task into unnecessary narration hops.
- **Stop ritual loops:** Do not run full repository test suites by reflex when a focused test proves the change, do not generate forced N-alternatives for a clear fix, and do not re-run already-passing checks without intervening changes.

## 3. Graduate repetitive work safely with shadow verification

When replacing repeated manual agent steps with a deterministic script or check:

1. **Write the smallest readable script** with explicit inputs, dry-run or `--check` mode, deterministic output, and fail-closed error handling.
2. **Shadow-verify first:** Run the script alongside existing review or manual output on representative cases and compare diffs to expose edge cases before trusting it.
3. **Verify real output:** Inspect the resulting diff and run targeted assertions — a script exiting `0` only proves the script did not crash, not that the transformation was semantically right.
4. **Keep authority unchanged:** Graduating an advisory habit into an executable script must **never** widen filesystem, network, credential, or commit permissions.

## 4. Treat rule softening and retirement as upgrades

Deterministic scripts and static rules decay as codebases and models evolve. Monitor for signs of automation rot:

- rising exception/bypass counts;
- false positives that force developers to work around the check;
- stale scripts duplicating newer native platform or linter capabilities.

When a rigid rule becomes brittle or starts distorting real outcomes, **softening it back to flexible judgment or deleting it** is an engineering upgrade, not a regression.

## Example

An agent needs to add a required license header and update a JSON field across 40 configuration files.

- **Wasteful approach:** Manually edit 40 files across 15 turns, risking skipped files, formatting drift, and context exhaustion.
- **Disciplined approach:** Write a small deterministic transformation script with `--dry-run` / `--check`, run it on a sample, inspect the unified diff across all 40 files, run the schema validator once, and delete the one-off script if it has no recurring use — or keep and test it if the operation recurs every release.

## Completion test

Before finalizing an automation or workflow simplification, verify:

1. The automated slice is genuinely deterministic and recurring (or large enough to justify a one-off script).
2. Output was verified on actual files/cases, including negative or malformed inputs.
3. No hidden permissions, unrequested refactors, or brittle over-generalizations were introduced.
4. Any temporary one-off helper is either cleanly removed or properly documented and tested if retained.
