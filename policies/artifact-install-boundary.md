# Artifact install boundary

**Family:** Policy
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft
**Enforcement:** Reference policy; adopters must implement enforcement in their own runtime or installer. A Markdown policy document does not enforce installation security on its own.

Installing an agent Skill, prompt, rule, hook, or plugin is a supply-chain action, not harmless text loading. Loaded instruction packages can carry scripts, references, dependencies, or prompt-injection payloads that alter agent behavior.

## Required install-boundary controls

Any installer, client, or operator workflow adopting this policy must enforce all six controls before activating a third-party or external artifact:

1. **Pinned source provenance:** Resolve the artifact to an exact immutable revision, tag digest, or verified content hash — never silently pull an unpinned mutable branch and describe it as verified.
2. **File-manifest & digest integrity:** Verify SHA-256 digests and byte bounds for every file in the package (including bundled `references/`, `scripts/`, and `assets/`). Invalidate prior approval if any file drifts.
3. **Target path containment:** Confine installed files strictly inside the authorized destination directory. Reject absolute paths, `..` traversal, symlinks, reparse points, and unexpected overwrite of sibling configs (such as client settings or system hooks).
4. **Explicit capability & effect disclosure:** Inspect and surface whether the package contains executable scripts, requests network access, requires credentials, declares external dependencies, or modifies files outside its bundle. A self-declared metadata flag is not proof — verify against actual file contents.
5. **No automatic authority expansion:** Installing or discovering an artifact must **never** auto-approve tool execution, elevate filesystem/network permissions, register background hooks, or grant access to host credentials.
6. **Clean uninstall & reversibility:** Keep installation footprints declarative and self-contained so removing the artifact leaves no hidden hooks, modified global rules, or lingering background tasks.

## Fail-closed behavior

Fail closed and abort installation without writing partial files when:

- a checksum or signature check fails or is unavailable where required;
- any file escapes destination containment or uses a symlink;
- an undeclared executable or unexpected configuration file appears in the bundle;
- license or provenance obligations are missing or incompatible with local policy.

## Completion test

An installation boundary satisfies this reference policy only when a runtime mechanically enforces source pinning, manifest integrity, path containment, non-widening permissions, and fail-closed rejection on negative test fixtures.
