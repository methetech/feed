# Review code changes

Review a proposed or applied diff for concrete defects, affected contracts, test gaps, and user impact without changing code unless requested.

**Best for:** Reviewing a patch, pull request or working-tree change. **When not to use:** Authoring new features from scratch or style-only formatting sweeps without behavioral review scope. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill bundle together and follow your agent's documented Skill installation procedure; the README is not the executable instruction file.
2. Give the agent the exact diff, base, intent and scope. Inspect callers and contracts, prioritize concrete triggers and consequences, check negative behavior proportionately and report findings before conclusions.
3. Review the companion [conformance suite](../../evals/review-code-changes/review-code-changes-conformance.README.md) and record concrete evidence for your own environment.

## Example

A review of a changed parser identifies the specific malformed input that now passes incorrectly and the test that would expose it.

## Known limitations

Skill guidance only; defect detection depends on inspecting real diffs, surrounding context, and actual verification output rather than diff summaries alone.

## FAQ

### Does reviewing a change permit modifying it?

No. A review-only request is observational; implementation needs a separate request.

### Is this a verified release?

This v1.0.0 artifact passes Level 1–2 structural, containment, disclosure, and contract verification (`passing`) in the released MIT catalog; runtime compatibility and live L3–L5 model benchmarks remain tracked separately and must not be inferred. Inspect the [registry record](../../registry/entries/review-code-changes.json) for the current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. The [bundled MIT notice](LICENSE) stays with the Skill when copied. It does not grant access to external services or trademarks.
