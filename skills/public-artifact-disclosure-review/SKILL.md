---
name: public-artifact-disclosure-review
description: Review a Skill, prompt, rule, agent, workflow, eval, policy, hook, profile, connection, pack, or supporting document before public release so it gives real value without leaking protected implementation know-how, secrets, or unsafe operational detail.
license: MIT
---

# Public artifact disclosure review

Use this skill when material is being prepared for a public repository, package, catalog, documentation site, or agent-capability feed.

The governing rule is: **review the exact candidate as though it becomes public now. Private staging is not permission to include material that would need an emergency scrub later.**

## 1. Establish the candidate and its intended public value

Identify the exact artifact and the value a public user is supposed to receive from it.

Classify the intended public surface as one of:

- **public practice** — reusable knowledge, behavior, method, or guidance;
- **public interface** — an intentionally supported contract, input/output surface, or integration boundary;
- **public conformance** — evidence that lets users test an intentionally public claim.

If the artifact's main value depends on confidential implementation detail, stop treating the current form as a publication candidate.

## 2. Verify provenance before content review

Record whether the artifact is original, adapted, or vendored. Preserve authorship, upstream source, immutable revision when applicable, and license obligations.

Do not remove attribution merely because content was converted into another runtime format.

Do not mechanically transform private source, hidden prompts, internal runbooks, logs, incident records, or operational transcripts into a “public” artifact. If internal work motivates the artifact, re-author from the intended public behavior, public interface, and applicable open standards.

## 3. Apply the five disclosure tests

Review the exact candidate using all five tests.

### Reconstruction

Would the artifact materially shorten an outside team's path to reproducing a non-public product differentiator?

### Operational advantage

Does it expose private algorithms, decision criteria, tuning, production control flow, hidden state semantics, or operational playbooks whose value comes from how the service is run?

### Attack map

Would it materially improve an attacker's understanding of private infrastructure, permissions, exceptions, failure behavior, trust boundaries, or vulnerable operational states?

### Substitution

Does it transfer enough implementation knowledge to substitute for a material part of a protected or paid service rather than merely teaching a practice or enabling intentional interoperability?

### Competitor email

Would the owner be comfortable sending the exact artifact, unchanged, to a capable competitor's engineering team?

Any failed test requires re-authoring, redaction, or an internal hold.

### Cumulative catalog (mosaic) check

Single-file clearance is not sufficient when multiple artifacts come from the same organization or engineering practice. Review the candidate **alongside the rest of the public catalog** — especially cross-family combinations such as Skill + workflow + policy, agent role + coordination rule, or eval scenario + expected decision rationale.

Ask: *if an outside team or AI system reads the entire public catalog together, does adding this artifact let them reconstruct a protected system architecture, internal role topology, or proprietary control loop that no single file revealed alone?*

If yes, re-author to break structural mirroring or hold the artifact internally.

## 4. Treat model-visible content as disclosure-capable

Do not classify material as secret merely because it sits in a private Skill, hidden prompt, memory record, retrieved document, or private repository.

If an external model can read it, assume it may be recoverable. Secrets, protected authorization logic, confidential scoring/routing logic, credentials, and protected implementation details belong behind deterministic capability boundaries rather than inside model-visible instructions.

## 5. Review executable and external effects separately

Instruction-only content can still be dangerous through prompt injection or unsafe guidance. Executable content requires additional review.

For scripts, hooks, commands, connections, or mutation workflows, record:

- executable inventory;
- filesystem read/write scope;
- network destinations and purpose;
- required permissions;
- dependency provenance;
- sandbox or containment expectations;
- failure and rollback behavior;
- whether generated output can contain private state.

A metadata flag claiming that content is safe is not evidence that it is safe.

## 6. Minimize detail without making the artifact useless

Do not publish crippled placeholders when a useful implementation-independent artifact can be written.

Keep the public outcome, method, interface, or conformance behavior. Remove detail whose value comes specifically from private implementation choices.

Prefer a bounded public capability description over a redacted copy of confidential internals.

## 7. Choose one review outcome

Return exactly one practical outcome:

- **ALLOW** — the exact candidate is eligible for public release, subject to normal licensing, security, compatibility, and quality gates;
- **REAUTHOR_OR_REDACT** — the public concept is acceptable but the candidate contains unnecessary protected or unsafe detail;
- **HOLD_INTERNAL** — the artifact's value is materially bound to confidential know-how, secrets, or security-sensitive operational information.

`REAUTHOR_OR_REDACT` is not approval. The revised candidate must be reviewed again.

## 8. Produce a review record

Keep the result concise and auditable. Include:

- candidate identity/version;
- intended public class and value;
- provenance status;
- five disclosure-test results;
- executable/security effects;
- licensing or attribution blockers;
- outcome;
- required changes before release;
- evidence used for the decision.

Do not include hidden chain-of-thought or a detailed inventory of the private internals the review is protecting.

## Completion test

Before returning `ALLOW`, confirm all of the following:

1. The exact candidate can become public without emergency cleanup.
2. Its provenance and credit are preserved.
3. It passes reconstruction, operational-advantage, attack-map, substitution, and competitor-email review.
4. Model-visible material contains no information that must remain secret.
5. Executable and network effects are declared and reviewed where applicable.
6. The artifact still provides meaningful public value after the boundary is enforced.

If any answer is no or unknown, do not return `ALLOW`.
