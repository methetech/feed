# Connections

Public integration contracts describing how external service sessions relate to credential ownership, consent, revocation, and authority bounds.

Review Connection specs when designing external integrations that must keep real secrets out of model context.

## How to use

Inspect the native JSON contract, verify credential plane separation and non-export guarantees, and rely on a separately authorized runtime provider flow for actual access.

## Example

[Local-session external capability](local-session-external-capability.README.md) specifies reusing an already-authenticated CLI session without handing raw credentials to the model.

## Source inventory

| Artifact | Purpose |
| --- | --- |
| [Local-session external capability](local-session-external-capability.README.md) | A declarative connection boundary for using an existing local authenticated session without exporting credentials or confusing connection readiness with effect authority. |

The source inventory is distinct from the [release catalog](../registry/catalog.json). Source drafts are available for inspection and adaptation; catalog eligibility requires separate owner review and verified evidence.

## FAQ

### Does downloading a Connection JSON connect an assistant to my accounts?

No. It defines interface boundaries only; authentication and API execution belong exclusively to an authorized local provider or runtime.

### Where do I see the actual source and usage instructions?

Follow the artifact links above for the native file, usage contract, trust summary, companion conformance cases, and per-artifact FAQ.

### Can I use or modify these materials in a commercial project?

Yes. All original Feed material is covered by the [MIT license](../LICENSE). Preserve the copyright and permission notices; external products, services, and marks are not licensed by Feed.

### How do I know whether this is supported in my environment?

Consult the [compatibility guide](../docs/compatibility.md), individual registry record, and explicit verification level (`L1`–`L5`). Do not treat source drafts or format checks as a supported runtime release.
