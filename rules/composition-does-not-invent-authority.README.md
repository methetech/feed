# Composition does not invent authority

Require coordinators and composition layers to preserve downstream authority boundaries rather than silently acquiring execution, proof, credential, approval, mutation, or publication authority.

**Best for:** Designing a coordinator or multi-step workflow. **When not to use:** Single-step leaf operations that do not delegate across sub-tools, sub-agents, or orchestration layers. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [composition-does-not-invent-authority.md](composition-does-not-invent-authority.md). Add the native rule to the relevant agent guidance or engineering review checklist.
2. Draw the stages and owners, define what a plan or queue proves, and preserve each downstream target's authorization and verification. Reconcile uncertain operations before continuing.
3. Review the companion [conformance suite](../evals/composition-does-not-invent-authority/composition-does-not-invent-authority-conformance.README.md) and record concrete evidence for your own environment.

## Example

A workflow that schedules a deployment records the queue acceptance, then waits for authorized execution and independently checks the deployed revision.

## Known limitations

Advisory rule only; non-widening capability intersection across composed layers must be enforced programmatically by the runtime.

## FAQ

### Does a composed plan inherit permission from its inputs?

No. Composition cannot create missing execution, credential, approval or publication authority.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/composition-does-not-invent-authority.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
