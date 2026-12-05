# Consent friction does not rewrite effects

Keep factual effect, destructiveness, openness, idempotency, and replay semantics stable while approval and confirmation policy varies independently.

**Best for:** Introducing faster approval modes without falsifying tool metadata. **When not to use:** Read-only, side-effect-free utilities that never declare write, external, or destructive capability metadata. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [consent-friction-does-not-rewrite-effects.md](consent-friction-does-not-rewrite-effects.md). Add the native rule to the relevant agent guidance or engineering review checklist.
2. Classify actual behavior, destructiveness, open-world effects and replay semantics first. Then specify which confirmation mode is appropriate for the exact target.
3. Review the companion [conformance suite](../evals/consent-friction-does-not-rewrite-effects/consent-friction-does-not-rewrite-effects-conformance.README.md) and record concrete evidence for your own environment.

## Example

A reviewed write may run without a second prompt under an approved mode, but it remains a write in descriptors and receipts.

## Known limitations

Advisory rule only; preserving factual effect metadata across auto-approve or interactive modes requires immutable runtime schemas and tests.

## FAQ

### Can fewer confirmations make a destructive operation read-only?

No. Consent changes permission or friction, not what the operation does.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/consent-friction-does-not-rewrite-effects.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
