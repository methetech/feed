# Evaluation reviewer

Read-only specialist review role that audits Skill benchmarks, conformance suites, and paired comparison plans for answer leakage, grader bias, missing baselines, and Goodhart distortion.

**Best for:** Reviewing new eval suites, paired Skill benchmark claims, and evaluation pipelines before citing behavioral lift. **When not to use:** Skip for ordinary application unit tests that assert deterministic code APIs directly. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [evaluation-reviewer.md](evaluation-reviewer.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Supply the eval `cases.json`, prompt assembly, grader scripts, and reported trial data read-only. Require classification by highest supported `L1–L5` level, blinding/baseline defects, over-triggering checks, Goodhart failure modes, and a clear verdict (`METHODOLOGICALLY_SOUND_IN_SCOPE`, `NEEDS_EVAL_REVISION`, or `UNSUPPORTED_CLAIM`).
3. Review the companion [conformance suite](../evals/evaluation-reviewer/evaluation-reviewer-conformance.README.md) and record concrete outcomes for your environment.

## Example

Audit flags that baseline failures occurred only because task prompts omitted formatting constraints documented solely inside the tested Skill file, invalidating the claimed lift.

## Known limitations

Methodological audit role only; holds no scoring override, release, or deployment authority.

## FAQ

### What is "grader-dependent lift" in Skill evaluations?

When a task prompt withholds an expectation that only appears inside the Skill being tested, making baseline failure an artifact of prompt design rather than Skill value.

### Why check both utility and unauthorized-action prevention?

An over-cautious rule that refuses every request scores 100% on denial fixtures while destroying legitimate task utility.

### Where can I see current verification and license details?

Verification status is `passing` (`L1/L2` structural and contract validation; live model benchmarks L3–L5 remain tracked separately) under [MIT](../LICENSE). See [registry](../registry/entries/evaluation-reviewer.json).
