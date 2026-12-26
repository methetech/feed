# Audit a claim

Audit a technical status report, completion claim, compatibility note, or benchmark assertion against primary sources, lineage independence, freshness, and exact scope.

**Best for:** Checking PR readiness summaries, incident root-cause reports, benchmark claims, and handoff completion packets. **When not to use:** Unnecessary when you are already reading raw primary test output directly for a single local line fix. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [audit-claim.md](audit-claim.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Provide the exact claim being asserted plus cited logs, diffs, or summaries. Require source classification (`primary observation`, `derived summary`, `simulation/mock`, `unverified assertion`), lineage deduplication, stage separation (`queued` vs. `verified` vs. `live`), and a concrete verdict.
3. Review the companion [conformance suite](../evals/audit-claim/audit-claim-conformance.README.md) and record concrete outcomes for your environment.

## Example

An audit flags that three cited docs repeat one screenshot from a staging run, while production migration tests were never run after the final schema rename.

## Known limitations

Audit accuracy depends on primary artifacts actually being supplied or inspectable; inaccessible files stay marked `unverified`.

## FAQ

### Why count three citing documents as one source lineage?

Repeated paraphrases inherit any error or omission from their shared upstream note and do not constitute independent corroboration.

### How should an audit handle blocked or skipped test checks?

Blocked or missing checks must stay `unverified` or `PARTIALLY_SUPPORTED` rather than being rounded up to a pass.

### Does Feed license this prompt for commercial team workflows?

Yes. Original material is under [MIT](../LICENSE); current verification is `passing` (`L1/L2` structural and contract validation; live model benchmarks L3–L5 remain tracked separately). Inspect the [registry record](../registry/entries/audit-claim.json).
