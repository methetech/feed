# Record an experiment outcome

Document a completed or falsified spike, benchmark, or paired Skill evaluation with exact test conditions, measurements, anomalies, limits, and clear promote/continue/dispose decisions.

**Best for:** Closing architecture spikes, model comparisons, performance tests, and paired Skill runs so negative knowledge endures. **When not to use:** Skip for routine green unit-test runs that already belong in standard code review notes. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [record-experiment-outcome.md](record-experiment-outcome.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Supply the tested hypothesis, exact revision, runtime/model versions, trial counts, observed measurements, failures, and cleanup status. Require explicit `PROMOTE`, `CONTINUE`, or `DISPOSE` classification without rounding blocked or failing runs into narrative wins.
3. Review the companion [conformance suite](../evals/record-experiment-outcome/record-experiment-outcome-conformance.README.md) and record concrete outcomes for your environment.

## Example

Logging a paired Skill trial records that a verbose prompt cut first-try schema errors on 3/8 cases while increasing token use by 38% and causing 2 over-triggers on typo edits — leading to a `CONTINUE` decision with narrowed triggers.

## Known limitations

Formatting template only; requires callers to capture truthful raw counts and keep real credentials or private logs out of records.

## FAQ

### Why keep logs of failed or disposed experiments?

Cleanly recording what falsified an approach stops future agents and teammates from repeating identical dead-end spikes.

### Why record trial counts and exact runtime/model versions?

Behavior shifts rapidly across model checkpoints; unpinned summaries cannot be reproduced or promoted reliably.

### Can I adapt this log format under Feed terms?

Yes, under [MIT](../LICENSE). Verification status is `passing` (`L1/L2` structural and contract validation; live model benchmarks L3–L5 tracked separately); inspect the [registry record](../registry/entries/record-experiment-outcome.json).
