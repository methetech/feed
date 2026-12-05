# Evidence-first repository work

Inspect and change live repositories without guessing about target state, dirty work, execution, or verification.

**Best for:** Changing a live software repository without losing existing work. **When not to use:** Pure conceptual questions, greenfield snippets with no live checkout, or read-only brainstorming where repository state is irrelevant. **Status:** Source draft, not a supported catalog release.

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `partial` (Level 1–2 structural and contract validation; live runtime and paired baseline evaluation not yet recorded)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill bundle together and follow your agent's documented Skill installation procedure; the README is not the executable instruction file.
2. Bind the requested repository and current revision. Read relevant files, preserve dirty changes, propose a minimal diff with specific checks, and inspect the actual application and verification results.
3. Review the companion [conformance suite](../../evals/evidence-first-repo-work/evidence-first-repo-work-conformance.README.md) and record concrete evidence for your own environment.

## Example

When a build file is already modified, incorporate the observed current contents rather than restoring a base version or overwriting unrelated changes.

## Known limitations

Skill guidance only; repository locks, clean diff verification, and preventing concurrent lost updates still depend on the host tools and Git workflow.

## FAQ

### Does the Skill automatically approve patches, checks or publication?

No. It uses the authority and evidence provided by the actual environment.

### Is this a verified release?

The current registry records `partial` verification (structural and contract validation only; live runtime evaluation has not yet been recorded) and `releaseEligible: false`. Inspect the [registry record](../../registry/entries/evidence-first-repo-work.json) for current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. The [bundled MIT notice](LICENSE) stays with the Skill when copied. It does not grant access to external services or trademarks.
