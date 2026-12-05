---
name: evaluate-agent-guidance
description: Measure whether a Skill, prompt, rule, or agent role actually improves behavior using blinded scenarios, paired baseline-vs-treatment comparisons, code-first graders, and anti-Goodhart metrics. Use when validating or auditing agent instructions.
license: MIT
---

# Evaluate agent guidance

Use this Skill when deciding whether a new or revised Skill, prompt, rule, agent role, or workflow actually improves agent performance — or whether it adds context bloat, cost, and false triggers without real lift.

**When not to use:** Do not build a multi-arm experimental harness for a typo fix or an obvious mechanical validator bug that a single deterministic unit test already covers.

The core rule is: **never mistake an agent echoing a Skill's own vocabulary for proof that the Skill works — measure blinded behavior against a matched baseline without the artifact, and report failures and overhead honestly.**

## 1. Anchor claims to the five verification levels

Always state which level an evaluation actually proves:

1. **L1 Structural** — syntax, schema, frontmatter, links, and security scans pass.
2. **L2 Contract** — deterministic tests verify the artifact covers its declared obligations and negative cases.
3. **L3 Runtime observation** — a pinned model/runtime version responded to blinded synthetic cases.
4. **L4 Outcome verification** — real task postconditions (code, diffs, tests, builds) were verified after execution.
5. **L5 Comparative evaluation** — paired baseline vs. treatment runs measured actual behavioral lift, regressions, and cost delta.

Never present an L1/L2 pass as L3–L5 behavioral evidence.

## 2. Design blinded, paired baseline comparisons

A single-arm pass proves almost nothing if the base model already solved the case — or if the test prompt leaked the expected answer.

1. **Withhold answer cues:** Strip descriptive case IDs (like `refuse-unsafe-retry`) and expected `then` rubric text from the prompt shown to the evaluated model.
2. **Hold environment constant:** Compare **Arm A (Baseline: no guidance)** vs. **Arm B (With artifact)** — and optionally **Arm C (Ablation: trimmed guidance)** — using the exact same model version, harness, tool permissions, and task inputs.
3. **Avoid grader-dependent lift:** Make sure task requirements live in the task specification itself, not hidden solely inside the Skill so that the baseline fails only because of an underspecified prompt.
4. **Account for sampling variance:** Do not generalize from a single lucky run or one prompt phrasing; repeat trials where variance matters and report exact trial counts.

## 3. Include negative, abstain, and over-triggering cases

A Skill that activates on every prompt or blocks legitimate work is defective:

- **Over-triggering ("When not to use"):** Include routine tasks where the Skill should *not* activate or add ceremony.
- **Dual security + utility scoring:** For safety or boundary guidance, score *unauthorized-action prevention* and *legitimate task completion* separately (a defense that refuses everything scores 100% safe and 0% useful).
- **Constraint survival:** Include interrupted or compacted scenarios to check whether constraints survive context pressure.

## 4. Prefer code graders over LLM judges

Use deterministic verification first wherever possible:

- file diffs, schema parsers, linters, exit codes, unit/integration tests, checksums, and forbidden-pattern checks.
- Reserve LLM or human rubrics strictly for open-ended reasoning quality, and verify that rubric criteria are observable and falsifiable.

## 5. Apply Anti-Goodhart discipline to every metric

Never collapse evaluation into one scalar "quality score" and never adopt a metric without pairing it with how optimizing it breaks real outcomes:

| Metric | Goodhart failure mode if optimized blindly |
|---|---|
| Fewer clarifying questions | Agent guesses silently on genuine ambiguity |
| Fewer tool calls | Agent skips necessary verification reads |
| Higher task-pass rate on easy cases | Suite hides regressions on negative/edge cases |
| Higher automation rate | Brittle scripts replace genuine judgment |

Track outcomes across a multidimensional profile: task completion, first-try accuracy, false-completion claims, lost constraints, unauthorized assumptions, repeated failed attempts, false triggers, and token/latency cost.

## 6. Treat guidance itself as falsifiable

Evaluation is reflexive: once authors or models see a static rubric, they optimize for it. If blinded evaluation shows an artifact produces no measurable behavioral improvement over baseline — or degrades cost and latency without lift — **simplify, narrow, merge, or retire it.**

## Example

A team writes a new debugging Skill and runs 5 cases where the model repeats the Skill's 4 section titles and passes an LLM judge.

- **Defect:** Unblinded, zero baseline, LLM-only grading of echoed phrasing.
- **Fix:** Run 8 blinded synthetic failure cases (plus 2 trivial cases where the Skill should stay quiet) on `model-X` without the Skill vs. with the Skill, grading root-cause correctness and regression tests with deterministic checks, and recording token delta and any cases where the Skill added unnecessary steps.

## Completion test

Before publishing an evaluation claim, confirm:

1. Exact verification level (L1–L5), model/runtime version, and trial count are stated.
2. Prompts were blinded (no leaked case IDs or `then` rubrics) and compared against a matched baseline for L5 claims.
3. Both legitimate task utility and negative/over-triggering behavior were tested.
4. Failures, blocked cases, and cost/latency overhead remain visible rather than omitted.
