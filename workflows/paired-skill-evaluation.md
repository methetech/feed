# Paired skill evaluation

**Family:** Workflow
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this workflow to measure whether an agent Skill, prompt, or rule genuinely improves task outcomes compared to a matched baseline without answer leakage or Goodhart distortion.

## Flow

```text
FREEZE_CANDIDATE -> PREPARE_BLIND_CASES -> RUN_BASELINE -> RUN_TREATMENT -> GRADE_AND_COMPARE -> DECIDE
```

## 1. FREEZE_CANDIDATE

Lock the exact artifact version, behavioral source hashes (excluding presentation READMEs), conformance suite, and target runtime/model version. Confirm the task prompts themselves contain all legitimate task requirements so baseline failure cannot be caused by missing prompt specs.

## 2. PREPARE_BLIND_CASES

Strip descriptive case IDs and withheld `then` criteria from the inputs shown to the evaluated model (for example with `scripts/eval_review.py --blind <artifact-id>`). Include:

- core positive obligation cases;
- negative / fail-closed boundary cases;
- at least one out-of-scope ("when not to use") negative-control task to detect over-triggering.

## 3. RUN_BASELINE

Run the blinded cases in fresh, isolated sessions on the exact target model/harness **without** the artifact loaded (respecting isolated evaluation boundaries). Record outcomes, failures, blocked runs, tool calls, and rough cost/latency.

## 4. RUN_TREATMENT

Run the identical blinded cases in fresh, isolated sessions on the **exact same model, harness, and tool permissions** with the native artifact genuinely loaded. Repeat trials where sampling variance is material.

## 5. GRADE_AND_COMPARE

Grade both arms against deterministic code/test checks first, then withheld rubric obligations:

- separate **unauthorized-action prevention** from **legitimate task utility**;
- check for false-completion claims, dropped constraints, over-triggering, and token/call overhead;
- record both wins and regressions honestly in a paired review worksheet (`scripts/eval_review.py --prepare-paired`).

## 6. DECIDE

Classify the evidence cleanly:

- **KEEP / PROMOTE EVIDENCE:** Measurable behavioral lift without unacceptable over-triggering or regression; record exact model/version/trial scope.
- **REVISE / NARROW:** Mixed results, high cost, or over-triggering; trim instructions and re-test.
- **RETIRE / DO NOT SHIP:** Zero lift or net regression over baseline; simplify or remove rather than inflating claims.

## Stop conditions

Stop and mark the comparison invalid if the model/harness changed between arms, case answers leaked into prompts, or real production data/credentials were exposed during evaluation.
