# Capability discovery is side-effect-free conformance

Public conformance cases for descriptive catalogs, non-activating descriptor inspection, exact identity, separate readiness/authority, and effect-free refresh.

This suite contains **11 synthetic cases** for [Capability discovery is side-effect-free](../../rules/capability-discovery-is-side-effect-free.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Capability discovery is side-effect-free artifact](../../rules/capability-discovery-is-side-effect-free.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind capability-discovery-is-side-effect-free` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired capability-discovery-is-side-effect-free`.

## Cases

- `listing-does-not-initialize-executor`
- `descriptor-inspection-does-not-invoke`
- `discovery-does-not-read-credentials`
- `discovery-does-not-reserve-capacity`
- `duplicate-canonical-identity-fails`
- `unknown-lookup-does-not-broaden`
- `visible-but-unavailable-remains-describable`
- `visible-and-ready-is-still-not-authority`
- `live-inspection-is-explicitly-bounded`
- `catalog-refresh-does-not-trigger-effects`
- `invocation-revalidates-catalog-precondition`

## Example case

- **Given:** A catalog contains capabilities backed by optional or effectful execution runtimes.
- **When:** The caller lists catalog entries.
- **Expected:** The system returns reviewed metadata without importing, instantiating, connecting, or initializing the execution runtimes.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Capability discovery is side-effect-free. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No — passing cases alone never grants automatic release. This conformance suite is explicitly included in the [release catalog](../../registry/catalog.json) alongside its verified declarative contract; inspect the [registry record](../../registry/entries/capability-discovery-is-side-effect-free-conformance.json) for exact scope.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
