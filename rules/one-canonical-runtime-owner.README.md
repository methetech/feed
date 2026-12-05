# One canonical runtime owner

Require an explicit runtime and canonical-state owner before adding another repository, package, service, or agent surface.

**Best for:** Splitting a service, SDK or client across repositories. **When not to use:** Single-repository standalone utilities with one obvious runtime and no shared state across packages or services. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [one-canonical-runtime-owner.md](one-canonical-runtime-owner.md). Add the native rule to the relevant agent guidance or engineering review checklist.
2. Write an ownership map for runtime, canonical state, execution and contracts. Extract narrow shared interfaces instead of duplicating authoritative state. Specify a migration path with one owner at every stage.
3. Review the companion [conformance suite](../evals/one-canonical-runtime-owner/one-canonical-runtime-owner-conformance.README.md) and record concrete evidence for your own environment.

## Example

A new web frontend consumes an existing service contract while the service remains the canonical owner of backend state.

## Known limitations

Advisory rule only; avoiding split-brain state, duplicate owners, or broken cutovers still requires architecture review and explicit ownership records.

## FAQ

### Does a new repository imply a new execution owner?

No. Repository boundaries and runtime authority are different decisions.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/one-canonical-runtime-owner.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
