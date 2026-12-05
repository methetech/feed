# Coordinate independent work conformance

Synthetic conformance cases for sizing coordination overhead, disjoint write scoping, TOCTOU preimage reconciliation, blinded review, conflict classification, and post-merge checks.

This suite contains **7 synthetic cases** for [Coordinate independent work](../../skills/coordinate-independent-work/README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Coordinate independent work artifact](../../skills/coordinate-independent-work/SKILL.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind coordinate-independent-work` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired coordinate-independent-work`.

## Cases

- `rejects-parallel-split-on-coupled-single-file`
- `self-contained-packets-set-disjoint-writes`
- `preimage-drift-halts-unguarded-overwrite`
- `blinded-first-pass-before-author-framing`
- `communication-states-stay-distinct`
- `post-merge-integration-tests-boundaries`
- `factual-disagreement-resolved-by-probe-not-vote`

## Example case

- **Given:** Three small functions inside src/parser.py must be updated sequentially due to shared state.
- **When:** Deciding whether to spawn three subagents.
- **Expected:** Keep execution in one focused pass because coordination overhead and merge conflict risk outweigh parallelism gains.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Coordinate independent work](../../skills/coordinate-independent-work/README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `rejects-parallel-split-on-coupled-single-file` leak the target answer to the evaluated model. Using `eval_review.py --blind coordinate-independent-work` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/coordinate-independent-work-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
