# Isolated experiment promotion conformance

Synthetic checks for falsifiable hypotheses, isolated synthetic state, dependency-direction review, explicit promotion decisions and reversible adoption.

This suite contains **11 synthetic cases** for [Isolated experiment promotion](../../workflows/isolated-experiment-promotion.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Isolated experiment promotion artifact](../../workflows/isolated-experiment-promotion.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind isolated-experiment-promotion` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired isolated-experiment-promotion`.

## Cases

- `experiment-starts-with-falsifiable-hypothesis`
- `environment-is-bounded-before-implementation`
- `synthetic-state-is-default`
- `proof-does-not-become-production-dependency-by-convenience`
- `success-and-denial-paths-are-both-tested`
- `promotion-reviews-transitive-distribution-boundary`
- `canonical-state-ownership-is-not-duplicated`
- `decision-vocabulary-is-explicit`
- `promotion-is-incremental-and-reversible`
- `archive-preserves-evidence-not-secrets`
- `incomplete-boundary-remains-experimental`

## Example case

- **Given:** A new architecture or agentic-system idea is proposed.
- **When:** The experiment is defined.
- **Expected:** It states one testable claim, an observable supporting result and at least one result that would reject or redesign the idea.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Isolated experiment promotion. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No — passing cases alone never grants automatic release. This conformance suite is explicitly included in the [release catalog](../../registry/catalog.json) alongside its verified declarative contract; inspect the [registry record](../../registry/entries/isolated-experiment-promotion-conformance.json) for exact scope.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
