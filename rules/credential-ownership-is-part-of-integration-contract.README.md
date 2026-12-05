# Credential ownership is part of the integration contract

Classify BYOK, managed, and local-session integrations by credential owner, execution plane, consent, data crossing, and revocation instead of treating them as interchangeable provider access.

**Best for:** Designing cloud or external service connections. **When not to use:** Fully local, unauthenticated tools that never handle API keys, managed tokens, or authenticated sessions. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [credential-ownership-is-part-of-integration-contract.md](credential-ownership-is-part-of-integration-contract.md). Add the native rule to the relevant agent guidance or engineering review checklist.
2. Classify each mode as bring-your-own credential, managed credential or local authenticated session. Record owner, execution plane, consent, data transfer and revocation separately.
3. Review the companion [conformance suite](../evals/credential-ownership-is-part-of-integration-contract/credential-ownership-is-part-of-integration-contract-conformance.README.md) and record concrete evidence for your own environment.

## Example

A desktop connector that uses an existing local login describes its local authority and revocation instead of pretending it is a centrally managed service token.

## Known limitations

Advisory rule only; actual secret storage, consent prompts, revocation paths, and execution-plane isolation must be implemented by the integration runtime.

## FAQ

### Can a connector silently migrate to another credential mode?

No. Credential ownership and consent are material parts of the integration contract.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/credential-ownership-is-part-of-integration-contract.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
