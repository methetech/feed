# GDP Workspace

Use the public Git Diff Patcher interface to inspect the selected workspace across linked devices, compose bounded read-only queries, propose reviewed patches or preview-bound cloud changes, and verify actual local effects.

**Best for:** Inspecting a selected Git Diff Patcher workspace, coordinating multi-node or preview-bound cloud operations, and making a reviewable change. **When not to use:** Workflows that do not use the public Git Diff Patcher interface or purely conceptual discussions outside any workspace. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill bundle together and follow your agent's documented Skill installation procedure; the README is not the executable instruction file.
2. Install the Skill bundle in a compatible agent environment with the GDP connector available separately. Select the intended workspace, inspect its exact state, submit a reviewable patch and follow local application and verification evidence.
3. Review the companion [conformance suite](../../evals/git-diff-patcher/git-diff-patcher-conformance.README.md) and record concrete evidence for your own environment.

## Example

An agent binds the user's active device and workspace via `inspect_task_context`, batches read-only file and search inspection, submits a focused unified diff with `submit_patch` (or previews a digest-bound cloud change), and reconciles `await_gdp_cycle` receipts without treating queue acceptance or a preview digest as an applied outcome.

## Known limitations

Requires a separately configured Git Diff Patcher connector and authorized workspace; copying this Skill grants no machine, repository, or patch authority.

## FAQ

### Does copying the Skill connect a machine or enable every GDP capability?

No. The connector, workspace selection, local policy and permissions must already be available.

### Is this a verified release?

This v1.0.0 artifact passes Level 1–2 structural, containment, disclosure, and contract verification (`passing`) in the released MIT catalog; runtime compatibility and live L3–L5 model benchmarks remain tracked separately and must not be inferred. Inspect the [registry record](../../registry/entries/git-diff-patcher.json) for the current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. The [bundled MIT notice](LICENSE) stays with the Skill when copied. It does not grant access to external services or trademarks.
