# Protected source distribution boundary conformance

Synthetic release-audit cases for allowlisted client dependencies, transitive protected code, generated resources, archive containment, and final-artifact evidence.

This suite contains **9 synthetic cases** for [Protected source stays out of client artifacts](../../rules/protected-source-stays-out-of-client-artifacts.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Protected source stays out of client artifacts artifact](../../rules/protected-source-stays-out-of-client-artifacts.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind protected-source-stays-out-of-client-artifacts` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired protected-source-stays-out-of-client-artifacts`.

## Cases

- `public-contract-only-passes`
- `protected-source-tree-fails`
- `compiled-protected-copy-fails`
- `broad-package-collection-fails`
- `transitive-private-dependency-fails`
- `generated-private-resource-fails`
- `archive-traversal-is-rejected`
- `missing-final-artifact-is-unverified`
- `known-signature-absence-is-not-certification`

## Example case

- **Given:** A synthetic client artifact contains only the intended client shell and an allowlisted public contract package.
- **When:** The release boundary is audited.
- **Expected:** The artifact may pass this confidentiality gate, subject to the remaining release checks.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Protected source stays out of client artifacts. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No — passing cases alone never grants automatic release. This conformance suite is explicitly included in the [release catalog](../../registry/catalog.json) alongside its verified declarative contract; inspect the [registry record](../../registry/entries/protected-source-stays-out-of-client-artifacts-conformance.json) for exact scope.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
