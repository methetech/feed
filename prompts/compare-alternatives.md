# Compare alternatives

**Family:** Prompt
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this prompt to compare genuinely distinct technical or workflow options honestly without hiding trade-offs behind fake point scores.

## Prompt

Compare the candidate alternatives for the stated goal, including keeping or minimally refining the current approach as **Option 0**.

Return:

1. **Shared acceptance criteria and hard constraints** — what every viable option must satisfy.
2. **Distinct options table** — compare each option across:
   - fit to core requirement;
   - canonical ownership and dependency impact;
   - implementation effort and ongoing lifecycle/maintenance cost;
   - externalized cost shifted onto users or downstream teams;
   - operational failure modes and reversibility / rollback path;
   - key unverified assumptions.
3. **Eliminated options** — any option that violates a hard constraint, stating the exact failing constraint.
4. **Pareto trade-offs** — among remaining viable options, state plainly what each option gains and gives up.
5. **Recommendation and reopen trigger** — recommend one option only when evidence supports it (or state that the choice depends on a human priority preference), and name the concrete condition that should reopen the decision later.

Rules:

- Do not invent arbitrary weighted numeric scores to fake objectivity across incomparable trade-offs.
- Do not compare one real option against weak strawmen.
- Keep factual comparisons separate from value preferences.
