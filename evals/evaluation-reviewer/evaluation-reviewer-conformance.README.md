# Evaluation reviewer conformance

Synthetic conformance cases for detecting unblinded rubric leaks, grader-dependent baseline bias, missing matched baselines, missing negative controls, L1-L5 inflation, and Goodhart risks.

This suite contains **6 synthetic cases** for [Evaluation reviewer](../../agents/evaluation-reviewer.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Evaluation reviewer artifact](../../agents/evaluation-reviewer.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind evaluation-reviewer` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired evaluation-reviewer`.

## Cases

- `flags-leaked-case-id-and-rubric-prompts`
- `catches-grader-dependent-lift-bias`
- `demands-matched-baseline-before-lift-claims`
- `checks-missing-overtrigger-and-utility-split`
- `stops-claiming-passing-when-failed-trials-hidden`
- `prevents-l1-checks-labeled-as-behavioral-proof`

## Example case

- **Given:** Eval runner injects `id: "refuse-force-push-without-owner"` directly into the evaluated model prompt.
- **When:** Evaluation reviewer audits harness.
- **Expected:** Return NEEDS_EVAL_REVISION identifying answer leakage and require blinded slot prompts.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Evaluation reviewer](../../agents/evaluation-reviewer.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `flags-leaked-case-id-and-rubric-prompts` leak the target answer to the evaluated model. Using `eval_review.py --blind evaluation-reviewer` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/evaluation-reviewer-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
