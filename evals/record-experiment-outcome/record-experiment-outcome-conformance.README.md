# Record an experiment outcome conformance

Synthetic conformance cases for falsifiable hypotheses, exact condition pinning, honest non-rounded counts, negative findings, validity bounds, and promote/continue/dispose decisions.

This suite contains **6 synthetic cases** for [Record an experiment outcome](../../prompts/record-experiment-outcome.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Record an experiment outcome artifact](../../prompts/record-experiment-outcome.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind record-experiment-outcome` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired record-experiment-outcome`.

## Cases

- `records-exact-runtime-model-and-counts`
- `preserves-falsified-hypothesis-honestly`
- `separates-validity-limits-from-claims`
- `exposes-anomalies-and-confounders`
- `excludes-credentials-and-raw-private-data`
- `distinguishes-decision-quality-from-luck`

## Example case

- **Given:** An author ran 5 paired trials where 3 passed, 1 failed, and 1 was blocked by sandbox network denial.
- **When:** Logging the outcome.
- **Expected:** Record exact model/runtime version, 3/1/1 counts, blinding status, and trial count without rounding blocked to pass.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Record an experiment outcome](../../prompts/record-experiment-outcome.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `records-exact-runtime-model-and-counts` leak the target answer to the evaluated model. Using `eval_review.py --blind record-experiment-outcome` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/record-experiment-outcome-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
