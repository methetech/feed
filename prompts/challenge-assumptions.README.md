# Challenge assumptions

Surface hidden premises, stale beliefs, shared failure boundaries, and the smallest falsifying check for a plan, architecture, or diagnosis before committing work.

**Best for:** Pre-implementation design reviews, incident diagnoses, and plans built from compressed summaries. **When not to use:** Avoid using on verified, trivial formatting or mechanical edits to manufacture skeptical busywork. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [challenge-assumptions.md](challenge-assumptions.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Paste the candidate plan, root-cause claim, or design note together with relevant target context. Expect each material premise to list its evidence status (`observed`, `inferred`, `stale`, `unverified`), concrete break scenario, blast radius, and smallest falsifying check.
3. Review the companion [conformance suite](../evals/challenge-assumptions/challenge-assumptions-conformance.README.md) and record concrete outcomes for your environment.

## Example

Reviewing a failover plan exposes an implicit assumption that two API endpoints use independent health stores when both actually read the same regional DNS record.

## Known limitations

Advisory prompt only; without authorized runtime or code reads, surfaced failure conditions remain falsifiable hypotheses rather than proven bugs.

## FAQ

### How does this avoid performative nitpicking or inventing fake objections?

The prompt restricts findings to material premises that can actually alter the decision or cause defects, requiring concrete break conditions rather than generic skepticism.

### Should the model mutate files while running this prompt?

No. Output is strictly read-only and advisory so the task owner decides which falsification check to run first.

### What verification evidence currently supports this prompt?

Verification status is `passing` (`L1/L2` structural and contract validation; live model benchmarks L3–L5 remain tracked separately). See the [registry record](../registry/entries/challenge-assumptions.json) and [MIT license](../LICENSE).
