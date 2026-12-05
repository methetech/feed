# Credential ownership integration conformance

Public conformance cases that keep BYOK, managed, and local-session credential ownership, execution plane, consent, data crossing, revocation, and effect authority explicit and non-interchangeable.

This suite contains **10 synthetic cases** for [Credential ownership is part of the integration contract](../../rules/credential-ownership-is-part-of-integration-contract.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Credential ownership is part of the integration contract artifact](../../rules/credential-ownership-is-part-of-integration-contract.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind credential-ownership-is-part-of-integration-contract` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired credential-ownership-is-part-of-integration-contract`.

## Cases

- `access-modes-remain-distinct`
- `fallback-cannot-silently-change-credential-owner`
- `managed-secrets-stay-behind-trusted-boundary`
- `local-session-material-is-not-cloud-credential`
- `inventory-presence-grants-no-credential-authority`
- `credential-reader-boundary-is-explicit`
- `data-crossing-follows-selected-mode`
- `revocation-is-mode-specific-and-observable`
- `authentication-does-not-imply-effect-authority`
- `connection-ready-requires-complete-responsibility-matrix`

## Example case

- **Given:** One provider can be reached through user-supplied, managed, or already-authenticated local-session access.
- **When:** The integration contract is published or evaluated.
- **Expected:** Each supported mode declares its own credential owner, execution plane, consent boundary, data path and authority requirements rather than collapsing them into one connection flag.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Credential ownership is part of the integration contract. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No — passing cases alone never grants automatic release. This conformance suite is explicitly included in the [release catalog](../../registry/catalog.json) alongside its verified declarative contract; inspect the [registry record](../../registry/entries/credential-ownership-is-part-of-integration-contract-conformance.json) for exact scope.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
