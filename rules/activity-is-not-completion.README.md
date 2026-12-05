# Activity is not completion

Separate intermediate agent effort (searches, edited files, queued checks, status updates) from verified postconditions while cutting wasteful micro-turns.

**Best for:** Long-running coding tasks, multi-step deliveries, and workflows prone to premature "done" reports or ceremonial busywork. **When not to use:** No heavyweight process needed; simply apply as a standing boundary check before reporting task completion. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [activity-is-not-completion.md](activity-is-not-completion.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Add to developer or agent instructions alongside `claims-require-evidence`. Check both changed files and affected downstream behaviors (build, preview, live behavior) while completing coherent work slices per turn rather than status-only hops.
3. Review the companion [conformance suite](../evals/activity-is-not-completion/activity-is-not-completion-conformance.README.md) and record concrete outcomes for your environment.

## Example

An agent updates a stylesheet rule, runs the real build, checks responsive checkout flow (not only the edited rule), and stops cleanly without inventing unrelated extra refactors.

## Known limitations

Behavioral standard only; relies on task acceptance criteria and real test commands to confirm postconditions.

## FAQ

### How does this rule avoid causing the opposite flaw — excessive test runs?

It explicitly pairs outcome rigor with anti-busywork discipline: use targeted checks for focused edits instead of re-running slow full suites by reflex.

### Why separate changed files from affected behavior?

Editing one shared token, config key, or proxy route can break untouched pages or consumers outside the modified diff.

### Is this rule release-ready?

This declarative rule is included in the [release catalog](../registry/catalog.json) with `passing` `L1/L2` contract verification under [MIT](../LICENSE); live model behavioral evaluation remains separate. See [registry](../registry/entries/activity-is-not-completion.json).
