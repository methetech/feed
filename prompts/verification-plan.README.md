# Verification plan

Turn vague testing requests into bounded checks with explicit scope, expected results, and side effects.

**Best for:** Turning a vague test request into an auditable plan. **When not to use:** Trivial one-command syntax checks where the exact verification command and pass criteria are already explicit. **Status:** Source draft, not a supported catalog release.

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `partial` (Level 1–2 structural and contract validation; blinded runtime and paired baseline evaluation pending)

## How to use

1. Open [verification-plan.md](verification-plan.md). Copy the native prompt into your agent session with the specified inputs.
2. Supply intended behavior and the exact current target. Return checks with argv, cwd, expected result, timeout, risk, network and expected modification fields; include relevant negative cases.
3. Review the companion [conformance suite](../evals/verification-plan/verification-plan-conformance.README.md) and record concrete evidence for your own environment.

## Example

For a path-containment change, plan a focused rejection fixture and an ordinary success fixture, each with explicit expected evidence.

## Known limitations

Prompt template only; turning a plan into verified evidence still requires executing real checks in an authorized environment and reporting blocked runs honestly.

## FAQ

### Does a proposed check count as executed?

No. The plan describes what to run; distinguish approval, execution and observed results.

### Is this a verified release?

The current registry records partial verification for this draft; runtime compatibility or release approval must not be inferred. Inspect the [registry record](../registry/entries/verification-plan.json) for the current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
