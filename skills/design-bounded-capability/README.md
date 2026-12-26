# Design a bounded capability

Design agent/tool capabilities with explicit target identity, authority, effects, resource bounds, privacy, receipts, replay/reconciliation, distribution boundaries, and synthetic conformance before implementation.

**Best for:** Specifying an agent-facing tool before implementation. **When not to use:** Minor internal refactors inside an already-approved tool contract where target identity, permissions, and effects do not change. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill bundle together and follow your agent's documented Skill installation procedure; the README is not the executable instruction file.
2. Start with the public outcome and exact target. Define effect, authority, bounded inputs and execution, privacy, receipts, replay, compatibility, distribution and synthetic denial fixtures. Review the resulting contract with its owner.
3. Review the companion [conformance suite](../../evals/design-bounded-capability/design-bounded-capability-conformance.README.md) and record concrete evidence for your own environment.

## Example

For a read-only issue search, specify authorized project, result cap, deadline, redaction and what a timeout means before choosing transport.

## Known limitations

Skill guidance produces a contract specification and review checklist; runtime enforcement, secret isolation, and live model compliance remain separate.

## FAQ

### Does the Skill generate an operational tool automatically?

No. It produces a design and review plan; implementation and effect authority are separate.

### Is this a verified release?

The current registry records `passing` verification for this released v1.0.0 MIT catalog artifact (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately). Inspect the [registry record](../../registry/entries/design-bounded-capability.json) for the current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. The [bundled MIT notice](LICENSE) stays with the Skill when copied. It does not grant access to external services or trademarks.
