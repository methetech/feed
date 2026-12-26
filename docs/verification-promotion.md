# Verification promotion model

Feed separates **artifact verification**, **runtime compatibility**, **disclosure approval**, **release eligibility**, and **publication**. They are related evidence layers and are never interchangeable.

## Five-level verification taxonomy

Feed distinguishes five concrete levels of evidence so structural syntax checks are never confused with empirical behavioral lift:

| Level | Name | What it establishes | What it does NOT establish |
|---|---|---|---|
| **L1** | **Structural validation** | Native format (`skills-ref`), schema, path containment, MIT notice, README/FAQ links, and secret scans pass. | That the artifact's claims are coherent or that any model follows it. |
| **L2** | **Contract validation** | Dedicated unit/contract tests bind the exact artifact version to its obligations, negative cases, and Pack/Profile invariants. | That a live AI runtime behaves correctly or improves over baseline. |
| **L3** | **Runtime observation** | A specific model/runtime version was presented with blinded synthetic cases and its observed outputs were graded against obligations. | That real external effects succeeded or that the artifact beat a baseline. |
| **L4** | **Outcome verification** | Real bounded task outcomes or verifiable repository/environment postconditions were checked after execution. | That the artifact outperforms using the same model without the artifact. |
| **L5** | **Comparative evaluation** | Paired **baseline vs. treatment** trials (with matched model, harness, and blind prompts) measured task lift, false triggers, and cost honestly. | Universal performance across untested models, harnesses, or domains. |

Every `verification.evidence` entry in `registry/entries/*.json` should explicitly identify its evidence level (`[L1 ...]`, `[L2 ...]`, `[L3 ...]`, `[L4 ...]`, `[L5 ...]`).

## Registry verification states (`0.1-draft` contract)

To keep the machine-readable `0.1-draft` registry and release catalog stable across consumers:

- `untested` — no artifact-specific verification beyond repository presence.
- `partial` — some evidence exists (for example L1/L2 structural/contract checks on a model-dependent Skill/Prompt/Agent, or L3 observations missing exact model/version provenance), but required behavioral evidence for the family is incomplete.
- `passing` — all reviewed verification obligations appropriate to the artifact's family and current version have reproducible passing evidence with explicit scope limitations.
- `failing` — a current required verification obligation is known to fail.

### Family-specific sufficiency (v1.0.0 Release Policy)

- **All v1.0.0 Advisory & Declarative Artifacts (Skills, Prompts, Agents, Rules, Reference Policies, Profiles, Connections, Workflows, Packs, and Conformance Evals):** May reach `passing` and `releaseEligible: true` at `1.0.0` (`stable`) through reproducible **L1 + L2** structural, containment, MIT-license, clean-room disclosure, and executable contract verification (`tests/test_*_verification.py`, `scripts/check_release_candidate.py --release`), provided `verification.evidence` explicitly states that L1/L2 contract passes do not establish live runtime enforcement, universal compatibility, or blinded **L3–L5** model lift.
- **Live Model Benchmarks (L3–L5) & Runtime Compatibility (`compatibility[]`):** Tracked independently from L1/L2 release eligibility. Passing L1/L2 never implies an L3–L5 benchmark pass or runtime compatibility endorsement.
- **Hooks (when introduced):** Require bounded deterministic execution tests (**L4**) and explicit failure/rollback behavior before promotion.

## Minimum common obligations

Before promoting any artifact to `passing`:

1. Native format and containment validators pass (L1).
2. Registry identity resolves to the exact intended native artifact.
3. Executable, network, and filesystem effects are accurately declared.
4. All internal relationships resolve.
5. Reproducible evidence exists for core behavioral claims, not only syntax checks.
6. Negative, fail-closed, and (where relevant) over-triggering cases are represented.
7. Evidence binds to the current artifact version, not a stale predecessor.

Verification evidence must never embed secrets, private implementation details, or raw production logs.

## Independence of compatibility, disclosure, and release

- **Compatibility** (`compatibility[]`) records exact runtime/version evidence separately from `verification.status`. An empty compatibility array means no runtime claim is declared — never universal support.
- **Disclosure** (`DISCLOSURE_POLICY.md`) covers both single-artifact and cumulative catalog-level reconstruction risk; passing tests never override a disclosure hold.
- **Release eligibility** (`releaseEligible`) remains an explicit human owner decision even when license and verification are ready. Bulk promotion from one generic check is prohibited.

## Current workflow

Use [the conformance review guide](eval-review.md) (`scripts/eval_review.py --blind` and `--prepare-paired`) to run blinded single-arm or paired baseline-vs-treatment evaluations without provider lock-in or hosted CI. Record exact model, harness, version, trial count, failures, and limitations honestly.
