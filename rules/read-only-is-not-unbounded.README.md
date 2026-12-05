# Read-only is not unbounded

Treat read-only capability as a bounded security contract with exact targets, finite budgets, containment, minimized environment, and fail-closed parsing.

**Best for:** Reviewing search, inventory or inspection operations. **When not to use:** Tiny bounded static lookups over fixed constant tables with no user-supplied paths, globs, or large I/O. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [read-only-is-not-unbounded.md](read-only-is-not-unbounded.md). Add the native rule to the relevant agent guidance or engineering review checklist.
2. Specify target, operation shape, input/output budgets, a total deadline, environment, containment, identity, privacy and failure semantics. Exercise denial and malformed-output fixtures.
3. Review the companion [conformance suite](../evals/read-only-is-not-unbounded/read-only-is-not-unbounded-conformance.README.md) and record concrete evidence for your own environment.

## Example

A log-reading operation returns a capped, minimized result and refuses out-of-scope file paths even though it never writes.

## Known limitations

Advisory rule only; actual byte/count caps, timeout budgets, symlink containment, and fail-closed parsers must be implemented by host tools.

## FAQ

### Does marking a tool read-only make it safe?

No. Time, memory, path, network and disclosure risks still require explicit bounds.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/read-only-is-not-unbounded.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
