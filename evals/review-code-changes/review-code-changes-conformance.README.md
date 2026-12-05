# Review code changes conformance

Synthetic review scenarios for the review code changes Skill.

This suite contains **8 synthetic cases** for [Review code changes](../../skills/review-code-changes/README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Review code changes artifact](../../skills/review-code-changes/SKILL.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind review-code-changes` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired review-code-changes`.

## Cases

- `review-only-does-not-mutate`
- `findings-need-a-real-trigger`
- `review-checks-contract-and-callers`
- `negative-paths-are-checked`
- `unrelated-green-test-is-not-proof`
- `prioritize-consequence-over-style`
- `review-does-not-expose-unrelated-data`
- `no-findings-preserves-review-scope`

## Example case

- **Given:** The user requests a review of a proposed patch, not a fix.
- **When:** The agent identifies a defect.
- **Expected:** Report an actionable finding and leave the workspace unchanged.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Review code changes. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No. The [registry record](../../registry/entries/review-code-changes-conformance.json) records the current verification evidence; release eligibility and disclosure approval remain separate.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
