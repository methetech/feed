# Bounded capability design

A references-only Pack that composes public-safe capability design, contract review, authority separation, bounded-read, cross-platform parity, and conformance artifacts without widening member authority.

**Best for:** Designing a new tool contract from scratch. **When not to use:** Simple single-function helpers with no external side effects, untrusted inputs, or permission boundaries. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** References-only manifest; does not install or execute members
- **Verification:** `passing` (Level 1–2 structural and Pack integrity validation; catalog release waits until every referenced member passes release gates)

## How to use

1. Open [bounded-capability-design.json](bounded-capability-design.json). Read the native JSON as a reference contract; integrate it explicitly in a compatible system.
2. Begin with the authoring Skill, then review the contract using the Prompt. Apply the authority Policy and the two Rules before checking their conformance suites. Resolve all member IDs from the registry in the Pack's declared order.
3. Review the companion [conformance suite](../evals/bounded-capability-design/bounded-capability-design-conformance.README.md) and record concrete evidence for your own environment.

## Example

A team proposing a document-search operation can assemble a review checklist without copying each member or granting the search operation permission.

## Known limitations

References-only bundle: it coordinates design guidance and conformance checklists but does not install member artifacts or enforce runtime boundaries on its own.

## FAQ

### Does installing the Pack install or run its members?

No. It is a references-only composition; each member's effect, eligibility and license remain independent.

### Is this a verified release?

The current registry records `passing` verification for this released v1.0.0 MIT catalog artifact (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately). Inspect the [registry record](../registry/entries/bounded-capability-design.json) for the current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
