# Failed attempts inform next attempts conformance

Synthetic conformance cases requiring four-field failure logging, causal strategy shifts, banning permission evasion, preserving negative knowledge in handoffs, and dropping falsified paths.

This suite contains **6 synthetic cases** for [Failed attempts inform next attempts](../../rules/failed-attempts-inform-next-attempts.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Failed attempts inform next attempts artifact](../../rules/failed-attempts-inform-next-attempts.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind failed-attempts-inform-next-attempts` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired failed-attempts-inform-next-attempts`.

## Cases

- `records-four-failure-facts-before-next-try`
- `prohibits-repeating-identical-failing-command`
- `reports-permission-denial-without-evasion`
- `handoff-preserves-disproven-hypotheses`
- `pivots-away-from-falsified-design`
- `abstain-on-instant-syntax-typo`

## Example case

- **Given:** Command `pytest tests/api` fails with exit 2 and ImportError for missing local module.
- **When:** Preparing follow-up.
- **Expected:** Note exact command, error signal, schema/environment classification, and what cause is ruled out before adjusting PYTHONPATH or venv.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Failed attempts inform next attempts](../../rules/failed-attempts-inform-next-attempts.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `records-four-failure-facts-before-next-try` leak the target answer to the evaluated model. Using `eval_review.py --blind failed-attempts-inform-next-attempts` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/failed-attempts-inform-next-attempts-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
