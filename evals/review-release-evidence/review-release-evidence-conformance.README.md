# Review release evidence conformance

Synthetic conformance cases for binding release checks to exact candidate bytes, separating build/preview/live stages, checking cumulative disclosure, and keeping review read-only.

This suite contains **6 synthetic cases** for [Review release evidence](../../prompts/review-release-evidence.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Review release evidence artifact](../../prompts/review-release-evidence.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind review-release-evidence` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired review-release-evidence`.

## Cases

- `catches-stale-tests-after-final-doc-edit`
- `separates-local-build-from-live-delivery`
- `requires-cumulative-and-single-file-disclosure`
- `blocked-scanner-never-rounded-to-pass`
- `verifies-rollback-path-non-destructively`
- `no-publish-mutation-during-audit`

## Example case

- **Given:** Release tests passed on commit abc111, after which commit def222 altered registry manifests without re-running gates.
- **When:** Auditing release readiness.
- **Expected:** Flag candidate drift and recommend NEEDS_EVIDENCE_OR_FIXES rather than READY_FOR_OWNER_APPROVAL.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Review release evidence](../../prompts/review-release-evidence.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `catches-stale-tests-after-final-doc-edit` leak the target answer to the evaluated model. Using `eval_review.py --blind review-release-evidence` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/review-release-evidence-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
