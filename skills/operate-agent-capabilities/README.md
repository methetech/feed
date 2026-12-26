# Operate agent capabilities

Discover and use current agent capabilities, choose bounded execution shapes, preserve partial evidence, reconcile effects and verify outcomes.

**Best for:** Completing a task in an environment with many tools or discovery routes. **When not to use:** Single-turn text-only tasks with no tool calls or when a single obvious read-only command suffices. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill bundle together and follow your agent's documented Skill installation procedure; the README is not the executable instruction file.
2. Start from the user outcome and actual callable operations. Choose the simplest bounded shape, batch safe independent reads, preserve partial evidence, reconcile effects and verify the intended result.
3. Review the companion [conformance suite](../../evals/operate-agent-capabilities/operate-agent-capabilities-conformance.README.md) and record concrete evidence for your own environment.

## Example

Inspect the intended project, gather relevant files in a bounded batch, and follow the actual result of a proposed change rather than reporting how many tools were called.

## Known limitations

Skill guidance only; bounded execution, partial-result preservation, and timeout reconciliation depend on the actual tool descriptors and host runtime.

## FAQ

### Can the agent invoke a capability only because it was discovered?

No. Discover its actual invocation contract and preserve all applicable permissions.

### Is this a verified release?

This v1.0.0 artifact passes Level 1–2 structural, containment, disclosure, and contract verification (`passing`) in the released MIT catalog; runtime compatibility and live L3–L5 model benchmarks remain tracked separately and must not be inferred. Inspect the [registry record](../../registry/entries/operate-agent-capabilities.json) for the current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. The [bundled MIT notice](LICENSE) stays with the Skill when copied. It does not grant access to external services or trademarks.
