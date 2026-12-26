# Coordinate independent work

Split and merge parallel engineering or review work safely by sizing coordination overhead, preventing concurrent write collisions, blinding independent reviews, and verifying real completion before integration.

**Best for:** Multi-stream tasks, parallel subagents, separate branches/worktrees, and independent code or design reviews. **When not to use:** Small, tightly coupled, or single-file edits where splitting work adds more overhead and conflict risk than a single focused pass. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory intact when installing through your runtime's Agent Skills mechanism.
2. Apply it before delegating parallel slices or merging concurrent edits. Expect explicit write-scope partitioning, blinded first-pass review for high-impact changes, write-bound concurrency checks, and post-merge boundary verification.
3. Run the companion [conformance suite](../../evals/coordinate-independent-work/coordinate-independent-work-conformance.README.md) to test write-race protection and correlated-review detection.

## Example

For a release audit, Worker A inspects `src/api/` read-only, Worker B inspects `src/ui/` read-only, and a single coordinator reconciles both reports against actual files, applies scoped changes without overlapping writers, and runs cross-boundary integration checks.

## Known limitations

This Skill teaches coordination discipline; actual filesystem locking, branch isolation, and subagent permissions must be enforced by the host runtime or version control system.

## FAQ

### Why is a separate pre-write hash check not enough to prevent lost updates?

Because another editor or agent can modify the file between your hash check and your write (a time-of-check/time-of-use race). Safe concurrent mutation requires disjoint scopes or a write-bound guard such as a lock, compare-and-swap, or coordinated patch intake.

### Why blind an independent reviewer on the first pass?

Showing the reviewer the author's root-cause narrative up front anchors both parties to the same blind spots. Reading the raw diff and requirements first produces genuinely independent findings.

### Does splitting a task into four subagents guarantee four times the quality?

No. Parallelism helps only when slices are genuinely independent and marginal value exceeds handoff, merge, and verification overhead.

### What license applies to this Skill?

Original Feed material is covered by [MIT](../../LICENSE); preserve the [bundled MIT notice](LICENSE) when copying the directory. Inspect [the registry record](../../registry/entries/coordinate-independent-work.json) for current status.
