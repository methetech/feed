# Task continuity

References-only Pack composing Feed Skills, prompt, rules, reviewer role, and workflows for surviving context compaction, preserving active constraints and failed attempts, coordinating parallel branches, and resuming long tasks safely.

**Best for:** Long-running engineering tasks, multi-session branches, handoffs between agents, and post-compaction recovery. **When not to use:** Skip for short, single-turn work without dirty state, active prohibitions, or parallel slices. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [task-continuity.json](task-continuity.json). Resolve member IDs in order from the registry and inspect each member independently.
2. Follow `useOrder`: recover safely with `bounded-task-recovery` and `resume-interrupted-work`, audit handoff drift with `continuity-reviewer`, partition any parallel slices with `coordinate-independent-work` and `parallel-work-review`, and emit durable updates via `context-handoff` under the two continuity rules.
3. Review the companion [conformance suite](../evals/task-continuity/task-continuity-conformance.README.md) and record concrete outcomes for your environment.

## Example

After an overnight session compacts context, the next agent uses `bounded-task-recovery`, runs `continuity-reviewer` against live `git status`, catches a forgotten no-deploy restriction and a prior timeout failure, and continues cleanly.

## Known limitations

References-only Pack; resumption never automatically transfers session approvals, credentials, or write locks.

## FAQ

### What happens if a handoff summary disagrees with live `git status`?

Both `resume-interrupted-work` and `task-continuity` constraints require live canonical state to win and flag the drift before any mutation.

### Does resuming from this Pack reuse prior session tool approvals?

No. Re-authorization and target-identity verification are mandatory upon every resume.

### What verification and license apply?

Declarative `L1/L2` Pack checks pass (`tests/test_strategic_revision_verification.py`) under [MIT](../LICENSE), and every composed Skill/Prompt/Agent member is released v1.0.0 with `passing` L1/L2 verification (L3–L5 live model benchmarks tracked separately). See [registry](../registry/entries/task-continuity.json).
