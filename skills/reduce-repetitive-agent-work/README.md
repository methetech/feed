# Reduce repetitive agent work

Identify repetitive, deterministic agent work that should graduate into verifiable scripts, schemas, or checks — while keeping open-ended judgment flexible, eliminating ritual busywork, and retiring brittle rules.

**Best for:** Recurring multi-file transformations, mechanical release checks, repetitive validation loops, and bloated multi-turn agent habits. **When not to use:** Genuine one-off edits, rapidly shifting exploratory prototypes, or judgment-heavy decisions where rigid automation would hide real uncertainty. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory intact when installing through your runtime's Agent Skills mechanism.
2. Apply it when you notice an agent repeating identical manual edits, running unnecessary broad checks, or maintaining brittle rules. Expect a clear determinism check, shadow-verification plan, and clean removal of obsolete ceremony.
3. Review the companion [conformance suite](../../evals/reduce-repetitive-agent-work/reduce-repetitive-agent-work-conformance.README.md) to verify both appropriate scripting and refusal to automate open-ended judgment.

## Example

Instead of editing 40 JSON manifests one by one across 15 chat turns, the agent writes a small `--check`-capable deterministic script, shadow-verifies it on a sample, inspects the full unified diff, runs schema validation once, and keeps or removes the script based on whether the task recurs.

## Known limitations

This Skill itself contains no executable scripts; any script an agent proposes must be reviewed and authorized separately inside your environment before running.

## FAQ

### Should every recurring agent task be turned into a script?

No. Only tasks with observable inputs, low outcome variance, known failure modes, and stable boundaries belong in deterministic code. Recurring tasks involving product trade-offs or ambiguous intent should remain open judgment.

### Why is "softening" or deleting a brittle rule treated as an upgrade?

When an automated rule accumulates frequent bypasses or false positives, it wastes effort and trains teams to ignore warnings. Returning that decision to flexible judgment or deleting an obsolete script improves real reliability.

### Does automating an advisory check grant it new execution permissions?

No. Converting prose guidance into a script must preserve existing filesystem, network, credential, and approval boundaries.

### Can my team adapt this Skill for internal workflows?

Yes, under Feed's [MIT license](../../LICENSE); keep the [bundled MIT notice](LICENSE) intact when redistributing. See [the registry record](../../registry/entries/reduce-repetitive-agent-work.json) for current verification state.
