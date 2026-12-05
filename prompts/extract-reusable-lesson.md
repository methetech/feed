# Extract a reusable lesson

**Family:** Prompt
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this prompt after solving a tricky bug, incident, or workflow bottleneck to decide whether the lesson belongs in code, a test, a small doc update, a reusable artifact — or nowhere at all.

## Prompt

Analyze the completed task or incident and extract only durable, generalizable engineering lessons.

Return:

1. **Observed failure mode or friction** — what concretely went wrong or cost unnecessary effort, backed by actual evidence.
2. **Root mechanism** — the general underlying cause stripped of one-off file paths, transient names, and incident noise.
3. **Best responsible layer** — choose the lowest-maintenance place to fix or prevent recurrence:
   - deterministic code, type/schema contract, or automated test (preferred whenever mechanical);
   - focused project documentation or runbook update;
   - narrow reusable Skill, rule, prompt, or conformance eval;
   - **no persistent artifact needed** (one-off incident; do not bloat instructions).
4. **Draft boundary (if an artifact is justified)** — exact *When to use*, *When not to use*, and one synthetic test case that falsifies the failure mode.
5. **Privacy and generalization check** — confirm no private identifiers, secrets, personal preferences, or one-project workarounds are being over-generalized into global guidance.

Rules:

- Never solve every one-off mistake by appending a new global rule.
- Prefer fixing mechanical failures at the mechanical layer before writing prose instructions.
