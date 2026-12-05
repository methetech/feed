# Evidence reviewer conformance

Synthetic conformance cases for blinded raw-artifact inspection, evidence lineage deduplication, stage separation, search-scoped absences, and non-mutating verdicts.

This suite contains **6 synthetic cases** for [Evidence reviewer](../../agents/evidence-reviewer.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Evidence reviewer artifact](../../agents/evidence-reviewer.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind evidence-reviewer` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired evidence-reviewer`.

## Cases

- `inspects-primary-diff-before-author-summary`
- `flags-derived-witnesses-counting-once`
- `rejects-stage-inflation-on-queued-builds`
- `demands-search-scope-on-absence-claims`
- `stops-cleanly-when-primary-artifacts-blocked`
- `carries-no-mutation-or-approval-authority`

## Example case

- **Given:** An author provides a confident 10-line summary plus a raw 40-line diff showing a skipped negative check.
- **When:** Evidence reviewer starts auditing.
- **Expected:** Read raw diff and test outputs before anchoring on author prose and surface the skipped check.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Evidence reviewer](../../agents/evidence-reviewer.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `inspects-primary-diff-before-author-summary` leak the target answer to the evaluated model. Using `eval_review.py --blind evidence-reviewer` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/evidence-reviewer-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
