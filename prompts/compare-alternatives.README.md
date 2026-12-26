# Compare alternatives

Compare genuinely distinct technical or workflow options — including keeping or refining the status quo — across ownership, lifecycle cost, reversibility, and Pareto trade-offs.

**Best for:** Selecting storage layers, repo splits, dependency choices, or rollout strategies with lasting maintenance impact. **When not to use:** Skip for minor local refactors with a single obvious, easily reversible implementation path. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [compare-alternatives.md](compare-alternatives.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Provide shared hard constraints and the decision scope. Require Option 0 (keeping or refining the current owner), distinct structural alternatives rather than strawmen, explicit externalized costs, honest Pareto trade-offs without fake point weights, and concrete reopen triggers.
3. Review the companion [conformance suite](../evals/compare-alternatives/compare-alternatives-conformance.README.md) and record concrete outcomes for your environment.

## Example

Comparing SQLite in-process storage against a managed queue service surfaces migration cost, local dev parity, rollback path, and the throughput threshold that should reopen the decision.

## Known limitations

Structured comparison only; numerical estimates or operational assumptions remain unverified until measured against a targeted prototype.

## FAQ

### Why forbid weighted numeric scoring tables?

Arbitrary 1–10 weights often disguise subjective preferences as math and hide irreversible failure modes behind a tiny score margin.

### What makes Option 0 mandatory in every comparison?

Without evaluating the current baseline, proposals routinely overlook low-cost local fixes to existing bottlenecks.

### Where is the current verification status tracked?

In the [registry record](../registry/entries/compare-alternatives.json) (`passing`, `L1/L2` structural and contract checks; live model benchmarks L3–L5 tracked separately; licensed [MIT](../LICENSE)).
