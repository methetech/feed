# Scope and prioritize work

Right-size engineering work to the user's real goal by calibrating exploration, verification, and reversibility while preventing scope creep, ritual busywork, and sunk-cost drift.

**Best for:** Ambiguous, multi-part, or open-ended engineering requests that risk over-engineering or silent scope expansion. **When not to use:** Single, unambiguous, low-risk local edits (such as a one-line typo or pinned unit test fix) where scoping ceremony would only add overhead. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory intact when installing through your runtime's Agent Skills mechanism.
2. Provide the user request, constraints, and existing repository context. Expect the agent to separate direct steps from adjacent discoveries, protect pre-existing invariants, and match effort to uncertainty and reversibility.
3. Evaluate the companion [conformance suite](../../evals/scope-and-prioritize-work/scope-and-prioritize-work-conformance.README.md) on both over-scoping traps and routine edits where the Skill should stay lightweight.

## Example

Asked to align a checkout button, the agent fixes the layout and verifies desktop/mobile checkout behavior while recording an unrelated legacy CSS cleanup as a separate optional follow-up instead of refactoring the entire stylesheet.

## Known limitations

Scoping guidance cannot enforce repository write permissions or approval gates; irreversible actions still depend on host-level authorization controls.

## FAQ

### When is "do nothing" or "wait" an acceptable outcome?

Whenever auditing the problem frame shows no real defect, missing decision-critical evidence, or a higher risk from premature intervention than from gathering a small reversible observation first.

### Why distinguish hard constraints from negotiable preferences?

Because collapsing preferences into hard constraints blocks valid simple solutions, while downgrading real constraints (like security or compatibility contracts) silently breaks protected behavior.

### Does this Skill let an agent make destructive changes without asking?

No. Reversible local work within existing authority can proceed cleanly, while irreversible, destructive, or out-of-scope actions always require explicit user approval.

### What license covers this Skill?

Original Feed material is licensed under [MIT](../../LICENSE); keep the [bundled MIT notice](LICENSE) with the directory. Inspect [the registry record](../../registry/entries/scope-and-prioritize-work.json) for current verification details.
