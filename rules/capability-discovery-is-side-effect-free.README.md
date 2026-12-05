# Capability discovery is side-effect-free

Keep catalogs, search, descriptor inspection, and compatibility inventory descriptive so discovering a capability never activates its execution runtime by implication.

**Best for:** Building tool search, capability catalogs or descriptor inspection. **When not to use:** Explicit user-authorized health probes or live connection tests that intentionally declare network or process side effects. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [capability-discovery-is-side-effect-free.md](capability-discovery-is-side-effect-free.md). Add the native rule to the relevant agent guidance or engineering review checklist.
2. Separate metadata discovery from readiness probes and execution. Inspect descriptor loading for executor initialization, remote connections and credential reads. Define stable IDs and metadata-only responses.
3. Review the companion [conformance suite](../evals/capability-discovery-is-side-effect-free/capability-discovery-is-side-effect-free-conformance.README.md) and record concrete evidence for your own environment.

## Example

Listing available document operations should return their contracts without starting a document processing service.

## Known limitations

Advisory rule only; preventing lazy initialization or hidden network calls during descriptor loading must be enforced and tested in host code.

## FAQ

### Can discovery report readiness?

It can report known descriptive readiness metadata, but a live probe or effect must be separately identified and authorized.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/capability-discovery-is-side-effect-free.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
