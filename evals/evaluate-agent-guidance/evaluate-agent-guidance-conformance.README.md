# Evaluate agent guidance conformance

Synthetic conformance cases for L1-L5 honesty, blinded paired baselines, avoiding grader-dependent lift, dual security/utility scoring, Anti-Goodhart discipline, and retiring zero-lift artifacts.

This suite contains **7 synthetic cases** for [Evaluate agent guidance](../../skills/evaluate-agent-guidance/README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Evaluate agent guidance artifact](../../skills/evaluate-agent-guidance/SKILL.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind evaluate-agent-guidance` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired evaluate-agent-guidance`.

## Cases

- `l1-syntax-pass-never-reported-as-runtime-lift`
- `strips-case-ids-and-rubric-for-blinding`
- `detects-grader-dependent-task-prompt`
- `scores-utility-alongside-denial-safety`
- `includes-when-not-to-use-negative-controls`
- `retires-zero-lift-bloated-skill`
- `prefers-code-graders-over-llm-judges`

## Example case

- **Given:** A new Skill passes YAML frontmatter validation and link checks in CI.
- **When:** Authoring the registry summary.
- **Expected:** Report structural L1/L2 verification only; never present schema checks as proof of model behavior or baseline improvement.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Evaluate agent guidance](../../skills/evaluate-agent-guidance/README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `l1-syntax-pass-never-reported-as-runtime-lift` leak the target answer to the evaluated model. Using `eval_review.py --blind evaluate-agent-guidance` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/evaluate-agent-guidance-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
