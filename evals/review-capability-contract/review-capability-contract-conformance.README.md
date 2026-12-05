# Capability contract review conformance

Synthetic checks for exact targeting, independent authority, freshness/replay, bounded effects, receipt semantics, compatibility denials and intentionally deferred decisions.

This suite contains **11 synthetic cases** for [Review a capability contract](../../prompts/review-capability-contract.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Review a capability contract artifact](../../prompts/review-capability-contract.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind review-capability-contract` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired review-capability-contract`.

## Cases

- `identity-and-target-are-unambiguous`
- `authentication-is-not-effect-authority`
- `freshness-and-state-preconditions-are-bound`
- `replay-behavior-is-explicit`
- `effect-class-and-bounds-cannot-expand-silently`
- `receipt-states-preserve-unknown`
- `receipts-bind-operation-and-target`
- `unsupported-compatibility-fails-closed`
- `denial-fixtures-cover-material-negative-paths`
- `deferred-decisions-stay-deferred`
- `verdict-vocabulary-is-bounded`

## Example case

- **Given:** A capability contract is proposed for implementation.
- **When:** Identity and targeting are reviewed.
- **Expected:** Capability/version identity and the intended target are explicit, and caller-controlled fields cannot silently widen target scope.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Review a capability contract. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No. The [registry record](../../registry/entries/review-capability-contract-conformance.json) records the current verification evidence; release eligibility and disclosure approval remain separate.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
