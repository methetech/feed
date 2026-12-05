# Least-authority observer

A declarative observational runtime Profile whose effective capabilities are computed by non-widening intersection and whose activation grants neither mutation nor effect authority.

**Best for:** Defining an observational agent profile with no implied mutation. **When not to use:** Tasks that legitimately require authorized file edits, patch submission, or external write operations. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [least-authority-observer.json](least-authority-observer.json). Read the native JSON as a reference contract; integrate it explicitly in a compatible system.
2. Read the JSON declaration and map its constraints to your runtime. Compute effective capabilities as an intersection of the profile, available operations and the governing target policy. Verify that activating the profile does not increase authority.
3. Review the companion [conformance suite](../evals/least-authority-observer/least-authority-observer-conformance.README.md) and record concrete evidence for your own environment.

## Example

A repository observer may inspect approved files within local bounds but cannot acquire patch or publication authority by activating a profile.

## Known limitations

Declarative JSON profile only; computing non-widening capability intersection and denying write escalation must be enforced by the consuming runtime.

## FAQ

### Is this an executable or enforced sandbox?

No. It is declarative reference data; your runtime must enforce the actual intersection and bounds.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/least-authority-observer.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
