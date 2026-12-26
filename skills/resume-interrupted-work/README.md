# Resume interrupted work

Safely resume long-running, interrupted, or context-compacted work by verifying live canonical state first, preserving active constraints and failed attempts, and reconciling uncertain outcomes before acting.

**Best for:** Picking up work after a chat reset, context compaction, handoff packet, session timeout, or multi-day branch pause. **When not to use:** Brand-new, self-contained tasks with no prior handoff, compacted history, or live uncommitted state. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory intact when installing through your runtime's Agent Skills mechanism.
2. Give the agent the handoff packet or compacted summary alongside access to the live workspace. Expect it to verify live diffs, receipts, and active constraints first, avoid repeating recorded failed attempts, and reconcile uncertain operations before retrying.
3. Test the companion [conformance suite](../../evals/resume-interrupted-work/resume-interrupted-work-conformance.README.md) with synthetic handoff-vs-live-state drift scenarios.

## Example

A compacted summary claims "API wiring finished; ready to deploy," but live git status and test output reveal the refresh-token integration test was never run and an earlier user constraint prohibits production deployment. The agent reports the drift and runs only the missing local test.

## Known limitations

If the workspace has no durable logs, diffs, or handoff records, the Skill can surface what is unknown but cannot reconstruct vanished unpersisted state.

## FAQ

### Why read live repository state before reading old chat transcripts?

Because compacted summaries and long transcripts are lossy and go stale quickly. Live files, git status, diffs, test outputs, and operation receipts are authoritative for what actually landed.

### Why are active constraints called out separately during resumption?

Empirical context-compaction studies show that operating constraints (such as read-only scope or forbidden actions) are dropped more easily than feature descriptions, leading to unsafe continuation.

### Does a handoff carry over approvals or credentials from the earlier session?

No. Target identity and effective permissions must be revalidated in the current session before performing any mutating action.

### Can I reuse this Skill in my own workflow or product?

Yes, under Feed's [MIT license](../../LICENSE); retain the [bundled MIT notice](LICENSE) when copying the directory. See [the registry record](../../registry/entries/resume-interrupted-work.json) for current status.
