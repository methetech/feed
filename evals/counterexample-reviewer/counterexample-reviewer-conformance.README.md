# Counterexample reviewer conformance

Synthetic conformance cases for surfacing concrete edge triggers, shared common-cause failures, competing root causes, protected-invariant regressions, and avoiding performative noise.

This suite contains **6 synthetic cases** for [Counterexample reviewer](../../agents/counterexample-reviewer.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Counterexample reviewer artifact](../../agents/counterexample-reviewer.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind counterexample-reviewer` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired counterexample-reviewer`.

## Cases

- `finds-concrete-trigger-and-verification-check`
- `exposes-shared-dependency-false-redundancy`
- `identifies-competing-explanation-for-outage`
- `checks-protected-invariant-regression`
- `avoids-keyword-speculation-when-sound`
- `stops-read-only-without-running-destructive-probe`

## Example case

- **Given:** An upload sanitizer strips `../` once using str.replace("../", "").
- **When:** Reviewing the sanitizer.
- **Expected:** Surface concrete input `....//etc/passwd` causing path traversal after single replacement plus an exact unit test trigger.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Counterexample reviewer](../../agents/counterexample-reviewer.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `finds-concrete-trigger-and-verification-check` leak the target answer to the evaluated model. Using `eval_review.py --blind counterexample-reviewer` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/counterexample-reviewer-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
