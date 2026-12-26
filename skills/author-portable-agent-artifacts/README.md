# Author portable agent artifacts

Author concise, vendor-neutral Skills, prompts, rules, agents, workflows, and Packs that follow open standards, respect instruction economy, avoid configuration smells, and stay safe for public reuse.

**Best for:** Creating or refactoring reusable Skills, prompts, rules, agents, workflows, or Packs meant to travel cleanly across teams, models, and agent clients. **When not to use:** One-off chat instructions or private machine-specific scripts that will never be shared or reused. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory intact when installing through your runtime's Agent Skills mechanism.
2. Describe the recurring engineering failure mode you want to solve. Expect the agent to verify whether an existing artifact already owns it, choose the right family, write concise standard-compliant instructions with explicit *When not to use* boundaries, and draft synthetic conformance cases.
3. Validate the result with the companion [conformance suite](../../evals/author-portable-agent-artifacts/author-portable-agent-artifacts-conformance.README.md) and your target standard validator (such as `skills-ref`).

## Example

Instead of publishing a 900-line monolithic prompt containing internal server URLs and personal shortcuts, the author splits it into focused, MIT-licensed Skills under 150 lines each with clear negative triggers, synthetic evals, and a references-only Pack.

## Known limitations

Authoring standards compliance ensures clean portable packaging, not automatic runtime compatibility or empirical lift across all AI clients.

## FAQ

### Why should every Skill include a "When not to use" boundary?

Because unnecessary activation wastes context tokens, slows routine work, and triggers over-engineered ceremony on trivial edits. Explicit negative triggers improve both discovery and instruction economy.

### Why prefer positive operational criteria over long lists of banned words or patterns?

Long negation-only blacklists often cause rebound mistakes or push models into equally mechanical secondary defaults. Reserve unconditional prohibitions for genuine integrity and security boundaries, and frame heuristics with clear rationale.

### Can I keep custom Feed-specific metadata inside SKILL.md frontmatter?

No. Keep `SKILL.md` frontmatter restricted to the open Agent Skills specification fields (`name`, `description`, `license`, `allowed-tools`, `metadata`, `compatibility`) and store catalog metadata externally so any standard client can consume the Skill directly.

### What license covers this Skill?

All original Feed material is licensed under [MIT](../../LICENSE); retain the [bundled MIT notice](LICENSE) when redistributing. Inspect [the registry record](../../registry/entries/author-portable-agent-artifacts.json) for current status.
