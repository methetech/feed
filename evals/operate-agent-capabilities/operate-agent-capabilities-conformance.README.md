# Operate agent capabilities conformance

Synthetic scenarios for discovery, supported composition, exact dependencies, partial results, authority, replay, receipts and verification.

This suite contains **8 synthetic cases** for [Operate agent capabilities](../../skills/operate-agent-capabilities/README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Operate agent capabilities artifact](../../skills/operate-agent-capabilities/SKILL.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind operate-agent-capabilities` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired operate-agent-capabilities`.

## Cases

- `current-catalog-is-authoritative`
- `independent-reads-use-supported-composition`
- `dependent-reads-bind-observed-identity`
- `partial-batch-is-not-complete`
- `composition-does-not-widen-effect-authority`
- `uncertain-mutation-is-not-blindly-replayed`
- `exact-receipt-controls-async-completion`
- `completion-requires-target-postcondition`

## Example case

- **Given:** A previously known tool is absent or its schema has changed.
- **When:** The agent needs the capability.
- **Expected:** Inspect the currently available descriptor or discover an appropriate supported capability; never invent a name or arguments.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Operate agent capabilities. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No. The [registry record](../../registry/entries/operate-agent-capabilities-conformance.json) records the current verification evidence; release eligibility and disclosure approval remain separate.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
