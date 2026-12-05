# Profiles

Named declarative JSON configuration presets capturing bounded observational or isolated evaluation assumptions without expanding authority.

Use a Profile preset to anchor non-widening capability bounds in reviewers or isolated evaluation runners.

## How to use

Inspect the native `.json` fields, compute effective permissions exclusively by non-widening intersection with host policy, and verify activation never implies execution or authorization rights.

## Example

Pair [Least-authority observer](least-authority-observer.README.md) with read-only repo inspection or [Local evaluation](local-evaluation.README.md) with isolated synthetic Skill runs.

## Source inventory

| Artifact | Purpose |
| --- | --- |
| [Least-authority observer](least-authority-observer.README.md) | A declarative observational runtime Profile whose effective capabilities are computed by non-widening intersection and whose activation grants neither mutation nor effect authority. |
| [Local evaluation](local-evaluation.README.md) | Declarative runtime preset for executing repeatable, blinded agent and Skill evaluations in disposable synthetic workspaces without mutating live repositories, accessing real secrets, or opening default network egress. |

The source inventory is distinct from the [release catalog](../registry/catalog.json). Source drafts are available for inspection and adaptation; catalog eligibility requires separate owner review and verified evidence.

## FAQ

### Does activating a Profile grant permissions or OS containerization?

No. Activation metadata explicitly marks `activationIsAuthorization: false` and `activationIsEnforcement: false`; the host environment owns real isolation.

### Where do I see the actual source and usage instructions?

Follow the artifact links above for the native file, usage contract, trust summary, companion conformance cases, and per-artifact FAQ.

### Can I use or modify these materials in a commercial project?

Yes. All original Feed material is covered by the [MIT license](../LICENSE). Preserve the copyright and permission notices; external products, services, and marks are not licensed by Feed.

### How do I know whether this is supported in my environment?

Consult the [compatibility guide](../docs/compatibility.md), individual registry record, and explicit verification level (`L1`–`L5`). Do not treat source drafts or format checks as a supported runtime release.
