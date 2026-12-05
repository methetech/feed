# Bounded capability design conformance

Synthetic checks for public outcome boundaries, exact targeting, authority separation, bounded execution, privacy, receipts, replay safety, transport independence, denial fixtures and distributable implementation boundaries.

This suite contains **11 synthetic cases** for [Design a bounded capability](../../skills/design-bounded-capability/README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Design a bounded capability artifact](../../skills/design-bounded-capability/SKILL.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind design-bounded-capability` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired design-bounded-capability`.

## Cases

- `public-outcome-and-non-goals-are-explicit`
- `target-identity-cannot-widen-implicitly`
- `capability-visibility-does-not-grant-effect-authority`
- `execution-surface-is-explicitly-bounded`
- `model-visible-context-excludes-protected-secrets`
- `uncertain-effects-have-reconciliation-identities`
- `freshness-and-replay-fail-closed`
- `transport-does-not-define-semantics`
- `synthetic-conformance-covers-denial-paths`
- `distributed-clients-receive-only-public-safe-material`
- `readiness-requires-unambiguous-cross-implementation-semantics`

## Example case

- **Given:** A new agent-facing capability is being designed.
- **When:** Its public contract is written.
- **Expected:** The intended outcome, allowed target class, effect class and explicit non-goals are stated without exposing protected implementation machinery.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Design a bounded capability. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No. The [registry record](../../registry/entries/design-bounded-capability-conformance.json) records the current verification evidence; release eligibility and disclosure approval remain separate.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
