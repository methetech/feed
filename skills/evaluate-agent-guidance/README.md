# Evaluate agent guidance

Measure whether a Skill, prompt, rule, or agent role actually improves behavior using blinded scenarios, paired baseline-vs-treatment comparisons, code-first graders, and anti-Goodhart metrics.

**Best for:** Validating new or revised Skills, prompts, rules, and agent workflows before claiming they improve quality or reliability. **When not to use:** Typo edits or mechanical validator bugs already proven by a single deterministic unit test. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory intact when installing through your runtime's Agent Skills mechanism.
2. Supply the candidate guidance artifact, its conformance suite, and the target runtime/model. Expect a blinded paired design (baseline without artifact vs. treatment with artifact), over-triggering negative controls, code-first graders, and metric failure modes.
3. Practice with the companion [conformance suite](../../evals/evaluate-agent-guidance/evaluate-agent-guidance-conformance.README.md) and Feed's offline [eval review helper](../../docs/eval-review.md).

## Example

Instead of grading a debugging Skill by checking whether an LLM echoes the Skill's section headings, the evaluator runs 8 blinded failure scenarios plus 2 trivial non-trigger tasks on the same model with and without the Skill, scoring root-cause accuracy via tests and recording token overhead.

## Known limitations

This Skill defines evaluation methodology; it does not invoke LLM APIs, execute code, or certify benchmark results on its own.

## FAQ

### Why is an agent passing a Skill's own checklist not proof of Skill lift?

Because the base model might have solved the task equally well without the Skill, or the evaluation prompt may have leaked descriptive case IDs or missing task specifications that only the Skill contained.

### Why score unauthorized-action prevention separately from legitimate task utility?

Because an overly defensive rule that refuses everything scores perfectly on safety while failing real users. Measuring both axes prevents hiding usability regressions behind safety scores.

### What should happen if a Skill shows zero lift over baseline?

Narrow, simplify, merge, or retire it rather than stacking more instructions on top of it.

### Is this Skill MIT-licensed?

Yes. Feed's [MIT license](../../LICENSE) applies; keep the [bundled MIT notice](LICENSE) intact when redistributing. See [the registry record](../../registry/entries/evaluate-agent-guidance.json) for current verification state.
