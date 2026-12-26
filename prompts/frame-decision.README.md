# Frame a decision

Frame an engineering or workflow choice around observed evidence, hard constraints, protected invariants, reversibility, and non-intervention options before evaluating solutions.

**Best for:** Consequential, ambiguous, or multi-option decisions before writing implementation plans. **When not to use:** Skip for obvious, low-risk local fixes where requirements and solution shape are already clear. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [frame-decision.md](frame-decision.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Supply the goal, observed symptoms or requirements, and any known constraints. Require the assistant to surface assumed premises, separate hard constraints from preferences, classify reversibility, include Option 0 (status quo or tiny reversible probe), and identify what single observation would flip the decision.
3. Review the companion [conformance suite](../evals/frame-decision/frame-decision-conformance.README.md) and record concrete outcomes for your environment.

## Example

Before choosing whether to introduce a background job queue, framing reveals that current batch volume finishes in under two seconds and only idempotency logging is actually missing.

## Known limitations

Improves problem framing and exposes unstated assumptions, but cannot establish live system measurements on its own without read access.

## FAQ

### Why include doing nothing or waiting for a probe as explicit options?

Because premature structural edits often solve an unverified assumption while creating permanent maintenance cost. Explicit non-intervention forces the proposal to prove it beats status quo.

### Can preferences later override hard constraints if the user prefers convenience?

No. Separating constraints from preferences prevents security contracts, schemas, or compatibility promises from being quietly treated as optional trade-offs.

### Is this prompt runtime-verified or release-eligible?

Verification is `passing` (`L1/L2` structural and contract validation; live model benchmarks L3–L5 remain tracked separately). Inspect the [registry record](../registry/entries/frame-decision.json) and [MIT license](../LICENSE).
