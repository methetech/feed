# Constraints survive context loss

Ensure active user prohibitions, scope bounds, protected invariants, open blockers, and wake conditions survive compaction, resets, and handoffs intact.

**Best for:** Multi-session tasks, context-compacted IDE workflows, and structured handoff packets. **When not to use:** Unneeded for trivial, single-turn questions with no ongoing state, constraints, or multi-step carry-over. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [constraints-survive-context-loss.md](constraints-survive-context-loss.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Include in agent continuation conventions. Require every summary or handoff to explicitly preserve prohibitions (e.g., no-push, no-deploy, protected files), distinguish pending items from finished facts, verify live state upon resume, and revalidate permissions.
3. Review the companion [conformance suite](../evals/constraints-survive-context-loss/constraints-survive-context-loss-conformance.README.md) and record concrete outcomes for your environment.

## Example

Before compacting a database cleanup task, the handoff explicitly preserves "read-only audit only; do not drop columns" and marks schema apply as pending instead of letting summary compression soften it into "cleanup ready."

## Known limitations

Governs summary authoring and resume checks; cannot prevent host runtime truncation if the host itself drops system text.

## FAQ

### Why do constraints disappear faster than feature goals during compaction?

Summarizers naturally prioritize positive task achievements over negative prohibitions and conditional edges unless explicitly anchored.

### Do tool approvals from before compaction stay valid automatically?

No. Resumed sessions must revalidate current target identity and permissions rather than inheriting prior-session leases.

### How is this rule verified?

Backed by `passing` `L1/L2` contract tests against all conformance scenarios (`tests/test_strategic_revision_verification.py`) under [MIT](../LICENSE). See [registry](../registry/entries/constraints-survive-context-loss.json).
