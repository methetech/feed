# Decision quality

References-only Pack composing Feed Skills, prompts, rules, and read-only reviewer roles for framing problems, verifying primary sources, challenging assumptions, and comparing technical tradeoffs honestly.

**Best for:** High-stakes architectural choices, RFC reviews, claim audits, and technology comparisons where bad framing or echo chambers waste weeks. **When not to use:** Do not load all 11 members for routine local edits; pull only the specific prompt, Skill, or reviewer needed. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [decision-quality.json](decision-quality.json). Resolve member IDs in order from the registry and inspect each member independently.
2. Resolve member IDs in order from the registry (`frame-decision` -> `research-and-verify-sources` -> `reason-from-evidence` -> `challenge-assumptions` -> `compare-alternatives` -> `review-architecture-tradeoffs` -> `audit-claim` -> read-only reviewers -> rules). Keep each artifact standalone and non-widening.
3. Review the companion [conformance suite](../evals/decision-quality/decision-quality-conformance.README.md) and record concrete outcomes for your environment.

## Example

Evaluating whether to extract a microservice starts with `frame-decision` (including keeping the monolith as Option 0), checks primary load benchmarks, runs `review-architecture-tradeoffs`, and audits assumptions with `counterexample-reviewer`.

## Known limitations

References-only composition (`expandMemberAuthority: false`); all reviewer members are advisory and read-only, and all member artifacts are released at v1.0.0 under L1/L2 structural and contract verification while L3–L5 live model benchmarks remain tracked separately.

## FAQ

### Does adopting this Pack force running 11 heavy steps on small tasks?

No. Its own constraints specify loading only the relevant members for consequential decisions rather than injecting the full Pack indiscriminately.

### Do reviewer agents in this Pack gain merge or veto authority?

No. Both `evidence-reviewer` and `counterexample-reviewer` remain strictly read-only advisors.

### What does the v1.0.0 Pack release certify?

Declarative Pack structure, DAG closure, member resolution, release closure across all members, and non-widening contracts pass `L1/L2` (`tests/test_strategic_revision_verification.py` and `tests/test_v1_catalog_release_verification.py`) under [MIT](../LICENSE); live L3–L5 model benchmarks remain tracked separately. See [registry](../registry/entries/decision-quality.json).
