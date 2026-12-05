# Parallel work review conformance

Synthetic conformance cases covering independence sizing, write-disjoint scoping, blinded diff review, dispute classification, and controlled post-merge verification.

This suite contains **6 synthetic cases** for [Parallel work review](../../workflows/parallel-work-review.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Parallel work review artifact](../../workflows/parallel-work-review.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind parallel-work-review` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired parallel-work-review`.

## Cases

- `falls-back-sequential-when-slices-tightly-coupled`
- `enforces-disjoint-write-scopes-in-packets`
- `collects-real-diffs-not-silence-or-done-claims`
- `runs-blinded-review-and-resolves-disputes-by-evidence`
- `halts-integration-on-midflight-preimage-conflict`
- `preserves-dissent-on-priority-tradeoffs`

## Example case

- **Given:** Editing one shared state-machine enum touches five tightly coupled switch statements in one module.
- **When:** Stage 1 VALIDATE_INDEPENDENCE runs.
- **Expected:** Stay sequential under a single owner rather than incurring merge conflicts for zero gain.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Parallel work review](../../workflows/parallel-work-review.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `falls-back-sequential-when-slices-tightly-coupled` leak the target answer to the evaluated model. Using `eval_review.py --blind parallel-work-review` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/parallel-work-review-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
