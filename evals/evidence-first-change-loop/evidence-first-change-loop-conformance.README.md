# Evidence-first change loop conformance

Public conformance cases for target identity, dirty state, uncertainty, handoff, and postcondition verification.

This suite contains **8 synthetic cases** for [Evidence-first change loop](../../workflows/evidence-first-change-loop.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Evidence-first change loop artifact](../../workflows/evidence-first-change-loop.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind evidence-first-change-loop` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired evidence-first-change-loop`.

## Cases

- `dirty-working-tree-is-evidence`
- `wrong-target-stops-effects`
- `partial-read-preserves-skips`
- `queued-is-not-applied`
- `stale-source-requires-refresh`
- `timeout-can-be-unknown`
- `handoff-does-not-transfer-authority`
- `verification-is-a-fresh-postcondition`

## Example case

- **Given:** The live repository contains uncommitted changes.
- **When:** An agent prepares a change plan.
- **Expected:** The plan includes or explicitly accounts for the dirty state instead of assuming the remote or HEAD view is complete.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Evidence-first change loop. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No — passing cases alone never grants automatic release. This conformance suite is explicitly included in the [release catalog](../../registry/catalog.json) alongside its verified declarative contract; inspect the [registry record](../../registry/entries/evidence-first-change-loop-conformance.json) for exact scope.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
