# Effect and evidence states

Keep requested, queued, executed, unknown, stale, and verified states distinct in agent and operator systems.

**Best for:** Designing operation receipts, status UI or activity tracking. **When not to use:** Synchronous pure functions whose return value immediately and completely represents the outcome with no queuing or partial execution. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [effect-and-evidence-states.md](effect-and-evidence-states.md). Adopt the native policy as requirements for deterministic enforcement in your own system.
2. Define observable requested, accepted/queued, running, executed, unknown, stale and verified states using the policy. Bind records to operation, target and revision; define distinct postcondition checks.
3. Review the companion [conformance suite](../evals/effect-and-evidence-states/effect-and-evidence-states-conformance.README.md) and record concrete evidence for your own environment.

## Example

A change request that was accepted but not yet observed on disk is shown as queued, not successful.

## Known limitations

Declarative policy only; enforcing distinct requested, queued, executed, unknown, stale, and verified states requires host state-machine and UI discipline.

## FAQ

### Is an executor exit code verification?

It is useful execution evidence, not automatically proof of the intended postcondition.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/effect-and-evidence-states.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
