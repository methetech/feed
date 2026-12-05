# A public SDK is a contract consumer, not a service mirror

Keep public SDKs bound to versioned public contracts, narrow dependencies, explicit credential modes, authority-neutral clients, honest failure semantics, compatibility evidence, and audited final packages.

**Best for:** Creating a public SDK without recreating its protected service. **When not to use:** Internal private service modules that are never published as an external client library or SDK. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [public-sdk-is-a-contract-consumer.md](public-sdk-is-a-contract-consumer.md). Add the native rule to the relevant agent guidance or engineering review checklist.
2. Choose the versioned public contract, expose narrow client ergonomics, define the credential mode and uncertainty handling, and audit the final package. Test compatibility against the exact contract.
3. Review the companion [conformance suite](../evals/public-sdk-is-a-contract-consumer/public-sdk-is-a-contract-consumer-conformance.README.md) and record concrete evidence for your own environment.

## Example

A client can validate request shapes and surface an operation receipt; it does not need the service's orchestration or policy implementation.

## Known limitations

Advisory rule only; enforcing contract pinning, minimal dependencies, and clean final package inspection requires build and publication gates.

## FAQ

### Can client convenience override server-side checks?

No. Authority remains with the target-owning system and applicable policy.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/public-sdk-is-a-contract-consumer.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
