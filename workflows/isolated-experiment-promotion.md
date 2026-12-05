# Isolated experiment promotion

**Family:** Workflow
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this workflow when an architecture or agentic-system idea needs evidence before it can become a production dependency.

The goal is to make experiments easy to run and easy to delete while making promotion deliberately harder than creation.

## 1. State one falsifiable hypothesis

Write the claim the experiment is testing, the observable result that would support it, and at least one result that would cause rejection or redesign.

Do not begin by extracting a large production subsystem into a new package and call the extraction itself an experiment.

## 2. Bound the environment

Define before implementation:

- runtime owner;
- data owner;
- allowed filesystem and network scope;
- allowed dependencies/import direction;
- credentials policy;
- state location and cleanup behavior.

Default to synthetic fixtures, isolated temporary state, and no production credentials or real user sessions.

## 3. Build the smallest proof

Implement only the slice required to test the hypothesis.

Prefer an independently runnable proof over a partial migration that production code must depend on. Do not make production packages import the experiment by default.

## 4. Test success and denial paths

Evidence should cover more than the happy path. Include, where relevant:

- compatibility with the intended public contract;
- malformed or unsupported input;
- denied dependency or authority expansion;
- timeout/unknown-outcome handling;
- rollback or safe disposal;
- deterministic cleanup of synthetic state.

## 5. Review dependency direction

Before promotion, inspect direct and transitive dependencies and the final distributable artifact.

Reject promotion when private implementation is pulled into a client/public package transitively, when canonical state becomes duplicated without an owner, or when the experiment creates a circular dependency merely to reuse existing code.

## 6. Decide: promote, continue, or dispose

Record one explicit outcome:

- **PROMOTE** — evidence satisfies the defined acceptance criteria and ownership/dependency boundaries are approved;
- **CONTINUE** — the hypothesis remains useful but evidence is incomplete; keep the experiment isolated;
- **DISPOSE** — the hypothesis failed, the boundary is wrong, or the proof is no longer worth carrying.

Promotion is a new decision. A repository existing, tests passing once, or a prototype becoming convenient does not automatically make it production architecture.

## 7. Promote incrementally

If promoted, migrate the smallest approved surface with compatibility evidence and a reversible rollout. Keep the previous production path operational until consumers are demonstrably migrated or an explicit cutover decision is made.

## 8. Preserve evidence, not accidental authority

Keep the hypothesis, fixtures, results, rejection reasons, and promotion decision. Do not preserve production credentials, real sessions, secret-bearing logs, or unnecessary private implementation in the experiment archive.

## Completion test

An experiment is ready to leave isolation only when the hypothesis, environment, dependency direction, evidence, failure behavior, ownership, and promotion criteria are all explicit.

Otherwise the correct state is still experimental.
