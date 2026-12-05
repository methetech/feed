# Platform parity is contract parity, not implementation identity

Define cross-platform parity by equivalent target, effect, containment, privacy, authority, and failure guarantees rather than identical source code.

**Best for:** Reviewing behavior across Windows, Linux, macOS or different providers. **When not to use:** Single-platform scripts explicitly scoped to one OS and shell with no cross-platform portability claims. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [platform-parity-is-contract-parity.md](platform-parity-is-contract-parity.md). Add the native rule to the relevant agent guidance or engineering review checklist.
2. Define a contract matrix for target identity, authority, declared effects, containment, privacy, errors and evidence. Run the same synthetic success and denial cases across supported implementations.
3. Review the companion [conformance suite](../evals/platform-parity-is-contract-parity/platform-parity-is-contract-parity-conformance.README.md) and record concrete evidence for your own environment.

## Example

Different filesystem APIs may implement the same path-containment guarantee; a traversal denial must hold on each supported platform.

## Known limitations

Advisory rule only; verifying equivalent containment, failure handling, and path semantics across Windows, Linux, and macOS requires cross-platform test runs.

## FAQ

### Must every platform share identical source code?

No. Equivalent externally observable guarantees are the goal, including negative behavior.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/platform-parity-is-contract-parity.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
