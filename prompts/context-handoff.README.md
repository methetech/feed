# Context handoff

Create a continuation packet from observable state, active constraints, decisions, failed attempts, evidence, wake conditions, and an exact next action.

**Best for:** Handing a partially completed or context-compacted task to another agent or session. **When not to use:** Single-turn tasks that finish cleanly with no pending work or downstream consumer. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [context-handoff.md](context-handoff.md). Copy the native prompt into your agent session with the current task inputs.
2. Supply live observable state (files, diffs, test results, receipts) rather than relying on older summaries. Explicitly list failed attempts, active constraints, wake conditions for waiting items, and one exact next action; strip secrets and assumed authority.
3. Review the companion [conformance suite](../evals/context-handoff/context-handoff-conformance.README.md) and test whether a fresh session resumes without repeating failed paths or dropping constraints.

## Example

A handoff after an interrupted migration distinguishes the two applied schema files from the unrun backfill script, records why the earlier batch query timed out, preserves the read-only production constraint, and gives the exact verification command to run next.

## Known limitations

Prompt template only; handoff fidelity depends on the outgoing session supplying actual observed paths, commands, and constraints rather than reconstructed summaries.

## FAQ

### Should a handoff include hidden reasoning or raw logs?

No. Supply concise observable evidence, decisions, failed attempts, and pointers to authoritative artifacts rather than raw transcripts or hidden chain-of-thought.

### Does a handoff transfer permissions or approvals to the next session?

No. The next session must revalidate target identity and current authorization before executing effects.

### Is this a verified release?

This v1.0.0 artifact passes Level 1–2 structural, containment, disclosure, and contract verification (`passing`) in the released MIT catalog; runtime compatibility and live L3–L5 model benchmarks remain tracked separately and must not be inferred. Inspect the [registry record](../registry/entries/context-handoff.json) for current evidence and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
