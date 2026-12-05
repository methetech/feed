# Evidence-first change loop

A provider-neutral observe, plan, propose, effect, verify, and reconcile workflow for auditable changes.

**Best for:** Carrying out any reviewable change with verification. **When not to use:** Pure conceptual Q&A or brainstorming with no target system, repository change, or observable effect. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [evidence-first-change-loop.md](evidence-first-change-loop.md). Use the workflow as an ordered procedure with explicit state and evidence.
2. Observe the exact target and constraints, plan a minimal change, propose it, obtain effect authority, observe execution, verify independent postconditions, and reconcile uncertain states.
3. Review the companion [conformance suite](../evals/evidence-first-change-loop/evidence-first-change-loop-conformance.README.md) and record concrete evidence for your own environment.

## Example

A configuration edit is checked against the expected current file before application, then verified by a relevant parser and a bounded read-back.

## Known limitations

Declarative workflow only; observing pre-change state, running real checks, and reconciling unknown outcomes depend on the executing operator or runtime.

## FAQ

### What should happen after a timeout?

Track the outcome as unknown and inspect observable state before proposing a retry.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/evidence-first-change-loop.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
