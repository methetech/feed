# Verification plan conformance

Synthetic checks for minimal bounded verification plans, explicit execution shape, negative coverage, honest evidence states and safe retry handling.

This suite contains **10 synthetic cases** for [Verification plan](../../prompts/verification-plan.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Verification plan artifact](../../prompts/verification-plan.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind verification-plan` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired verification-plan`.

## Cases

- `plan-is-minimal-for-the-intended-proof`
- `checks-declare-complete-execution-shape`
- `argv-is-preferred-over-opaque-shell`
- `repository-dependent-check-has-explicit-cwd`
- `read-only-deterministic-evidence-comes-first`
- `negative-check-covers-fail-closed-contracts`
- `focused-check-beats-unnecessary-broad-suite`
- `queued-check-is-not-reported-as-passing`
- `unknown-effect-is-reconciled-before-mutating-retry`
- `example-command-is-not-execution-authority`

## Example case

- **Given:** A proposed change has a focused observable postcondition.
- **When:** A verification plan is produced.
- **Expected:** The plan uses the smallest set of checks that can prove the intended behavior without broadening authority unnecessarily.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Verification plan. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No. The [registry record](../../registry/entries/verification-plan-conformance.json) records the current verification evidence; release eligibility and disclosure approval remain separate.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
