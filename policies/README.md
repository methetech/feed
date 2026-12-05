# Policies

Declarative security, isolation, and lifecycle state boundaries for adopters implementing runtime installers, sandboxes, and tool execution controls.

Adopt a policy when your system needs deterministic enforcement requirements rather than advisory prompting.

## How to use

Read every mandatory control and fail-closed trigger in the native policy document, implement those invariants mechanically in code or sandboxing, and exercise all negative escape fixtures.

## Example

Apply [Artifact install boundary](artifact-install-boundary.README.md) when building a Skill loader, [Evaluation output isolation](evaluation-output-isolation.README.md) for local benchmark harnesses, or [Capability and authority separation](capability-authority-separation.README.md) across connectors.

## Source inventory

| Artifact | Purpose |
| --- | --- |
| [Artifact install boundary](artifact-install-boundary.README.md) | Reference supply-chain security policy requiring source pinning, manifest SHA-256 verification, destination path containment, effect disclosure, non-widening permissions, and fail-closed rejection before installing third-party agent artifacts. |
| [Bounded local command execution](bounded-local-command-execution.README.md) | A narrow local process boundary using explicit argv, scoped working directories, resource bounds, fail-closed validation, and observable process evidence. |
| [Capability and authority separation](capability-authority-separation.README.md) | Keep capability discovery, authentication, request validity, authority, execution, and verification as distinct system states. |
| [Effect and evidence states](effect-and-evidence-states.README.md) | Keep requested, queued, executed, unknown, stale, and verified states distinct in agent and operator systems. |
| [Evaluation output isolation](evaluation-output-isolation.README.md) | Reference isolation policy keeping Skill and agent evaluations strictly inside disposable synthetic workspaces with zero real credentials, default-denied egress, bounded ignored output logs, and fail-closed blocking. |
| [Model-context secret boundary](model-context-secret-boundary.README.md) | Treat everything supplied to a model as disclosure-capable and keep true secrets behind deterministic capability boundaries. |

The source inventory is distinct from the [release catalog](../registry/catalog.json). Source drafts are available for inspection and adaptation; catalog eligibility requires separate owner review and verified evidence.

## FAQ

### Does placing a Policy Markdown file in a repo enforce security?

No. Every Feed Policy is a reference specification; adopters must implement mechanical checks in their actual runtime, sandbox, or installer.

### Where do I see the actual source and usage instructions?

Follow the artifact links above for the native file, usage contract, trust summary, companion conformance cases, and per-artifact FAQ.

### Can I use or modify these materials in a commercial project?

Yes. All original Feed material is covered by the [MIT license](../LICENSE). Preserve the copyright and permission notices; external products, services, and marks are not licensed by Feed.

### How do I know whether this is supported in my environment?

Consult the [compatibility guide](../docs/compatibility.md), individual registry record, and explicit verification level (`L1`–`L5`). Do not treat source drafts or format checks as a supported runtime release.
