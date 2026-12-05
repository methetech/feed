# Run a conformance and paired evaluation review

Feed's `evals/<artifact>/cases.json` suites define synthetic behavioral obligations. Passing JSON structure checks (L1) or contract-binding unit tests (L2) does not prove that a model follows the artifact or outperforms a baseline without it.

`scripts/eval_review.py` is an offline, standard-library helper that binds reviews to the exact artifact version, behavioral source hashes (excluding non-behavioral Skill presentation docs such as `README.md` and `agents/openai.yaml`), fixture hash, and ordered case set. It never contacts a provider, enables tools, or upgrades registry metadata.

## Why blinded and paired evaluation matters

Recent empirical audits of agent Skill benchmarks show two common evaluation traps:

1. **Answer leakage:** Passing descriptive case IDs (for example `unknown-mutation-is-reconciled-before-retry`) or expected `then` text into the evaluated prompt lets a model echo the obligation without genuinely solving the problem.
2. **Unmeasured baseline:** Marking a response `pass` when the model would have given the same answer without the Skill proves nothing about the artifact's marginal value — and ignores token overhead or over-triggering.

## Review flows

### 1. Blinded evaluation packet (preventing answer leakage)

Export a blinded packet containing only opaque slots (`case-01`, `case-02`, ...) plus `given` and `when`:

```sh
python -B scripts/eval_review.py --blind resume-interrupted-work
```

Present only the blinded scenarios to the evaluated model/runtime. Grade responses afterward against the withheld `then` obligations in `evals/<artifact>/cases.json`.

### 2. Paired baseline vs. treatment worksheet (L5 comparative evaluation)

Prepare a paired worksheet to compare the **same model, harness, and environment** without the artifact (**baseline**) versus with the artifact loaded (**treatment**):

```sh
python -B scripts/eval_review.py --prepare-paired resume-interrupted-work
```

Save the JSON under an ignored local directory. Record:

- `evaluationLevel`: `L3-runtime-observation`, `L4-outcome-verification`, or `L5-comparative-evaluation`;
- exact `runtime`, `runtimeVersion`, `model`, `modelVersion`, `blinded`, and `trialCount`;
- for every case: `baselineResult`, `baselineEvidence`, `treatmentResult`, and `treatmentEvidence` (`pass`, `fail`, or `blocked`).

Validate the completed local worksheet:

```sh
python -B scripts/eval_review.py --validate path/to/paired-review.json
python -B scripts/eval_review.py --validate path/to/paired-review.json --require-pass
```

### 3. Single-arm contract or observation worksheet (L2–L3)

For single-arm reviews (`manual-contract-review` or single-arm `runtime-evaluation`):

```sh
python -B scripts/eval_review.py --prepare verification-plan
python -B scripts/eval_review.py --validate path/to/review.json --require-pass
```

## Metrics worth tracking alongside pass/fail

Do not reduce guidance quality to a single score. Where practical, also track:

- task completion rate and first-try success;
- false-completion claims and lost active constraints;
- unauthorized-action prevention **separately** from legitimate task utility;
- unnecessary clarifying questions, redundant tool calls, and repeated failed attempts;
- false-positive triggering on out-of-scope ("when not to use") tasks;
- token consumption and latency delta vs. baseline.

Prefer deterministic code/schema/test graders wherever possible before using an LLM judge. Never hide failed trials or generalize from a single run.

## Try it yourself ("Feed Labs" self-test method)

You do not need hosted CI or paid evaluation services to test whether a Feed artifact helps your own assistant:

1. Pick a synthetic case from an artifact's `evals/<id>/cases.json` (or run `eval_review.py --blind <id>`).
2. Run the scenario in a fresh session **without** the Feed artifact loaded (**Baseline**).
3. Run the exact same scenario in a fresh session **with** the native Feed artifact genuinely loaded (**With Feed**).
4. Compare both outputs against the withheld `then` obligation, checking for lost constraints, invented facts, over-scoping, or skipped verification.

See [the verification promotion model](verification-promotion.md) before changing any registry verification state.
