# GDP Workspace

Use the public Git Diff Patcher interface to inspect the selected workspace, propose reviewed patches, and verify actual local effects.

**Best for:** Inspecting a selected Git Diff Patcher workspace and making a reviewable change. **When not to use:** Workflows that do not use the public Git Diff Patcher interface or purely read-only discussions outside any workspace. **Status:** Source draft, not a supported catalog release.

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `partial` (Level 1–2 structural and contract validation; blinded runtime and paired baseline evaluation pending)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill bundle together and follow your agent's documented Skill installation procedure; the README is not the executable instruction file.
2. Install the Skill bundle in a compatible agent environment with the GDP connector available separately. Select the intended workspace, inspect its exact state, submit a reviewable patch and follow local application and verification evidence.
3. Review the companion [conformance suite](../../evals/git-diff-patcher/git-diff-patcher-conformance.README.md) and record concrete evidence for your own environment.

## Example

A bug fix can be proposed against the selected repository without treating queue acceptance as a changed working tree.

## Known limitations

Requires a separately configured Git Diff Patcher connector and authorized workspace; copying this Skill grants no machine, repository, or patch authority.

## FAQ

### Does copying the Skill connect a machine or enable every GDP capability?

No. The connector, workspace selection, local policy and permissions must already be available.

### Is this a verified release?

The current registry records partial verification for this draft; runtime compatibility or release approval must not be inferred. Inspect the [registry record](../../registry/entries/git-diff-patcher.json) for the current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. The [bundled MIT notice](LICENSE) stays with the Skill when copied. It does not grant access to external services or trademarks.
