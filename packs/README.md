# Packs

References-only collections composing cohesive subsets of Skills, prompts, rules, reviewer roles, workflows, and policies without widening authority or hiding member licenses.

Start from a Pack when tackling a coherent theme (decision quality, reliable work, task continuity, Skill authoring/evaluation, or tool contract design), then load only needed members.

## How to use

Resolve member IDs in order from the Pack JSON and registry, read each member’s native source independently, enforce non-widening constraints, and verify full member readiness before promoting Pack releases.

## Example

Use [Task continuity](task-continuity.README.md) to assemble handoff, compaction-recovery, and continuity audit guidance, or [Reliable agent work](reliable-agent-work.README.md) for everyday engineering tasks.

## Source inventory

| Artifact | Purpose |
| --- | --- |
| [Bounded capability design](bounded-capability-design.README.md) | A references-only Pack that composes public-safe capability design, contract review, authority separation, bounded-read, cross-platform parity, and conformance artifacts without widening member authority. |
| [Decision quality](decision-quality.README.md) | References-only Pack composing Feed Skills, prompts, rules, and read-only reviewer roles for framing problems, verifying primary sources, challenging assumptions, and comparing technical tradeoffs honestly. |
| [Reliable agent work](reliable-agent-work.README.md) | References-only Pack composing core Feed Skills, rules, prompts, and workflows for scoping work cleanly, reasoning from evidence, diagnosing failures, reducing mechanical repetition, and verifying delivered outcomes. |
| [Skill authoring and evaluation](skill-authoring-and-evaluation.README.md) | References-only Pack composing Feed Skills, prompts, rule, reviewer roles, workflow, security policies, and evaluation preset for authoring portable agent artifacts and testing paired baseline-vs-treatment lift safely. |
| [Task continuity](task-continuity.README.md) | References-only Pack composing Feed Skills, prompt, rules, reviewer role, and workflows for surviving context compaction, preserving active constraints and failed attempts, coordinating parallel branches, and resuming long tasks safely. |

The source inventory is distinct from the [release catalog](../registry/catalog.json). Source drafts are available for inspection and adaptation; catalog eligibility requires separate owner review and verified evidence.

## FAQ

### Does selecting a Pack automatically install all members or expand permissions?

No. Every Feed Pack uses `mode: "references-only"` and `expandMemberAuthority: false`; members keep standalone semantics, MIT notices, and independent verification gates.

### Where do I see the actual source and usage instructions?

Follow the artifact links above for the native file, usage contract, trust summary, companion conformance cases, and per-artifact FAQ.

### Can I use or modify these materials in a commercial project?

Yes. All original Feed material is covered by the [MIT license](../LICENSE). Preserve the copyright and permission notices; external products, services, and marks are not licensed by Feed.

### How do I know whether this is supported in my environment?

Consult the [compatibility guide](../docs/compatibility.md), individual registry record, and explicit verification level (`L1`–`L5`). Do not treat source drafts or format checks as a supported runtime release.
