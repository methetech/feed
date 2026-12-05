# Bounded local command execution

**Family:** Policy
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft
**Enforcement:** Reference policy; adopters must implement enforcement in their own runtime.

This policy describes a narrow local process boundary for agent or tool runtimes. It is intentionally about safety properties, not a reusable command allowlist or a production execution architecture.

## Principle

A capability should expose the smallest operation it needs, not “run arbitrary shell.” The runtime owns validation and execution; model text or UI presentation does not create authority.

## Required properties

### Explicit argument vectors

Represent a process as an executable plus an ordered argument vector. Avoid opaque shell strings when direct process invocation is sufficient.

Do not implicitly enable shell expansion, command substitution, pipelines, redirection, profile loading, or environment-dependent aliases.

### Narrow capability allowlist

An implementation should define which executable and argument shapes belong to a capability. Unknown commands or unsupported forms fail closed.

The public contract should describe the capability semantics without publishing private operational command inventories.

### Exact working directory

Bind execution to an explicit working directory or target root. Reject ambiguous roots, traversal, and escapes outside the allowed scope.

A caller should not gain broader filesystem authority merely by changing `cwd`.

### Bounded resources

Set reasonable bounds for:

- execution time;
- input size;
- captured standard output;
- captured standard error;
- number or size of returned records when structured parsing is used.

Bind all process steps and helpers of one bounded operation to one total deadline. A later step receives only the remaining budget; retries or helper fanout must not silently reset that deadline. On limit breach, return a bounded error state rather than streaming unbounded data. If output is truncated, mark it explicitly rather than presenting partial evidence as complete.

### Minimal environment

Pass only the environment needed by the capability. Do not assume inherited credentials or machine-global configuration are appropriate for an agent-visible operation.

Sensitive values should be removed or masked before output crosses the tool boundary.

### Preserve process evidence

A result should make the observable process outcome explicit, for example:

- exit code;
- whether a timeout occurred;
- bounded stdout/stderr or a structured projection;
- target/cwd identity;
- whether output was truncated or masked.

Do not turn a transport error into an invented process result.

### Read-only means read-only

A read capability must not smuggle mutation through helpers, hooks, aliases, generated files, or “convenient” fallback commands.

If a task actually needs mutation, expose a separate effect boundary with its own authority and verification.

### Fail closed on ambiguity

Reject unsupported executable forms, unresolved targets, invalid encoding, unsafe paths, and ambiguous parsing. A safe failure is preferable to guessing what the caller meant.

## Cross-platform behavior

Define semantics first and platform adapters second. Windows, Linux, and macOS implementations may use different process APIs, but should preserve the same observable contract:

- the same capability intent;
- equivalent target containment;
- equivalent bounds;
- equivalent success/failure meaning;
- equivalent privacy treatment.

Platform parity tests should include negative cases, not only happy-path output.

## Suggested negative tests

At minimum, test that the boundary rejects or safely handles:

1. path traversal outside the allowed root;
2. unsupported executable or argument shape;
3. shell metacharacters when no shell is expected;
4. timeout or hung process;
5. oversized output;
6. undecodable or malformed output;
7. a read-only capability that attempts a write;
8. sensitive output that must be masked;
9. a missing or changed target root.

## Non-goals

This policy does not define a production scheduler, remote execution protocol, recovery algorithm, provider selection strategy, privileged command catalog, or machine topology.

It is a reusable public safety contract for small local process capabilities.
