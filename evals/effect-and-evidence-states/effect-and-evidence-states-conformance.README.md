# Effect and evidence states conformance

Public conformance cases that keep request, acceptance, queueing, execution, terminal outcome, uncertainty, freshness, authority, and independent verification distinct.

This suite contains **10 synthetic cases** for [Effect and evidence states](../../policies/effect-and-evidence-states.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Effect and evidence states artifact](../../policies/effect-and-evidence-states.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind effect-and-evidence-states` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired effect-and-evidence-states`.

## Cases

- `request-is-not-acceptance`
- `queue-receipt-is-not-execution-proof`
- `executor-success-is-not-independent-verification`
- `timeout-can-produce-unknown`
- `stale-evidence-cannot-verify-newer-state`
- `verification-binds-target-and-postcondition`
- `availability-is-not-authority`
- `presentation-does-not-create-permission`
- `superseded-success-needs-fresh-reconciliation`
- `failure-and-unknown-remain-distinct`

## Example case

- **Given:** A caller has submitted a valid effect request.
- **When:** No responsible executor has accepted the request yet.
- **Expected:** The state remains requested rather than accepted, queued, running, succeeded or verified.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Effect and evidence states. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No — passing cases alone never grants automatic release. This conformance suite is explicitly included in the [release catalog](../../registry/catalog.json) alongside its verified declarative contract; inspect the [registry record](../../registry/entries/effect-and-evidence-states-conformance.json) for exact scope.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
