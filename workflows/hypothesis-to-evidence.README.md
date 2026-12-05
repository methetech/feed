# Hypothesis to evidence

Diagnostic loop workflow (`CAPTURE_SYMPTOM -> FORM_COMPETING_HYPOTHESES -> DISCRIMINATING_CHECK -> EVALUATE_EVIDENCE -> MINIMAL_FIX -> VERIFY_FULL_RECOVERY`) that loops cleanly on falsification.

**Best for:** Systematic debugging of regressions, failing deployments, network errors, and flaky integration failures. **When not to use:** Skip the multi-hypothesis loop when a deterministic compiler error already pinpoints a single-line typo. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [hypothesis-to-evidence.md](hypothesis-to-evidence.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Record exact symptom, environment, and fault class; list at least two competing causes (separating co-occurrence, shared common causes, and proven cascades); pick a small discriminating check; loop back with negative knowledge if falsified; apply minimal root fix; and verify full downstream recovery.
3. Review the companion [conformance suite](../evals/hypothesis-to-evidence/hypothesis-to-evidence-conformance.README.md) and record concrete outcomes for your environment.

## Example

Debugging dual worker/frontend failures identifies one shared expired TLS cert as common root cause via a targeted handshake check, fixes cert rotation cleanly, and verifies negative HTTP failure paths.

## Known limitations

Procedure only; stops safely when discriminating probes require unavailable access or destructive production changes.

## FAQ

### Why insist on two competing hypotheses before patching?

Anchoring on the first plausible guess routinely leads to masking symptoms or breaking unrelated paths while the real cause stays active.

### What is "full recovery" beyond seeing the immediate error vanish?

Verifying negative boundaries still fail closed, cleaning up temporary workaround flags (recovery debt), and reconciling stale caches/queues.

### What is the verification level?

Declarative `L1/L2` contract verification is `passing` via `tests/test_strategic_revision_verification.py`; [MIT](../LICENSE). Runtime debugging performance depends on caller model/environment. See [registry](../registry/entries/hypothesis-to-evidence.json).
