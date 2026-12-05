# Prompts

Focused, task-scoped instruction templates you invoke inside an existing session without altering standing system behavior.

Use a prompt when you want a crisp output structure for framing decisions, auditing claims, handing off context, or logging experiments.

## How to use

Open the native `.md` prompt, copy its instruction template into an active assistant session, and supply the concrete inputs requested using synthetic or authorized context — never secrets or raw credentials.

## Example

Use [Context handoff](context-handoff.README.md) before resetting context limits, [Frame a decision](frame-decision.README.md) before committing to major architectural changes, or [Review release evidence](review-release-evidence.README.md) ahead of owner sign-off.

## Source inventory

| Artifact | Purpose |
| --- | --- |
| [Audit a claim](audit-claim.README.md) | Audit a technical status report, completion claim, compatibility note, or benchmark assertion against primary sources, lineage independence, freshness, and exact scope. |
| [Challenge assumptions](challenge-assumptions.README.md) | Surface hidden premises, stale beliefs, shared failure boundaries, and the smallest falsifying check for a plan, architecture, or diagnosis before committing work. |
| [Compare alternatives](compare-alternatives.README.md) | Compare genuinely distinct technical or workflow options — including keeping or refining the status quo — across ownership, lifecycle cost, reversibility, and Pareto trade-offs. |
| [Context handoff](context-handoff.README.md) | Create a continuation packet from observable state, constraints, decisions, evidence, and an exact next action. |
| [Define acceptance criteria](define-acceptance-criteria.README.md) | Convert a vague feature request or fix goal into falsifiable functional postconditions, negative/fail-closed cases, protected invariants, and right-sized proof checks. |
| [Extract a reusable lesson](extract-reusable-lesson.README.md) | Decide after solving an incident or bottleneck whether the durable fix belongs in code/tests, focused docs, a narrow portable artifact, or nowhere at all. |
| [Frame a decision](frame-decision.README.md) | Frame an engineering or workflow choice around observed evidence, hard constraints, protected invariants, reversibility, and non-intervention options before evaluating solutions. |
| [Record an experiment outcome](record-experiment-outcome.README.md) | Document a completed or falsified spike, benchmark, or paired Skill evaluation with exact test conditions, measurements, anomalies, limits, and clear promote/continue/dispose decisions. |
| [Review a capability contract](review-capability-contract.README.md) | Review a proposed agent/tool contract for target identity, independent authority, replay/freshness, bounded effects, receipts, compatibility, and denial fixtures before implementation. |
| [Review release evidence](review-release-evidence.README.md) | Audit a pre-release evidence packet across exact revision digest, deterministic checks, licensing, secret scanning, cumulative disclosure, and live delivery status before owner sign-off. |
| [Verification plan](verification-plan.README.md) | Turn vague testing requests into bounded checks with explicit scope, expected results, and side effects. |

The source inventory is distinct from the [release catalog](../registry/catalog.json). Source drafts are available for inspection and adaptation; catalog eligibility requires separate owner review and verified evidence.

## FAQ

### Should I install a prompt like a multi-file Skill?

No. Prompts are single-turn or single-task templates without persistent discovery triggers or bundled resources.

### Where do I see the actual source and usage instructions?

Follow the artifact links above for the native file, usage contract, trust summary, companion conformance cases, and per-artifact FAQ.

### Can I use or modify these materials in a commercial project?

Yes. All original Feed material is covered by the [MIT license](../LICENSE). Preserve the copyright and permission notices; external products, services, and marks are not licensed by Feed.

### How do I know whether this is supported in my environment?

Consult the [compatibility guide](../docs/compatibility.md), individual registry record, and explicit verification level (`L1`–`L5`). Do not treat source drafts or format checks as a supported runtime release.
