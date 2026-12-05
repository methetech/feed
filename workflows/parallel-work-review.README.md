# Parallel work review

Five-stage workflow (`VALIDATE_INDEPENDENCE -> PARTITION_SCOPES -> EXECUTE_SLICES -> BLINDED_REVIEW -> INTEGRATE_AND_VERIFY`) for splitting and safely merging parallel workstreams.

**Best for:** Coordinating multi-file refactors, read-only multi-angle audits, or parallel subagents without lost updates or echo-chamber reviews. **When not to use:** Do not parallelize tightly coupled, single-file, or quick sequential edits where coordination overhead beats execution time. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [parallel-work-review.md](parallel-work-review.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Verify slice independence and single integration owner first; issue self-contained write-disjoint packets; collect real diffs/evidence; run blinded independent review before sharing producer summaries on high-risk slices; then merge cleanly under integration tests.
3. Review the companion [conformance suite](../evals/parallel-work-review/parallel-work-review-conformance.README.md) and record concrete outcomes for your environment.

## Example

Two subagents inspect backend API docs and frontend routes in disjoint read-only passes while one coordinator applies the synchronized contract update and runs end-to-end checks.

## Known limitations

Reference coordination flow; does not provide locking or branch isolation itself — callers must enforce write bounds in their workspace/runtime.

## FAQ

### How should disagreements between parallel workers be settled?

Classify disputes cleanly: test factual disagreements with a bounded check, align interface mismatches via shared schema contracts, and escalate user-priority trade-offs to the decision owner rather than voting.

### Why blind high-impact reviews?

Reviewers who inspect raw diffs and test logs before reading the author summary catch omitted assumptions far more reliably.

### How is this workflow verified?

Declarative `L1/L2` contract checks are `passing` (`tests/test_strategic_revision_verification.py`), [MIT-licensed](../LICENSE). See [registry](../registry/entries/parallel-work-review.json).
