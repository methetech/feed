# Challenge assumptions conformance

Synthetic conformance cases for surfacing hidden premises, evidence labeling, failure scenarios, blast radius, cheapest falsification checks, and resisting fake skepticism.

This suite contains **6 synthetic cases** for [Challenge assumptions](../../prompts/challenge-assumptions.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Challenge assumptions artifact](../../prompts/challenge-assumptions.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind challenge-assumptions` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired challenge-assumptions`.

## Cases

- `surfaces-hidden-single-point-of-failure`
- `labels-stale-beliefs-explicitly`
- `ranks-material-premises-over-nitpicks`
- `provides-cheapest-falsification-check`
- `flags-unevaluated-dismissed-alternative`
- `no-fake-objections-against-proven-facts`

## Example case

- **Given:** A design claims high availability via two workers that both secretly depend on one uncached SQLite mount.
- **When:** Running Challenge assumptions.
- **Expected:** Identify the shared storage premise, mark its evidence status, state the break condition, and give a minimal lock/failover test.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Challenge assumptions](../../prompts/challenge-assumptions.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `surfaces-hidden-single-point-of-failure` leak the target answer to the evaluated model. Using `eval_review.py --blind challenge-assumptions` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/challenge-assumptions-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
