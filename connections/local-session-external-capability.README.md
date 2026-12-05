# Local-session external capability

A declarative connection boundary for using an existing local authenticated session without exporting credentials or confusing connection readiness with effect authority.

**Best for:** Describing an external service operation backed by a local authenticated session. **When not to use:** Stateless public APIs requiring no authentication, or server-managed cloud integrations that do not rely on a local authenticated session. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [local-session-external-capability.json](local-session-external-capability.json). Read the native JSON as a reference contract; integrate it explicitly in a compatible system.
2. Review the JSON credential owner, execution plane, consent, data boundary and readiness semantics. Bind an implementation to its authorized local session and verify minimal redacted receipts.
3. Review the companion [conformance suite](../evals/local-session-external-capability/local-session-external-capability-conformance.README.md) and record concrete evidence for your own environment.

## Example

A locally authenticated service can report a connection is ready; a later write still needs explicit operation and target authority.

## Known limitations

Declarative JSON connection contract only; credential locality, session reauthentication, and redacted receipts must be implemented by the local adapter.

## FAQ

### Does this file contain or request access tokens?

No. It describes the interaction boundary and expects credentials to remain in the authorized local execution environment.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/local-session-external-capability.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
