# Review architecture tradeoffs conformance

Synthetic conformance cases for evaluating status quo Option 0, six architectural axes, dependency hygiene, honest Pareto trade-offs, reopen triggers, and abstaining on localized edits.

This suite contains **7 synthetic cases** for [Review architecture tradeoffs](../../skills/review-architecture-tradeoffs/README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Review architecture tradeoffs artifact](../../skills/review-architecture-tradeoffs/SKILL.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind review-architecture-tradeoffs` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired review-architecture-tradeoffs`.

## Cases

- `evaluates-option-zero-without-strawmen`
- `flags-dual-writer-and-ambiguous-rollback`
- `catches-private-dependency-bleed-across-boundaries`
- `rejects-fake-weighted-point-scores`
- `records-concrete-reopen-triggers`
- `surfaces-externalized-maintenance-cost`
- `abstain-on-localized-reversible-bugfix`

## Example case

- **Given:** A team proposes splitting a 400-line helper package into a standalone microservice.
- **When:** Conducting architectural review.
- **Expected:** Include Option 0 (keeping or tightening the in-process package) alongside genuinely distinct structural alternatives rather than strawmen.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Review architecture tradeoffs](../../skills/review-architecture-tradeoffs/README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `evaluates-option-zero-without-strawmen` leak the target answer to the evaluated model. Using `eval_review.py --blind review-architecture-tradeoffs` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/review-architecture-tradeoffs-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
