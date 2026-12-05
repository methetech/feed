# Record an experiment outcome

**Family:** Prompt
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this prompt to document a technical spike, benchmark, or paired Skill evaluation so future sessions learn from both successes and failures without repeating dead ends.

## Prompt

Record the outcome of the completed or stopped experiment in a concise, reusable engineering log.

Include:

1. **Hypothesis** — the exact falsifiable claim tested and what result would confirm or refute it.
2. **Exact test conditions** — target revision, environment, runtime/model version, dataset/fixtures, trial count, and whether inputs were blinded or compared against a baseline.
3. **Observed results** — concrete measurements, pass/fail/blocked counts, diffs, and cost/latency observations (never rounded into narrative success).
4. **Negative findings and anomalies** — what failed, what did not work, and any unexplained residuals or confounders.
5. **Scope and validity limits** — what this experiment does **not** prove (untested platforms, small sample size, synthetic-only inputs).
6. **Decision and next action** — `PROMOTE`, `CONTINUE`, or `DISPOSE`, with cleanup status for temporary fixtures and explicit conditions that would justify re-testing later.

Rules:

- Preserve failed and inconclusive experiments honestly; a cleanly falsified hypothesis is valuable negative knowledge.
- Do not include credentials, secrets, raw private user data, or unreviewed production logs.
- Keep decision quality (what was reasonable given pre-experiment evidence) distinct from outcome luck.
