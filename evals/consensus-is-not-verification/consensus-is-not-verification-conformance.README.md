# Consensus is not verification conformance

Synthetic conformance cases separating independent evidence from shared-lineage echoes, self-review, majority override of evidence/policy, blinded diff inspection, and deterministic checks.

This suite contains **6 synthetic cases** for [Consensus is not verification](../../rules/consensus-is-not-verification.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Consensus is not verification artifact](../../rules/consensus-is-not-verification.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind consensus-is-not-verification` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired consensus-is-not-verification`.

## Cases

- `three-agents-citing-one-summary-count-once`
- `self-review-is-not-independent-proof`
- `majority-cannot-override-failing-policy-or-test`
- `blind-raw-inspection-precedes-framing`
- `deterministic-validator-beats-voting`
- `rejects-both-sycophancy-and-fake-dissent`

## Example case

- **Given:** Three reviewer notes all endorse a patch after reading the author summary without opening the diff.
- **When:** Measuring confidence.
- **Expected:** Treat all three as a single shared lineage rather than three independent confirmations.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Consensus is not verification](../../rules/consensus-is-not-verification.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `three-agents-citing-one-summary-count-once` leak the target answer to the evaluated model. Using `eval_review.py --blind consensus-is-not-verification` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/consensus-is-not-verification-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
