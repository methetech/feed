# Preview-bound cloud mutations

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Stable

Every state-changing cloud, database, DNS, binding, or deployment operation mediated by an agent must bind execution to an exact reviewed preview digest, scoped authorization bounds, fresh preconditions, and model-isolated secret handling.

## Bind apply strictly to a reviewed preview

- Separate **read/preview** from **apply**: compute a deterministic plan and cryptographic digest over the exact target account, environment, resource identifier, and mutation parameters before changing remote state.
- Reject apply requests whose digest, target, environment, or parameters differ from the approved preview, or whose preview TTL has expired; re-preview against fresh state rather than replaying stale plans.
- When transport or client execution is interrupted after submitting an apply call, inspect the operation receipt or authoritative provider state before retrying.

## Bound automation leases by blast radius

- Scoped automation leases (such as pre-authorized cloud autopilot windows) may approve routine, bounded changes only within explicit provider, environment, TTL, and circuit-breaker limits.
- Destructive deletions, apex/nameserver DNS changes, IAM privilege escalations, billing modifications, and out-of-scope production mutations must fail closed to explicit human approval.

## Verify database preconditions and isolate secrets

- For conditional database writes or compare-and-swap updates, evaluate explicit preconditions, postconditions, and expected affected-row bounds; treat a technically successful query that writes zero rows under an unmet guard as an unmet precondition, never as an applied change.
- Keep secret values outside model context and transcripts: secret entry, CSPRNG generation, and cross-provider rotation must execute on the trusted endpoint, exposing only variable names, version identifiers, and audit receipts to the agent.

## Completion test

Before reporting a cloud mutation complete, verify that the applied receipt matches the exact preview digest, postconditions and affected-row or live-resource checks succeeded, and no plaintext secret value entered prompts, arguments, or logs.
