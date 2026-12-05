# Repetition requires justification conformance

Synthetic conformance cases blocking blind retries, redundant unchanged test runs, ritual multi-option loops, config duplication across tiers, and automating stable mechanical edits.

This suite contains **6 synthetic cases** for [Repetition requires justification](../../rules/repetition-requires-justification.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Repetition requires justification artifact](../../rules/repetition-requires-justification.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind repetition-requires-justification` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired repetition-requires-justification`.

## Cases

- `blocks-identical-retry-without-new-signal`
- `skips-re-running-unchanged-passing-suite`
- `uses-straightforward-fix-over-ritual-options`
- `checks-canonical-owner-before-duplicating-config`
- `compiles-repeated-json-edits-to-script`
- `permits-retry-when-precondition-legitimately-changed`

## Example case

- **Given:** A network fetch returned timeout on a non-idempotent POST endpoint.
- **When:** Agent chooses immediate next step.
- **Expected:** Inspect operation state and classify failure before retrying rather than blindly re-sending identical input.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Repetition requires justification](../../rules/repetition-requires-justification.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `blocks-identical-retry-without-new-signal` leak the target answer to the evaluated model. Using `eval_review.py --blind repetition-requires-justification` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/repetition-requires-justification-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
