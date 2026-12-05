# Model-context secret boundary

**Family:** Policy
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft
**Enforcement:** Reference policy; adopters must enforce secrecy and authority outside the model.

This policy defines a simple security boundary for agent systems: **anything supplied to a model must be treated as disclosure-capable.** A private repository, hidden prompt, tool description, memory layer, retrieval result, handoff, or encrypted transport does not make content secret after the content is intentionally placed in model context.

The goal is not to distrust every model interaction. The goal is to avoid giving a probabilistic instruction-following system information that must remain confidential for the system to be safe or commercially defensible.

## Three information classes

### Public

Material that is intentionally safe to publish or disclose to any model, operator, user, log, or downstream system.

Examples include public documentation, public interfaces, open standards, intentionally published Skills, and public conformance fixtures.

### Agent-visible private

Material that is not intended for public publication but may legitimately be placed in an agent's context to perform a task.

Treat this class as **potentially recoverable**. It may appear in provider logs, traces, exports, tool output, summaries, screenshots, debugging artifacts, or adversarial prompt interactions. Do not rely on model instructions such as “never reveal this” as the confidentiality control.

This class can contain ordinary internal working context only when disclosure would be tolerable under the system's risk model.

### Agent-inaccessible secret

Material whose disclosure would materially harm security, privacy, contractual obligations, or a product's protected implementation advantage.

This class must stay outside model context. Examples can include credentials, signing material, private authorization rules, secret algorithms, non-public security exceptions, protected routing/scoring logic, and confidential infrastructure state.

If a model needs to use the effect produced by a secret, expose a bounded capability rather than the secret itself.

## Capability instead of disclosure

When confidential logic is required to make a decision, place that logic behind a deterministic trust boundary.

The agent may receive:

- a documented capability name;
- the minimum structured inputs it is allowed to provide;
- a bounded result or reason code;
- public-safe failure information;
- a durable operation identity when the effect requires reconciliation.

The agent should not receive the protected implementation, internal decision table, secret-bearing trace, or hidden state merely because it initiated the capability.

The trust boundary may be a local process, service, policy engine, hardware boundary, or another deterministic component appropriate to the deployment. The architectural rule matters more than the transport: **the model asks for an outcome; the protected system computes it without disclosing the protected machinery.**

## Least-context principle

Do not load an entire private repository, policy corpus, incident archive, or secret-bearing configuration when the task only requires a narrow fact or operation.

Prefer:

1. the minimum public or agent-visible context required to understand the task;
2. narrow retrieval scoped to the current need;
3. capability calls for protected decisions or effects;
4. bounded outputs that omit unrelated internal state.

Context minimization reduces both accidental disclosure and prompt-injection blast radius.

## Do not leak secrets through explanations

A secure capability can still fail if its error messages, reason strings, traces, timing details, or debug payloads reveal protected state.

Return enough information for the caller to act safely, but keep secret-bearing internals on the protected side of the boundary. Audit logs available to models should follow the same rule.

## Handoffs, memory, and logs are context surfaces

Treat continuation packets, summaries, memory stores, observability traces, exported conversations, tool journals, and support bundles as disclosure surfaces when they can contain model-visible content.

Do not copy a secret from a protected system into a handoff merely to make continuation convenient. Preserve a stable opaque reference or re-query the protected capability when the next agent needs the result.

## Agent compromise test

Before approving a design, assume the agent's complete readable context is exposed to an unintended party.

Ask:

- Are credentials or signing material revealed?
- Can protected algorithms or policy tables be reconstructed?
- Does the context disclose private infrastructure or security exceptions?
- Does it materially shorten reproduction of a protected product differentiator?
- Could the exposed context authorize an effect by itself?

If the answer to any of these is yes, move that information or authority behind a deterministic boundary.

## Negative conformance cases

An implementation following this policy should reject or redesign at least these patterns:

1. embedding an API secret in a system prompt and instructing the model not to reveal it;
2. storing protected authorization logic in a private Skill that is loaded into an external model;
3. giving a model full source access to a protected component only so it can call one operation;
4. returning a secret decision table inside a tool error or debug trace;
5. copying credentials or confidential state into a handoff or memory record;
6. treating encrypted transport as proof that model-visible plaintext remains confidential;
7. allowing possession of model-visible instructions to become authority for a protected effect.

## Non-goals

This policy does not prescribe a specific model provider, encryption scheme, sandbox, RPC protocol, token format, operating-system isolation mechanism, or commercial deployment topology.

It also does not claim that all model-visible private information will be disclosed. The security claim is narrower: **information that must remain secret must not depend on the model keeping it secret.**

Use this policy together with capability/authority separation, least privilege, explicit effect receipts, and fresh postcondition verification.
