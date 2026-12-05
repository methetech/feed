# Review a capability contract

Review a proposed agent/tool contract for target identity, independent authority, replay/freshness, bounded effects, receipts, compatibility, and denial fixtures before implementation.

**Best for:** Requesting a structured review of a proposed tool interface. **When not to use:** Implementation-level code style reviews where the external tool contract and permission boundary are already frozen. **Status:** Source draft, not a supported catalog release.

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `partial` (Level 1–2 structural and contract validation; blinded runtime and paired baseline evaluation pending)

## How to use

1. Open [review-capability-contract.md](review-capability-contract.md). Copy the native prompt into your agent session with the specified inputs.
2. Provide the intended behavior, input and result shapes, effect, target, authority, failure semantics and compatibility fixtures. Ask the prompt to find material gaps and define negative-path evidence.
3. Review the companion [conformance suite](../evals/review-capability-contract/review-capability-contract-conformance.README.md) and record concrete evidence for your own environment.

## Example

A contract claiming retry safety must explain replay behavior, exact target binding and how a timeout is reconciled.

## Known limitations

Prompt template only; review completeness depends on receiving the real schema, effect declarations, and failure/denial cases for the proposed tool.

## FAQ

### Should the reviewer assume unspecified decisions?

No. Report unresolved choices and material evidence gaps; do not manufacture a passing verdict.

### Is this a verified release?

The current registry records partial verification for this draft; runtime compatibility or release approval must not be inferred. Inspect the [registry record](../registry/entries/review-capability-contract.json) for the current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
