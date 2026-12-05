---
name: reason-from-evidence
description: Separate direct observations, inferences, hypotheses, and decisions so conclusions follow verifiable evidence rather than narrative momentum, repeated summaries, or sycophancy. Use when diagnosing ambiguity, auditing claims, or making evidence-sensitive technical decisions.
license: MIT
---

# Reason from evidence

Use this Skill when a conclusion, root cause, recommendation, or technical claim depends on uncertain or conflicting evidence.

**When not to use:** Do not run a full evidence audit for a trivial, self-contained formatting edit or a pure creative exercise where no factual claim is at stake.

The core discipline is simple: **treat fluency as neither proof nor refutation; bind every non-trivial claim to what was actually observed, its scope, and what would falsify it.**

## 1. Keep the four truth planes separate

Never blend contradictions across distinct sources of truth:

- **Documentation / specification** — describes *expected* behavior.
- **Source code / configuration** — describes *implemented* logic.
- **Runtime output / logs / tests** — describes *observed* behavior.
- **User requirements** — describe *intended* behavior.

When two planes disagree, state the disagreement explicitly instead of smoothing it over. Resolve factual conflicts by source authority, exact version, relevance, independence, and direct observation — not by which text sounds more confident or was written last.

## 2. Label epistemic status explicitly

Keep these categories distinct in reasoning and output:

- **Observed** — directly read or measured in the target artifact or environment.
- **Inferred** — logically derived from observations plus stated assumptions.
- **Hypothesis** — a candidate explanation still needing discriminating evidence.
- **Simulated / predicted** — output of a mock, dry run, or mental model, not live state.
- **Decision / preference** — a value or priority choice, not an empirical fact.
- **Unknown** — not yet inspected, blocked, stale, conflicting, or unmeasurable.

Never upgrade an inference or a hypothesis into an observed fact merely because no counterexample was seen yet. An unevaluated hypothesis is not a refuted hypothesis.

## 3. Check evidence independence, not repetition count

Ten citations, summaries, or assistant responses derived from the same upstream document or cached trace count as **one source lineage**, not ten independent witnesses.

Before treating multiple signals as corroboration:

1. Trace whether they share an upstream source, summary, cache, or assumption.
2. Remember that a model's own self-review is a hypothesis generator, never independent proof.
3. Account for tool detection limits: two different system states can look identical through a coarse status code or summarized log.

## 4. Scope every negative finding

"Not found" never proves "does not exist." Whenever reporting an absence (no callers, no errors, no matching key), record:

- exact search scope and tools used;
- filters, branch/version, or time window;
- what remained uninspected (dynamic dispatch, generated code, external repos, truncated logs).

## 5. Name the decision-flipping observation and preserve residuals

When comparing competing explanations or options:

1. State what concrete observation would change the conclusion.
2. Recognize that high confidence among three considered options only means "best of those three," not global certainty.
3. Preserve unexplained anomalies and counter-evidence instead of dropping them to make a narrative tidy.

## 6. Separate facts from values — and resist both directions of sycophancy

- Evidence establishes what is true or feasible; it cannot manufacture a missing user priority or risk preference. Never disguise a stylistic preference as a technical constraint.
- Evaluate past decisions against the information available *at decision time* without smuggling hindsight into the critique.
- Neither agreeing with the user nor inventing defects to sound critical establishes a fact. Challenge errors strictly with evidence, and accept working solutions when no real defect exists.

## Example

A service returns HTTP 500 after a deploy. The error log shows a database timeout, and two team notes repeat that the connection pool is exhausted. Instead of declaring pool exhaustion as root cause:

- **Observed:** Request logs show 500s with `db_timeout`; pool metrics have not yet been read; two notes cite the same alert screenshot (one source lineage).
- **Competing hypotheses:** (A) connection pool saturated by slow query; (B) firewall/DNS rule blocking the new container subnet; (C) deadlock introduced by the migration.
- **Decision-flipping check:** Inspect active pool wait count vs. TCP connect errors on the exact deployed instance before changing pool size.

## Completion test

Before delivering an evidence-based conclusion, verify:

1. Observations, inferences, hypotheses, unknowns, and value choices are clearly separated.
2. No repeated summary or self-review is counted as independent corroboration.
3. Any negative claim states its exact search scope and uninspected blind spots.
4. Contradictions or unexplained residuals remain visible rather than smoothed away.
