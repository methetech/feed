# Isolated experiment promotion

Move an architecture experiment from hypothesis through bounded synthetic evidence to an explicit promote, continue, or dispose decision.

**Best for:** Validating a proposed architecture before changing production. **When not to use:** Routine low-risk bug fixes or small local changes covered directly by existing repository unit tests. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [isolated-experiment-promotion.md](isolated-experiment-promotion.md). Use the workflow as an ordered procedure with explicit state and evidence.
2. State one falsifiable hypothesis, define an isolated environment and synthetic inputs, run the smallest success and denial proof, review dependencies, then record promote, continue or dispose. Promote only deliberately.
3. Review the companion [conformance suite](../evals/isolated-experiment-promotion/isolated-experiment-promotion-conformance.README.md) and record concrete evidence for your own environment.

## Example

Compare two caching approaches using synthetic data and a fixed workload without silently changing production traffic or access.

## Known limitations

Declarative workflow only; workspace isolation, metric collection, and explicit promote-or-dispose sign-off remain the responsibility of the project team.

## FAQ

### Does a successful experiment authorize production rollout?

No. Promotion is a separate decision with its own review and approval.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/isolated-experiment-promotion.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
