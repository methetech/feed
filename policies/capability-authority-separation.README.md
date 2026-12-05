# Capability and authority separation

Keep capability discovery, authentication, request validity, authority, execution, and verification as distinct system states.

**Best for:** Reviewing a tool or integration permission model. **When not to use:** Single-purpose scripts with no dynamic tool discovery, delegated permissions, or multi-stage execution model. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [capability-authority-separation.md](capability-authority-separation.md). Adopt the native policy as requirements for deterministic enforcement in your own system.
2. Map discovery, identity, validity, target-owner authority, execution and verification independently. Bind the requested effect to its target, freshness and replay semantics. Add tests for denial and unknown outcomes.
3. Review the companion [conformance suite](../evals/capability-authority-separation/capability-authority-separation-conformance.README.md) and record concrete evidence for your own environment.

## Example

A signed request to modify a project can be structurally valid yet denied because it targets a different project than the one approved.

## Known limitations

Declarative policy only; separating discovery, authentication, authorization, and execution requires deterministic server or runtime enforcement.

## FAQ

### Does a connected account grant permission?

No. The operation still needs authority for its exact target and effect.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/capability-authority-separation.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
