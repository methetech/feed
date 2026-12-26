# Skill authoring and evaluation

References-only Pack composing Feed Skills, prompts, rule, reviewer roles, workflow, security policies, and evaluation preset for authoring portable agent artifacts and testing paired baseline-vs-treatment lift safely.

**Best for:** Teams authoring internal or open-source Skills, enforcing disclosure/install hygiene, and running blinded paired evaluations. **When not to use:** Unnecessary for one-off application coding tasks that do not author or benchmark reusable agent artifacts. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [skill-authoring-and-evaluation.json](skill-authoring-and-evaluation.json). Resolve member IDs in order from the registry and inspect each member independently.
2. Follow `useOrder`: confirm necessity via `extract-reusable-lesson` and `author-portable-agent-artifacts`, enforce `artifact-install-boundary`, `evaluation-output-isolation`, and `local-evaluation` in your harness, execute `paired-skill-evaluation`, audit with `evaluation-reviewer` and `public-artifact-reviewer`, and check release evidence.
3. Review the companion [conformance suite](../evals/skill-authoring-and-evaluation/skill-authoring-and-evaluation-conformance.README.md) and record concrete outcomes for your environment.

## Example

Before publishing a new team Skill, an author runs it through `paired-skill-evaluation` inside an isolated sandbox, audits case blinding with `evaluation-reviewer`, and clears `public-artifact-disclosure-review`.

## Known limitations

Composition contract only; actual test isolation and installer containment must be enforced by your runtime/harness.

## FAQ

### Does this Pack guarantee a newly authored Skill is safe to install externally?

No. `artifact-install-boundary` and `evaluation-output-isolation` are reference policies whose enforcement depends on the host installer and evaluation sandbox.

### How does it guard against Skills that add tokens without improving outcomes?

Through `evaluate-agent-guidance`, `paired-skill-evaluation`, and `evaluation-reviewer`, requiring blinded baseline comparison and explicit retirement rules.

### How is the Pack verified?

Pack contract, non-widening authority, DAG acyclicity, and exact member binding pass `L1/L2` (`tests/test_strategic_revision_verification.py`) under [MIT](../LICENSE), and every composed member is released v1.0.0 with `passing` L1/L2 verification (L3–L5 live model benchmarks tracked separately). See [registry](../registry/entries/skill-authoring-and-evaluation.json).
