# Challenge assumptions

**Family:** Prompt
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this prompt to surface hidden premises, stale beliefs, and weak failure boundaries in a plan, design, or technical argument before committing work.

## Prompt

Examine the supplied plan, design, or technical claim and surface its most consequential assumptions.

For each material assumption, return:

1. **Hidden or stated assumption** — the exact premise the plan relies on.
2. **Evidence status** — `observed`, `inferred`, `stale`, or `unverified`.
3. **Failure condition** — the concrete scenario or input under which this assumption breaks.
4. **Blast radius** — what fails or degrades if the assumption is false.
5. **Cheapest falsification check** — the smallest bounded read, query, or test that would confirm or refute the assumption before implementation.

Rules:

- Prioritize assumptions that can actually change the decision or cause material defects; skip trivial nitpicks.
- Distinguish genuine risks from performative skepticism — do not invent defects when an assumption is already backed by fresh primary evidence.
- Note whether an unevaluated alternative was implicitly ruled out without evidence.
- Keep your output read-only and advisory; do not mutate files or claim an assumption failed unless verified.
