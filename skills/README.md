# Skills

Reusable procedural packages built on the open AAIF Agent Skills specification, pairing focused instructions (`SKILL.md`) with bundled MIT notices and optional supporting resources.

Choose a Skill by task need rather than vendor, and inspect its *When not to use* boundary before loading it.

## How to use

Keep the entire Skill directory intact, including its bundled MIT `LICENSE`. Install through your runtime’s Agent Skills mechanism, supply only authorized task context, and run blinded paired checks (`eval_review.py --blind <skill-id>`) before relying on behavioral lift.

## Example

Use [Evidence-first repository work](evidence-first-repo-work/README.md) before editing live repositories, [Diagnose and verify failures](diagnose-and-verify-failures/README.md) for ambiguous bugs, or [GDP Workspace](git-diff-patcher/README.md) only when operating the public Git Diff Patcher connector.

## Source inventory

| Artifact | Purpose |
| --- | --- |
| [Agent-ready web surface](agent-ready-web-surface/README.md) | Audit and harden public web origins for honest, cache-safe AI agent discovery, Markdown content negotiation, bounded agent search, and verified protocol metadata. |
| [Author portable agent artifacts](author-portable-agent-artifacts/README.md) | Author concise, vendor-neutral Skills, prompts, rules, agents, workflows, and Packs that follow open standards, respect instruction economy, avoid configuration smells, and stay safe for public reuse. |
| [Coordinate independent work](coordinate-independent-work/README.md) | Split and merge parallel engineering or review work safely by sizing coordination overhead, preventing concurrent write collisions, blinding independent reviews, and verifying real completion before integration. |
| [Design a bounded capability](design-bounded-capability/README.md) | Design agent/tool capabilities with explicit target identity, authority, effects, resource bounds, privacy, receipts, replay/reconciliation, distribution boundaries, and synthetic conformance before implementation. |
| [Diagnose and verify failures](diagnose-and-verify-failures/README.md) | Diagnose software and system failures using evidence-guided localization, competing causal hypotheses, bounded discriminating checks, and full-recovery verification without masking symptoms. |
| [Evaluate agent guidance](evaluate-agent-guidance/README.md) | Measure whether a Skill, prompt, rule, or agent role actually improves behavior using blinded scenarios, paired baseline-vs-treatment comparisons, code-first graders, and anti-Goodhart metrics. |
| [Evidence-first repository work](evidence-first-repo-work/README.md) | Inspect and change live repositories without guessing about target state, dirty work, execution, or verification. |
| [GDP Workspace](git-diff-patcher/README.md) | Use the public Git Diff Patcher interface to inspect the selected workspace, propose reviewed patches, and verify actual local effects. |
| [Operate agent capabilities](operate-agent-capabilities/README.md) | Discover and use current agent capabilities, choose bounded execution shapes, preserve partial evidence, reconcile effects and verify outcomes. |
| [Public artifact disclosure review](public-artifact-disclosure-review/README.md) | Review public agent artifacts for useful disclosure while protecting confidential implementation know-how, secrets, and unsafe operational detail. |
| [Reason from evidence](reason-from-evidence/README.md) | Separate direct observations, inferences, hypotheses, unknowns, and value choices so conclusions follow verifiable evidence rather than narrative momentum or repeated summaries. |
| [Reduce repetitive agent work](reduce-repetitive-agent-work/README.md) | Identify repetitive, deterministic agent work that should graduate into verifiable scripts, schemas, or checks — while keeping open-ended judgment flexible, eliminating ritual busywork, and retiring brittle rules. |
| [Research and verify sources](research-and-verify-sources/README.md) | Research changing technical interfaces, standards, and empirical claims using primary sources, version/date anchoring, independent triangulation, and honest uncertainty limits. |
| [Resume interrupted work](resume-interrupted-work/README.md) | Safely resume long-running, interrupted, or context-compacted work by verifying live canonical state first, preserving active constraints and failed attempts, and reconciling uncertain outcomes before acting. |
| [Review architecture tradeoffs](review-architecture-tradeoffs/README.md) | Compare concrete architectural alternatives — including keeping the existing design — across ownership, coupling, lifecycle maintenance cost, reversibility, dependency direction, and explicit reopen triggers. |
| [Review code changes](review-code-changes/README.md) | Review a proposed or applied diff for concrete defects, affected contracts, test gaps, and user impact without changing code unless requested. |
| [Scope and prioritize work](scope-and-prioritize-work/README.md) | Right-size engineering work to the user's real goal by calibrating exploration, verification, and reversibility while preventing scope creep, ritual busywork, and sunk-cost drift. |

The source inventory is distinct from the [release catalog](../registry/catalog.json). Source drafts are available for inspection and adaptation; catalog eligibility requires separate owner review and verified evidence.

## FAQ

### Do these Skills require GDP or a specific model?

Only [GDP Workspace](git-diff-patcher/README.md) expects the public GDP connector. Every other Skill teaches vendor- and model-neutral engineering, reasoning, continuity, or evaluation workflows whose compatibility still needs independent checking per runtime.

### Where do I see the actual source and usage instructions?

Follow the artifact links above for the native file, usage contract, trust summary, companion conformance cases, and per-artifact FAQ.

### Can I use or modify these materials in a commercial project?

Yes. All original Feed material is covered by the [MIT license](../LICENSE). Preserve the copyright and permission notices; external products, services, and marks are not licensed by Feed.

### How do I know whether this is supported in my environment?

Consult the [compatibility guide](../docs/compatibility.md), individual registry record, and explicit verification level (`L1`–`L5`). Do not treat source drafts or format checks as a supported runtime release.
