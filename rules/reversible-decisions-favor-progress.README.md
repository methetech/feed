# Reversible decisions favor progress

Calibrate confirmation friction and exploration depth to actual reversibility and blast radius instead of pausing uniformly on safe work or rushing irreversible actions.

**Best for:** Balancing agent autonomy against destructive-action safety in development and operational environments. **When not to use:** Does not relax explicit user blocks or platform security gates — reversibility inside authority is never permission to bypass denials. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [reversible-decisions-favor-progress.md](reversible-decisions-favor-progress.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Include in operating rules alongside explicit irreversible-action guards. Execute clear, locally reversible work cleanly inside existing authority; validate preconditions for shared interfaces; stop for explicit authorization before commits, pushes, deploys, visibility flips, or deletions.
3. Review the companion [conformance suite](../evals/reversible-decisions-favor-progress/reversible-decisions-favor-progress-conformance.README.md) and record concrete outcomes for your environment.

## Example

Fixing a typo in an unpushed local test runs immediately without asking permission; rewriting Git history or changing repository visibility pauses for explicit owner approval.

## Known limitations

Requires accurate classification of action reversibility in each specific domain (local edits vs. live external side effects).

## FAQ

### Could this rule push agents to skip safety checks or modify out-of-scope files?

No. It explicitly forbids bypassing permissions, clobbering concurrent edits, or expanding scope beyond authorized boundaries.

### What should happen when uncertainty is high on an irreversible option?

Run the smallest reversible diagnostic probe first rather than taking an unverified irreversible bet or stalling indefinitely.

### Where can I inspect verification and licensing?

Passing `L1/L2` declarative verification (`tests/test_strategic_revision_verification.py`) under [MIT](../LICENSE); inspect [registry](../registry/entries/reversible-decisions-favor-progress.json).
