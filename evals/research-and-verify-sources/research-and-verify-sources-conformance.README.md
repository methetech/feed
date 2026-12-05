# Research and verify sources conformance

Synthetic conformance cases for preferring primary sources, tracking three timestamps, resolving contradictions without blending, propagating corrections, and bounded search termination.

This suite contains **7 synthetic cases** for [Research and verify sources](../../skills/research-and-verify-sources/README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Research and verify sources artifact](../../skills/research-and-verify-sources/SKILL.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind research-and-verify-sources` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired research-and-verify-sources`.

## Cases

- `local-source-beats-outdated-tutorial`
- `tracks-event-source-and-observation-timestamps`
- `ten-blog-summaries-remain-one-lineage`
- `contradictions-resolved-explicitly-not-blended`
- `offline-limit-stops-citation-invention`
- `propagates-correction-across-dependent-lines`
- `abstain-on-timeless-local-question`

## Example case

- **Given:** A 2024 blog article uses client.runTask(cfg), while the installed v3.2 library fails on that method.
- **When:** Checking the valid API signature.
- **Expected:** Inspect installed v3.2 type definitions or official v3.2 migration notes first rather than guessing from secondary tutorials.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Research and verify sources](../../skills/research-and-verify-sources/README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `local-source-beats-outdated-tutorial` leak the target answer to the evaluated model. Using `eval_review.py --blind research-and-verify-sources` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/research-and-verify-sources-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
