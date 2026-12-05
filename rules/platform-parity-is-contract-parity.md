# Platform parity is contract parity, not implementation identity

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Cross-platform implementations do not need identical source code. They need equivalent externally relevant guarantees.

A platform-specific runtime may use different process APIs, filesystem primitives, encodings, packaging, or operating-system integration. Those differences are acceptable when the public capability contract remains the same and the same unsafe requests fail closed.

## Define parity at the boundary

Write the parity target as observable and security-relevant behavior rather than source similarity.

At minimum, compare:

1. **Target identity** — the same request resolves to the same intended resource scope, and ambiguous or widened targets are rejected.
2. **Operation class** — read-only, mutating, local, remote, privileged, and other effect classes do not silently change by platform.
3. **Bounds** — each implementation enforces finite time, input, output, and helper-fanout limits appropriate to its runtime.
4. **Containment** — traversal, path widening, unsafe argument expansion, and environment-based redirection do not become valid merely because one platform parses them differently.
5. **Parsing** — malformed, truncated, unknown, or incomplete structured output fails closed instead of being accepted on one platform and rejected on another.
6. **Privacy boundary** — minimization or masking happens before evidence crosses the same trust boundary on every platform.
7. **Authority** — local availability or successful execution does not create remote, user, or service authority on any platform.
8. **Failure semantics** — denial, unsupported behavior, timeout, overflow, and unknown outcomes remain distinguishable enough for callers to react safely.

## Allow implementation divergence deliberately

Parity does not require forcing every operating system through the same implementation technique.

Platform-native mechanisms are often safer than pretending the platforms are identical. A runtime may need a different process-launch primitive, path canonicalization API, locking strategy, encoding bridge, or sandbox facility.

Keep those choices behind the capability boundary. Test the resulting contract rather than treating shared source code as proof of equivalent safety.

## Denial paths are part of parity

A happy-path result matching across platforms is not enough.

Test that equivalent unsafe or unsupported requests are rejected with equivalent semantics. Important parity cases include wrong targets, malformed helper output, over-budget execution, forbidden operation shapes, unsafe paths, missing privacy boundaries, and unsupported platform features.

A platform that succeeds more often by silently dropping a guard is not more compatible; it is less safe.

## Platform optimization must not widen authority

An optimization added for one platform may improve latency, startup, process management, or user experience. It must not implicitly widen the operation set, target scope, credential reach, network access, mutation authority, or evidence exported to callers.

If an optimization requires a wider trust boundary, treat it as a contract change and review it independently.

## Verify with a contract matrix

For each supported platform/runtime combination, record the same public cases and one of:

- passing;
- failing;
- unsupported;
- untested.

Do not collapse unsupported and untested into passing. Do not infer parity from one platform's implementation or from shared tests that never execute platform-specific boundaries.

Use synthetic fixtures and public contract language. Private machine identities, internal topology, proprietary recovery logic, and implementation-specific thresholds do not belong in public conformance evidence.

## Completion test

Before claiming cross-platform parity, confirm that each supported implementation preserves the same target scope, effect class, containment, privacy boundary, authority boundary, and failure semantics under both normal and adversarial cases.

If source code differs but those properties hold, parity can be valid. If source code is shared but those properties differ at runtime, parity is not proven.
