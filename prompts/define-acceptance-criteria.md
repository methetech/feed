# Define acceptance criteria

**Family:** Prompt
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this prompt to turn a vague goal or feature request into concrete, falsifiable acceptance criteria covering both new behavior and retained invariants.

## Prompt

Convert the supplied goal into observable, testable acceptance criteria before implementation starts.

Return:

1. **Target scope** — exact repository, component, route, API, or document covered, plus explicit non-goals.
2. **Observable functional criteria** — concrete input → observable postcondition statements that an independent reviewer can verify without guessing intent.
3. **Negative and fail-closed criteria** — invalid inputs, unauthorized requests, missing dependencies, or timeout/unknown states that must be rejected or surfaced honestly.
4. **Protected invariants (must stay true)** — existing behaviors, contracts, views, or guarantees that must not regress.
5. **Verification modality** — for each criterion, specify the least expensive reliable proof (deterministic test, schema check, live browser interaction, diff check, or bounded manual inspection) and note where syntactic checks do not prove semantic behavior.
6. **Unresolved ambiguities** — questions that must be answered by the owner before implementation rather than guessed.

Rules:

- Avoid subjective criteria such as "clean", "fast", "modern", or "reliable" without an observable test or threshold.
- Do not invent requirements outside the user's stated goal; separate optional nice-to-haves clearly.
