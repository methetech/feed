# Public artifact reviewer

A specialist agent role that reviews exact publication candidates for provenance, disclosure risk, executable effects, compatibility evidence, and clean-room boundaries without receiving release authority.

**Best for:** Assigning an independent review role before public distribution. **When not to use:** Routine internal refactoring where no artifact, schema, or documentation is being prepared for public distribution. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [public-artifact-reviewer.md](public-artifact-reviewer.md). Use the native role as an instruction document in your agent's supported role configuration.
2. Load the role with the exact candidate, intended value, provenance, license, effects, public standards and safe evidence. Ask for its closed recommendation and supporting findings, not publishing actions.
3. Review the companion [conformance suite](../evals/public-artifact-reviewer/public-artifact-reviewer-conformance.README.md) and record concrete evidence for your own environment.

## Example

An independent reviewer checks a proposed public guide and requests a narrow owner-side overlap answer rather than demanding private source access.

## Known limitations

Advisory read-only role definition only; the reviewer cannot merge, publish, or override owner release approval and depends on exact revision inputs.

## FAQ

### Can the reviewer approve visibility changes or licensing?

No. It recommends on disclosure and review evidence; the owner makes release and licensing decisions.

### Is this a verified release?

This v1.0.0 artifact passes Level 1–2 structural, containment, disclosure, and contract verification (`passing`) in the released MIT catalog; runtime compatibility and live L3–L5 model benchmarks remain tracked separately and must not be inferred. Inspect the [registry record](../registry/entries/public-artifact-reviewer.json) for the current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
