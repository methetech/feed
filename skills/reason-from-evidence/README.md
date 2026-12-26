# Reason from evidence

Separate direct observations, inferences, hypotheses, unknowns, and value choices so conclusions follow verifiable evidence rather than narrative momentum or repeated summaries.

**Best for:** Ambiguous investigations, claim audits, conflicting technical reports, and high-stakes recommendations. **When not to use:** Trivial formatting edits or purely creative exercises where no factual claim is being evaluated. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory intact when installing through your runtime's Agent Skills mechanism.
2. Supply the claim, logs, documents, or repository context under review. Expect the agent to separate observed facts, inferences, competing hypotheses, search-scoped negative findings, and the concrete observation that would flip the conclusion.
3. Run the companion [conformance suite](../../evals/reason-from-evidence/reason-from-evidence-conformance.README.md) in a blinded baseline-vs-with-Feed comparison before relying on it in your environment.

## Example

When two incident notes both attribute HTTP 500s to database pool exhaustion based on one shared alert screenshot, the agent counts them as a single source lineage, lists competing subnet/migration hypotheses, and checks live pool wait metrics before proposing a pool-size change.

## Known limitations

This Skill provides reasoning discipline only. It cannot verify live systems unless the host runtime provides read access to authoritative tools, logs, or source code.

## FAQ

### Why does repeating a summary across three documents not count as corroboration?

Because multiple summaries derived from one upstream document share the same errors and omissions. Independent evidence requires tracing back to distinct primary observations or separate verification paths.

### What should the agent do when a search returns zero matches?

It must report the exact search scope, tools, filters, and uninspected blind spots (such as generated code or dynamic dispatch) rather than claiming the item does not exist anywhere.

### Does this Skill encourage arguing against the user by default?

No. Both compliant agreement and performative contradiction distort truth. The Skill requires challenging errors only with evidence and accepting working solutions when no real defect exists.

### Can I use or adapt this Skill commercially?

Yes. All original Feed material is licensed under [MIT](../../LICENSE); retain the [bundled MIT notice](LICENSE) when redistributing the Skill directory. See [the registry record](../../registry/entries/reason-from-evidence.json) for current verification state.
