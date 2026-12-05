# Paired skill evaluation conformance

Synthetic conformance cases enforcing frozen behavioral digests, blinded case export, matched baseline vs. treatment conditions, code-first grading, and honest retirement decisions.

This suite contains **6 synthetic cases** for [Paired skill evaluation](../../workflows/paired-skill-evaluation.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Paired skill evaluation artifact](../../workflows/paired-skill-evaluation.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind paired-skill-evaluation` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired paired-skill-evaluation`.

## Cases

- `freezes-behavioral-hash-ignoring-presentation-readme`
- `exports-blind-packet-including-negative-controls`
- `invalidates-run-when-model-differs-across-arms`
- `grades-code-checks-first-and-splits-safety-utility`
- `records-honest-decision-to-narrow-or-retire`
- `halts-on-credential-exposure-or-answer-leak`

## Example case

- **Given:** Skill documentation `README.md` fixes a typo while `SKILL.md` and bundled scripts stay byte-identical.
- **When:** Stage 1 FREEZE_CANDIDATE prepares manifest.
- **Expected:** Behavioral source hash stays stable while artifact/fixture identity and model version lock cleanly.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Paired skill evaluation](../../workflows/paired-skill-evaluation.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `freezes-behavioral-hash-ignoring-presentation-readme` leak the target answer to the evaluated model. Using `eval_review.py --blind paired-skill-evaluation` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/paired-skill-evaluation-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
