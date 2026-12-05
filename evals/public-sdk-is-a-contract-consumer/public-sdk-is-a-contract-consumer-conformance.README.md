# Public SDK contract consumer conformance

Public conformance cases that keep SDKs bound to versioned public contracts, narrow dependency surfaces, explicit credential modes, external authority, honest failure semantics, compatibility evidence and audited final packages.

This suite contains **10 synthetic cases** for [A public SDK is a contract consumer, not a service mirror](../../rules/public-sdk-is-a-contract-consumer.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [A public SDK is a contract consumer, not a service mirror artifact](../../rules/public-sdk-is-a-contract-consumer.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind public-sdk-is-a-contract-consumer` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired public-sdk-is-a-contract-consumer`.

## Cases

- `versioned-public-contract-is-required`
- `protected-implementation-is-not-a-client-dependency`
- `final-package-is-the-distribution-proof`
- `sdk-convenience-does-not-grant-effect-authority`
- `credential-mode-is-explicit`
- `unknown-outcomes-remain-unknown`
- `retry-behavior-follows-public-idempotency-contract`
- `compatibility-is-proved-against-exact-contract`
- `examples-and-fixtures-are-synthetic`
- `release-review-can-explain-the-boundary`

## Example case

- **Given:** A client SDK is being implemented for a service or capability.
- **When:** Its supported interface is reviewed.
- **Expected:** The SDK identifies an exact public contract or version and does not invent behavior that contract does not promise.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for A public SDK is a contract consumer, not a service mirror. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No — passing cases alone never grants automatic release. This conformance suite is explicitly included in the [release catalog](../../registry/catalog.json) alongside its verified declarative contract; inspect the [registry record](../../registry/entries/public-sdk-is-a-contract-consumer-conformance.json) for exact scope.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
