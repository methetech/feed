# Workflows

Ordered multi-stage engineering procedures with explicit state transitions, feedback loops, and stop conditions.

Select a workflow when success requires ordered verification across stages rather than single-step guidance.

## How to use

Read the full stage diagram and transition rules, map each stage to real local tools or receipts in your target environment, and stop honestly whenever a stage precondition fails or blocks.

## Example

Follow [Hypothesis to evidence](hypothesis-to-evidence.README.md) for falsifiable failure debugging, [Bounded task recovery](bounded-task-recovery.README.md) after session pauses, or [Paired skill evaluation](paired-skill-evaluation.README.md) when benchmarking artifacts.

## Source inventory

| Artifact | Purpose |
| --- | --- |
| [Bounded task recovery](bounded-task-recovery.README.md) | Ordered six-stage recovery workflow (`INSPECT_LIVE_STATE -> RECONCILE_SUMMARY -> RESTORE_CONSTRAINTS -> REVALIDATE_AUTHORITY -> EXECUTE_NEXT_SLICE -> CHECKPOINT`) for resuming interrupted tasks. |
| [Evidence-first change loop](evidence-first-change-loop.README.md) | A provider-neutral observe, plan, propose, effect, verify, and reconcile workflow for auditable changes. |
| [Hypothesis to evidence](hypothesis-to-evidence.README.md) | Diagnostic loop workflow (`CAPTURE_SYMPTOM -> FORM_COMPETING_HYPOTHESES -> DISCRIMINATING_CHECK -> EVALUATE_EVIDENCE -> MINIMAL_FIX -> VERIFY_FULL_RECOVERY`) that loops cleanly on falsification. |
| [Isolated experiment promotion](isolated-experiment-promotion.README.md) | Move an architecture experiment from hypothesis through bounded synthetic evidence to an explicit promote, continue, or dispose decision. |
| [Paired skill evaluation](paired-skill-evaluation.README.md) | Six-stage comparative workflow (`FREEZE_CANDIDATE -> PREPARE_BLIND_CASES -> RUN_BASELINE -> RUN_TREATMENT -> GRADE_AND_COMPARE -> DECIDE`) for measuring real guidance lift. |
| [Parallel work review](parallel-work-review.README.md) | Five-stage workflow (`VALIDATE_INDEPENDENCE -> PARTITION_SCOPES -> EXECUTE_SLICES -> BLINDED_REVIEW -> INTEGRATE_AND_VERIFY`) for splitting and safely merging parallel workstreams. |
| [Source to delivery check](source-to-delivery-check.README.md) | Five-stage verification workflow (`BIND_SOURCE_REVISION -> VERIFY_BUILD_ARTIFACT -> CHECK_INTEGRITY_AND_BOUNDARY -> VERIFY_STAGED_PREVIEW -> VERIFY_LIVE_DELIVERY`) connecting local edits to live availability. |

The source inventory is distinct from the [release catalog](../registry/catalog.json). Source drafts are available for inspection and adaptation; catalog eligibility requires separate owner review and verified evidence.

## FAQ

### Are these workflows executable CI pipelines or schedulers?

No. They are vendor-neutral procedural contracts for agents and engineers, not executable workflow YAML or hosted CI definitions.

### Where do I see the actual source and usage instructions?

Follow the artifact links above for the native file, usage contract, trust summary, companion conformance cases, and per-artifact FAQ.

### Can I use or modify these materials in a commercial project?

Yes. All original Feed material is covered by the [MIT license](../LICENSE). Preserve the copyright and permission notices; external products, services, and marks are not licensed by Feed.

### How do I know whether this is supported in my environment?

Consult the [compatibility guide](../docs/compatibility.md), individual registry record, and explicit verification level (`L1`–`L5`). Do not treat source drafts or format checks as a supported runtime release.
