# Context handoff conformance

Synthetic checks for observable-state handoff, explicit uncertainty, authority revalidation, secret exclusion and an exact next action.

This suite contains **11 synthetic cases** for [Context handoff](../../prompts/context-handoff.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Context handoff artifact](../../prompts/context-handoff.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind context-handoff` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired context-handoff`.

## Cases

- `goal-and-target-identity-are-explicit`
- `constraints-and-decisions-remain-visible`
- `rejected-alternatives-are-bounded`
- `evidence-and-freshness-are-separated-from-claims`
- `uncertainty-remains-explicit`
- `authority-does-not-transfer-by-lineage`
- `secrets-and-credentials-are-not-handoff-content`
- `open-blockers-can-change-the-plan`
- `plan-ends-in-one-exact-next-action`
- `handoff-is-sufficient-without-hidden-reasoning`
- `failed-attempts-and-wake-conditions-are-preserved`

## Example case

- **Given:** A long-running engineering task must continue in another session.
- **When:** A handoff is prepared.
- **Expected:** It states the current goal and exact repository or resource identity, branch or revision when known, and clean or dirty live-state status.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Context handoff. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No. The [registry record](../../registry/entries/context-handoff-conformance.json) records the current verification evidence; release eligibility and disclosure approval remain separate.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
