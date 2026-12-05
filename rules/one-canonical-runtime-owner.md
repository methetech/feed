# One canonical runtime owner

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Creating a repository, package, service, or agent role does not automatically make it the owner of a runtime responsibility or canonical state.

For every stateful responsibility, name one canonical owner before adding another implementation surface.

## Declare ownership explicitly

Before extracting or introducing a component, record:

- runtime owner;
- data/state owner;
- consumers;
- public or internal contract boundary;
- filesystem/network authority;
- secrets authority;
- dependency direction;
- release and rollback owner.

If these are unresolved, the new component is a candidate or experiment, not a second authority.

## Avoid duplicated canonical state

Multiple components may cache, project, index, or display the same logical state, but only one should be canonical unless the system deliberately implements a consistency protocol designed for multi-writer ownership.

Derived copies should be identifiable as derived and rebuildable from their authoritative source.

Do not create a second writable copy merely because it is convenient for a new package.

## Repositories do not grant authority

A repository boundary can improve packaging, access control, review, and dependency hygiene. It does not by itself authorize:

- a new scheduler or supervisor;
- a new source of truth;
- a second credential store;
- a duplicate durable queue;
- a new policy authority;
- production execution.

Those require explicit architecture decisions.

## Shared contracts should be narrow

When several components need the same concept, share the smallest reviewed contract necessary for interoperability. Do not solve reuse by importing a private implementation wholesale into every consumer.

Review direct and transitive dependencies so a seemingly clean public/client package does not silently acquire a private implementation dependency.

## Migration rule

During an ownership migration, keep the old owner authoritative until the cutover criteria are met. Move consumers incrementally, preserve compatibility evidence, and keep rollback possible.

Do not let temporary dual-running become accidental permanent dual ownership.

## Completion test

Before calling an extraction or architecture split complete, a reviewer should be able to answer: who owns the runtime, who owns canonical state, who may mutate it, how consumers reach it, what contract crosses the boundary, and how authority returns during rollback.

If two components both appear to be the canonical owner and no explicit consistency design explains why, the boundary is not finished.
