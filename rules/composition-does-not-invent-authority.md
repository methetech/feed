# Composition does not invent authority

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Connecting capabilities, queues, plans, adapters, workers, or lifecycle stages does not transfer the authorities owned by those components into the composition layer.

**A coordinator may arrange already-authorized work. It must not manufacture execution, proof, credential, approval, mutation, or publication authority merely because the required components are present.**

## Construction is not execution

Creating a runtime object, wiring dependencies, registering an adapter, loading a plan, or building a dependency graph should be distinguishable from performing an effect.

If construction itself changes an external target, acquires a credential, approves work, starts hidden execution, or marks an outcome complete, the boundary is no longer composition-only and must be reviewed as an effectful capability.

## Plans and queues describe work; they do not authorize it

A plan, task, ticket, queue entry, or dependency record can describe intended work and its prerequisites. That record is coordination evidence, not execution authority.

Downstream effect owners must still enforce their own target, policy, freshness, consent, and capability checks at the effect boundary.

Do not treat “scheduled”, “assigned”, “ready”, “claimed”, or an equivalent coordination state as proof that an external effect is permitted or has happened.

## Preserve owner boundaries

For each composed stage, identify the authority it owns and the authority it explicitly does not own. Typical independent responsibilities include:

- choosing or validating an exact target;
- deciding whether an effect is permitted;
- holding or using credentials;
- performing an external mutation;
- recording durable lifecycle evidence;
- verifying a postcondition;
- approving a release or publication.

A higher-level coordinator may sequence those stages without inheriting all of their powers.

## Reject authority-bearing input smuggling

Coordination inputs should contain only the fields needed to describe the work. Reject unknown fields or unsupported fields that would silently widen scope, target, authority, credentials, or effect semantics.

Normalize bounded scopes before work becomes executable. Reject invalid targets, traversal-like scope expansion, dependency cycles, missing dependencies, and ambiguous ownership instead of guessing.

## Completion requires bound evidence

Completion is not implied by successful dispatch, a healthy dependency graph, an executor return value, or the absence of an error.

Important completion claims should be based on evidence that is:

- independently obtained from the relevant evidence owner;
- bound to the same operation and target;
- fresh enough for the claim being made;
- compatible with the declared success criteria.

If proof is missing, mismatched, stale, or ambiguous, remain incomplete and reconcile. Do not manufacture completion to keep the pipeline moving.

## Advance bounded stages

When a workflow has multiple authority-owning stages, advance the smallest safe stage and re-evaluate current state before the next one.

Avoid a single orchestration call that silently collapses planning, authorization, execution, verification, and publication into one opaque `success` transition.

This makes denial, retries, recovery, audit, and ownership changes easier to reason about.

## Unknown outcomes stay unknown

If a composed effect may have happened but the terminal response is missing, do not infer failure and replay automatically. Reconcile durable receipts or authoritative target state first.

Composition does not make a non-idempotent operation safe to repeat.

## Review test

For any composition layer, a reviewer should be able to answer:

1. What does this layer coordinate?
2. What effects can it perform directly?
3. Which authority remains with each downstream owner?
4. What state transition requires a fresh policy or target check?
5. What evidence is required before completion is claimed?
6. What happens when an outcome is unknown?

If the answers depend on “the coordinator already has all the components, so it can do the rest”, the design has widened authority implicitly.

## Non-goals

This rule does not define a private orchestration topology, scheduling algorithm, queue implementation, worker-selection strategy, credential system, proof store, retry interval, production state machine, or internal policy table.

The reusable public practice is narrower: **composition preserves authority boundaries; it does not create new authority by implication.**
