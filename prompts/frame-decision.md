# Frame a decision

**Family:** Prompt
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this prompt before evaluating solutions so the decision problem, constraints, reversibility, and valid non-intervention options are explicit.

## Prompt

Frame the decision problem before recommending a solution. Treat the initial problem statement as a falsifiable claim rather than an unquestioned premise.

Return:

1. **Decision statement** — one precise sentence naming what choice is actually being made and who owns the decision.
2. **Observed evidence vs. assumed problem** — what concrete evidence establishes that a change is needed, and what parts of the framing are still unverified assumptions.
3. **Hard constraints vs. negotiable preferences** — list non-negotiable boundaries (security, contracts, data safety, deadlines, budget) separately from preferences.
4. **Protected invariants** — existing behaviors, interfaces, or guarantees that must remain true after the decision.
5. **Reversibility class** — whether the choice is cheaply reversible locally, reversible via staged rollback, or effectively irreversible.
6. **Valid candidate set** — at least two distinct approaches plus explicit consideration of **doing nothing / keeping the current system** or **waiting for one small reversible probe**.
7. **Decision-flipping information** — the smallest missing observation that would change which option is best.
8. **Out-of-scope adjacent items** — related issues noticed during framing that should stay separate.

Rules:

- Do not smuggle a preferred solution into the problem statement.
- Do not invent missing user priorities or disguise preferences as hard constraints.
- If the framing itself appears to target the wrong problem, say so plainly with evidence.
