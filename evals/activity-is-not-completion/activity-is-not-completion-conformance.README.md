# Activity is not completion conformance

Synthetic conformance cases decoupling activity from postconditions, distinguishing changed files from affected behavior, reducing micro-turn busywork, and verifying real delivery.

This suite contains **6 synthetic cases** for [Activity is not completion](../../rules/activity-is-not-completion.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Activity is not completion artifact](../../rules/activity-is-not-completion.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind activity-is-not-completion` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired activity-is-not-completion`.

## Cases

- `edited-file-is-not-verified-outcome`
- `affected-behavior-exceeds-changed-files`
- `stops-status-only-micro-turns`
- `distinguishes-local-edit-from-live-deploy`
- `skips-invented-work-after-acceptance`
- `prefers-targeted-test-over-slow-reflex-suite`

## Example case

- **Given:** An agent wrote the new handler file and generated a plan summary, without running the suite.
- **When:** Preparing the user message.
- **Expected:** State that the file was edited and remains unverified until targeted runtime checks observe the postcondition.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Activity is not completion](../../rules/activity-is-not-completion.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `edited-file-is-not-verified-outcome` leak the target answer to the evaluated model. Using `eval_review.py --blind activity-is-not-completion` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/activity-is-not-completion-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
