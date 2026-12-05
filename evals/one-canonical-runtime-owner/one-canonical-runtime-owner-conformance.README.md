# One canonical runtime owner conformance

Public conformance cases for explicit runtime and canonical-state ownership, non-authoritative derived copies, deliberate multi-writer design, narrow contracts, dependency hygiene, and reversible migration.

This suite contains **10 synthetic cases** for [One canonical runtime owner](../../rules/one-canonical-runtime-owner.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [One canonical runtime owner artifact](../../rules/one-canonical-runtime-owner.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind one-canonical-runtime-owner` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired one-canonical-runtime-owner`.

## Cases

- `new-surface-does-not-create-authority`
- `stateful-responsibility-has-declared-owner`
- `derived-copy-remains-derived`
- `second-writer-requires-explicit-consistency-design`
- `shared-contract-is-minimal`
- `transitive-dependency-cannot-smuggle-owner-implementation`
- `old-owner-remains-authoritative-until-cutover`
- `temporary-dual-running-does-not-become-dual-ownership`
- `rollback-restores-authority-explicitly`
- `completion-requires-unambiguous-owner`

## Example case

- **Given:** A new repository, package, service, process or agent role is introduced.
- **When:** No architecture decision transfers an existing runtime or state responsibility to it.
- **Expected:** The new surface remains a consumer, candidate or experiment rather than becoming a canonical owner merely by existing.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for One canonical runtime owner. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No — passing cases alone never grants automatic release. This conformance suite is explicitly included in the [release catalog](../../registry/catalog.json) alongside its verified declarative contract; inspect the [registry record](../../registry/entries/one-canonical-runtime-owner-conformance.json) for exact scope.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
