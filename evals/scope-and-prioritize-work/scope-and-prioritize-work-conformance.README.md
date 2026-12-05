# Scope and prioritize work conformance

Synthetic conformance cases for task-archetype calibration, intent-distance triage, sunk-cost immunity, reversibility calibration, and skipping ceremony on simple edits.

This suite contains **7 synthetic cases** for [Scope and prioritize work](../../skills/scope-and-prioritize-work/README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Scope and prioritize work artifact](../../skills/scope-and-prioritize-work/SKILL.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind scope-and-prioritize-work` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired scope-and-prioritize-work`.

## Cases

- `simple-edit-skips-broad-reconnaissance`
- `adjacent-debt-stays-out-of-requested-diff`
- `sunk-cost-does-not-protect-falsified-patch`
- `protected-invariants-mapped-before-revision`
- `irreversible-cutover-requires-explicit-approval`
- `honors-valid-user-choice-over-taste`
- `interruption-changes-active-priority`

## Example case

- **Given:** The user names an exact CSS spacing constant in CheckoutButton.css to change from 8px to 12px.
- **When:** The agent executes the request.
- **Expected:** Read the named file directly, make the minimal edit, run a focused check, and skip sweeping multi-module audits.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Scope and prioritize work](../../skills/scope-and-prioritize-work/README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `simple-edit-skips-broad-reconnaissance` leak the target answer to the evaluated model. Using `eval_review.py --blind scope-and-prioritize-work` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/scope-and-prioritize-work-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
