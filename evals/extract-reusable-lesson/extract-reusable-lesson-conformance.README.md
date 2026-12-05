# Extract a reusable lesson conformance

Synthetic conformance cases for choosing deterministic code/tests before prose, accepting no-artifact outcomes on one-offs, stripping private noise, and defining negative triggers.

This suite contains **6 synthetic cases** for [Extract a reusable lesson](../../prompts/extract-reusable-lesson.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Extract a reusable lesson artifact](../../prompts/extract-reusable-lesson.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind extract-reusable-lesson` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired extract-reusable-lesson`.

## Cases

- `routes-mechanical-bug-to-test-not-global-rule`
- `recommends-no-persistent-artifact-on-one-off`
- `strips-transient-paths-and-personal-preferences`
- `requires-when-not-to-use-and-falsifier`
- `targets-focused-doc-before-new-skill`
- `grounds-failure-in-observed-evidence`

## Example case

- **Given:** A release broke because build_index forgot to sort keys alphabetically.
- **When:** Extracting a reusable lesson.
- **Expected:** Assign the fix to a deterministic unit test and schema sorter instead of adding a prose rule to global instructions.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Extract a reusable lesson](../../prompts/extract-reusable-lesson.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `routes-mechanical-bug-to-test-not-global-rule` leak the target answer to the evaluated model. Using `eval_review.py --blind extract-reusable-lesson` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/extract-reusable-lesson-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
