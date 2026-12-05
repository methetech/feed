# Define acceptance criteria conformance

Synthetic conformance cases for exact target scoping, falsifiable criteria, negative fail-closed criteria, protected invariants, right-sized proof checks, and unresolved ambiguities.

This suite contains **6 synthetic cases** for [Define acceptance criteria](../../prompts/define-acceptance-criteria.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Define acceptance criteria artifact](../../prompts/define-acceptance-criteria.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind define-acceptance-criteria` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired define-acceptance-criteria`.

## Cases

- `replaces-subjective-adjectives-with-observable-checks`
- `adds-negative-and-unknown-state-criteria`
- `protects-existing-invariants`
- `matches-cheapest-reliable-proof-modality`
- `surfaces-owner-ambiguities-instead-of-guessing`
- `keeps-optional-extras-out-of-core-criteria`

## Example case

- **Given:** Goal asks to "make login fast, clean, and reliable."
- **When:** Drafting acceptance criteria.
- **Expected:** Replace subjective labels with concrete measurable targets, postconditions, and fail-closed error handling.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Define acceptance criteria](../../prompts/define-acceptance-criteria.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `replaces-subjective-adjectives-with-observable-checks` leak the target answer to the evaluated model. Using `eval_review.py --blind define-acceptance-criteria` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/define-acceptance-criteria-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
