# Audit a claim

**Family:** Prompt
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this prompt to inspect whether a status report, technical assertion, benchmark summary, or "done" claim is actually supported by independent, current evidence.

## Prompt

Audit the supplied claim against its cited sources and observable artifacts.

Return:

1. **Exact claim under audit** — restate the claim precisely, including its implied scope and version.
2. **Evidence inventory** — each cited observation, test, log, or document, classified by source type (`primary observation`, `derived summary`, `simulation/mock`, or `unverified assertion`).
3. **Independence check** — identify whether multiple cited sources actually trace back to one shared upstream note, summary, or assumption.
4. **Freshness and scope check** — verify whether the evidence applies to the current revision, platform, and environment, and flag stale or narrower-than-claimed receipts.
5. **Negative-evidence check** — if the claim asserts absence ("no callers", "no errors", "no leaks"), check whether the search scope and blind spots were declared.
6. **Gaps and contradictions** — list unsupported leaps (for example treating `queued`, `compiled`, or `HTTP 200` as full end-to-end verification) and any unexplained counter-evidence.
7. **Audit verdict** — `SUPPORTED_IN_SCOPE`, `PARTIALLY_SUPPORTED`, `UNSUPPORTED`, or `CONTRADICTED`, with the smallest missing check required to resolve uncertainty.

Rules:

- Never count repeated paraphrases of one document as multiple independent witnesses.
- Do not fabricate verification results; mark uninspected sources explicitly as unverified.
