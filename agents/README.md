# Agents

Bounded, read-only specialist review role contracts defining clear inspection checklists, output structures, and stop conditions.

Assign a specialist role when independent inspection reduces correlated blind spots — never spawn an extra agent where a deterministic check suffices.

## How to use

Read the role’s required inputs, output schema, and stop conditions. Configure it in your runtime strictly read-only without implicit mutation, approval, or publication permissions.

## Example

Supply [Evidence reviewer](evidence-reviewer.README.md) with raw diffs before author framing, [Counterexample reviewer](counterexample-reviewer.README.md) to probe failover assumptions, or [Continuity reviewer](continuity-reviewer.README.md) after context compaction.

## Source inventory

| Artifact | Purpose |
| --- | --- |
| [Continuity reviewer](continuity-reviewer.README.md) | Read-only specialist review role that audits handoff packets and compacted session summaries against live workspace state for dropped constraints, false completions, and stale assumptions. |
| [Counterexample reviewer](counterexample-reviewer.README.md) | Read-only specialist review role that hunts for concrete failure triggers, shared-root dependencies, competing causes, and invariant regressions without manufacturing fake objections. |
| [Evaluation reviewer](evaluation-reviewer.README.md) | Read-only specialist review role that audits Skill benchmarks, conformance suites, and paired comparison plans for answer leakage, grader bias, missing baselines, and Goodhart distortion. |
| [Evidence reviewer](evidence-reviewer.README.md) | Read-only specialist review role that audits status reports, PR claims, and diagnoses for source independence, stage honesty, freshness, and scoped negative findings. |
| [Public artifact reviewer](public-artifact-reviewer.README.md) | A specialist agent role that reviews exact publication candidates for provenance, disclosure risk, executable effects, compatibility evidence, and clean-room boundaries without receiving release authority. |

The source inventory is distinct from the [release catalog](../registry/catalog.json). Source drafts are available for inspection and adaptation; catalog eligibility requires separate owner review and verified evidence.

## FAQ

### Do these role contracts grant authority or orchestrate subagents?

No. Every role defined here is strictly read-only and advisory; spawning, scoping, and final approvals remain with the host runtime and task owner.

### Where do I see the actual source and usage instructions?

Follow the artifact links above for the native file, usage contract, trust summary, companion conformance cases, and per-artifact FAQ.

### Can I use or modify these materials in a commercial project?

Yes. All original Feed material is covered by the [MIT license](../LICENSE). Preserve the copyright and permission notices; external products, services, and marks are not licensed by Feed.

### How do I know whether this is supported in my environment?

Consult the [compatibility guide](../docs/compatibility.md), individual registry record, and explicit verification level (`L1`–`L5`). Do not treat source drafts or format checks as a supported runtime release.
