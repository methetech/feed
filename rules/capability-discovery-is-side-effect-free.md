# Capability discovery is side-effect-free

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Capability catalogs, search surfaces, descriptor inspection, and compatibility inventories should describe what is available without activating the execution runtime they describe.

**Discovery is metadata work. Invocation is effectful work. Keep the boundary observable and enforceable.**

## Keep the catalog declarative

A discovery surface may expose stable identity, human-readable descriptions, schemas, compatibility, maturity, security traits, or other reviewed metadata needed to choose a capability.

Reading that metadata should not require the system to:

- initialize an executor;
- open a provider or network session;
- read or unlock credentials;
- select a live target;
- reserve execution capacity;
- mutate a queue, journal, repository, or external service;
- request consent for an effect that has not been invoked.

If discovery needs one of those actions, expose that fact as a separate operation instead of hiding it inside catalog access.

## Do not auto-load private execution code

An inventory may name an implementation boundary without importing, instantiating, or initializing that implementation just to enumerate it.

This is especially important when a catalog mixes local, hosted, optional, privileged, or private adapters. Enumeration should remain possible even when an execution adapter is unavailable, incompatible, intentionally absent, or inaccessible to the current caller.

Lazy loading is an implementation technique; the public rule is stronger: **describing a capability must not itself exercise that capability.**

## Stable identity without activation

Catalog entries should have canonical identities that are unique within the catalog's declared namespace. Duplicate identities, ambiguous lookups, or malformed descriptors should fail closed rather than choosing an arbitrary implementation.

A lookup that finds no exact capability should return absence or an explicit unsupported result. It must not broaden the search into a different effect-bearing implementation without an explicit caller decision.

## Discovery does not imply readiness or authority

The catalog may say that a capability exists. Separate checks may establish installation, compatibility, target readiness, credentials, consent, local policy, or downstream availability.

Do not collapse those layers into discovery. A capability can be visible while unavailable, unavailable while still documented, or technically ready while unauthorized.

## Inspection remains inspection

Inspecting a descriptor, schema, static policy, limit, or effect preview must not silently cross into invocation.

Where an inspection operation needs live state, bound it explicitly as an observational capability with its own target, privacy, resource, and authority contract. Do not smuggle an effectful probe into a supposedly static catalog read.

## Cache and generation changes

Catalog caches or generated indexes should be derived views, not new execution authorities. Refreshing them may update catalog state if that behavior is explicit, but it must not initialize every listed runtime or replay capability effects.

When catalog identity or version matters for a later invocation, carry an explicit precondition and revalidate it at the invocation boundary instead of assuming a previously viewed catalog remains current.

## Review test

For any capability discovery surface, a reviewer should be able to answer:

1. Can the catalog be listed without credentials or executor initialization?
2. Can one descriptor be inspected without invoking the described capability?
3. Are canonical identities unique and exact?
4. Are malformed or unknown entries rejected without fallback activation?
5. Are readiness, consent, policy, and execution evaluated separately?
6. Can a catalog refresh occur without triggering capability effects?

If merely asking “what capabilities exist?” can cause execution, the discovery boundary is too powerful.

## Non-goals

This rule does not prescribe a provider registry, plugin loader, module graph, credential store, transport, cache implementation, runtime topology, or private selection strategy.

The reusable public practice is that discovery and inspection remain descriptive until an explicit invocation boundary is crossed.
