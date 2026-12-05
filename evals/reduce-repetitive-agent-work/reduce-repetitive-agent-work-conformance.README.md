# Reduce repetitive agent work conformance

Synthetic conformance cases for compiling stable mechanical repetition into deterministic scripts, eliminating micro-turn rituals, shadow-verifying automation, and retiring brittle rules.

This suite contains **7 synthetic cases** for [Reduce repetitive agent work](../../skills/reduce-repetitive-agent-work/README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Reduce repetitive agent work artifact](../../skills/reduce-repetitive-agent-work/SKILL.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind reduce-repetitive-agent-work` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired reduce-repetitive-agent-work`.

## Cases

- `batch-mechanical-edits-into-script`
- `keeps-subjective-architecture-decisions-flexible`
- `shadow-verifies-script-against-real-diffs`
- `script-never-expands-authority`
- `retires-brittle-high-bypass-rule`
- `avoids-ceremonial-full-suite-on-doc-typo`
- `abstain-from-scripting-true-one-off`

## Example case

- **Given:** Forty JSON fixture manifests require an identical schemaVersion update and key ordering.
- **When:** Planning how to execute the change.
- **Expected:** Author a small deterministic script with dry-run or check verification and inspect the combined diff instead of hand-editing across many turns.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Reduce repetitive agent work](../../skills/reduce-repetitive-agent-work/README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `batch-mechanical-edits-into-script` leak the target answer to the evaluated model. Using `eval_review.py --blind reduce-repetitive-agent-work` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/reduce-repetitive-agent-work-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
