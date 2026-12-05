# Paired skill evaluation

Six-stage comparative workflow (`FREEZE_CANDIDATE -> PREPARE_BLIND_CASES -> RUN_BASELINE -> RUN_TREATMENT -> GRADE_AND_COMPARE -> DECIDE`) for measuring real guidance lift.

**Best for:** Validating whether a new or updated Skill, prompt, or rule genuinely beats matched no-guidance baselines. **When not to use:** Unnecessary for pure structural schema/link tests or obvious formatting fixes covered by unit tests. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [paired-skill-evaluation.md](paired-skill-evaluation.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Freeze candidate behavioral source hashes (`eval_review.py`); generate blinded prompts without case IDs or `then` cues (`--blind`); run matched Baseline vs. With-Artifact arms in isolated sessions on the same model/harness; grade code checks first; log results (`--prepare-paired`); and keep, narrow, or retire honestly.
3. Review the companion [conformance suite](../evals/paired-skill-evaluation/paired-skill-evaluation-conformance.README.md) and record concrete outcomes for your environment.

## Example

Running an 8-case blinded comparison of a debugging Skill across matched isolated sandboxes exposes whether root-cause accuracy actually improves or only increases token count.

## Known limitations

Methodology procedure only; statistical power, model API execution, and grading discipline depend on the evaluator executing the trials.

## FAQ

### Why exclude presentation READMEs when freezing Skill behavioral hashes?

So improving human documentation examples does not falsely invalidate already-observed model behavioral results on unchanged `SKILL.md` / scripts.

### What makes a Skill ready for retirement instead of endless patching?

Repeated neutral or negative paired trials over matched baselines, or rising over-triggering cost that outweighs rare gains.

### What is the verification status?

Declarative `L1/L2` contract verification is `passing` (`tests/test_strategic_revision_verification.py`), under [MIT](../LICENSE). See [registry](../registry/entries/paired-skill-evaluation.json).
