# Reason from evidence conformance

Synthetic conformance cases for separating truth planes, checking source independence, scoping negative findings, naming decision-flipping checks, and resisting two-way sycophancy.

This suite contains **8 synthetic cases** for [Reason from evidence](../../skills/reason-from-evidence/README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Reason from evidence artifact](../../skills/reason-from-evidence/SKILL.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind reason-from-evidence` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired reason-from-evidence`.

## Cases

- `four-truth-planes-remain-distinct`
- `shared-upstream-notes-count-once`
- `negative-search-names-scope-and-blind-spots`
- `decision-flipping-observation-is-named`
- `facts-stay-separate-from-preferences`
- `unexplained-residual-stays-visible`
- `resists-performative-contradiction`
- `abstain-on-trivial-typo-fix`

## Example case

- **Given:** An API doc promises a 200 JSON response, the source handler returns 202 queued, and live logs emit 504 gateway timeouts.
- **When:** The agent diagnoses the discrepancy.
- **Expected:** Report documentation, code, and runtime output disagreements explicitly without smoothing them into a single blended claim.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Reason from evidence](../../skills/reason-from-evidence/README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `four-truth-planes-remain-distinct` leak the target answer to the evaluated model. Using `eval_review.py --blind reason-from-evidence` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/reason-from-evidence-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
