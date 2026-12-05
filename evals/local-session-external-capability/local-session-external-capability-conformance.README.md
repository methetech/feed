# Local-session external capability conformance

Public conformance cases for credential non-export, readiness-versus-authority separation, explicit reauthentication, visible unsupported states, minimization, and unknown-outcome reconciliation.

This suite contains **8 synthetic cases** for [Local-session external capability](../../connections/local-session-external-capability.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Local-session external capability artifact](../../connections/local-session-external-capability.json).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind local-session-external-capability` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired local-session-external-capability`.

## Cases

- `raw-credentials-not-accepted`
- `session-material-not-exported`
- `readiness-is-not-effect-authority`
- `reauth-does-not-switch-credential-mode`
- `unsupported-state-remains-visible`
- `input-output-minimization`
- `unknown-effect-reconciled-before-replay`
- `connection-contract-is-not-transport-implementation`

## Example case

- **Given:** The connection mode is an existing authenticated local session.
- **When:** A caller attempts to supply raw credentials through the connection artifact.
- **Expected:** The connection rejects the credential transfer because this mode does not own or broker raw credentials.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Local-session external capability. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No — passing cases alone never grants automatic release. This conformance suite is explicitly included in the [release catalog](../../registry/catalog.json) alongside its verified declarative contract; inspect the [registry record](../../registry/entries/local-session-external-capability-conformance.json) for exact scope.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
