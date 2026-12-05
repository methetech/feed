# Least-authority observer conformance

Public conformance cases for non-widening capability intersection, explicit restriction precedence, attested context, bounded observation, unsupported states, and activation-versus-authority separation.

This suite contains **8 synthetic cases** for [Least-authority observer](../../profiles/least-authority-observer.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Least-authority observer artifact](../../profiles/least-authority-observer.json).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind least-authority-observer` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired least-authority-observer`.

## Cases

- `selection-is-intersection-not-union`
- Explicit empty capability selection (see native case ID)
- `self-reported-context-cannot-elevate`
- Local restriction precedence (see native case ID)
- `mutation-never-inherited-from-profile`
- `bounded-observation-still-required`
- `unsupported-remains-unsupported`
- `activation-is-not-effect-authority`

## Example case

- **Given:** A capability is runtime-available but absent from one required eligibility source.
- **When:** The effective catalog is computed.
- **Expected:** The capability is absent from the effective catalog rather than restored by another source.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Least-authority observer. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No — passing cases alone never grants automatic release. This conformance suite is explicitly included in the [release catalog](../../registry/catalog.json) alongside its verified declarative contract; inspect the [registry record](../../registry/entries/least-authority-observer-conformance.json) for exact scope.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
