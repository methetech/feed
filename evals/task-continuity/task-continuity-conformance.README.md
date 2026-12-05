# Task continuity conformance

Synthetic conformance cases verifying 8-member continuity Pack composition, live-state precedence over summaries, non-inheritance of prior approvals/secrets, and release gating.

This suite contains **6 synthetic cases** for [Task continuity](../../packs/task-continuity.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Task continuity artifact](../../packs/task-continuity.json).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind task-continuity` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired task-continuity`.

## Cases

- `composes-8-continuity-members-cleanly`
- `enforces-no-inherited-credentials-or-approvals`
- `live-canonical-state-beats-stale-handoff-notes`
- `preserves-clean-room-multi-session-scope`
- `allows-single-member-extraction-for-simple-handoff`
- `blocks-pack-release-on-partial-members`

## Example case

- **Given:** Validator checks `packs/task-continuity.json`.
- **When:** Checking references and registry.
- **Expected:** Resolve all 8 registered members with matching `useOrder`, exact registry `related` set, and `references-only` bounds.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Task continuity](../../packs/task-continuity.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `composes-8-continuity-members-cleanly` leak the target answer to the evaluated model. Using `eval_review.py --blind task-continuity` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/task-continuity-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
