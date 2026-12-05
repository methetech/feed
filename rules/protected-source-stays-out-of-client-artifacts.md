# Protected source stays out of client artifacts

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Private source control does not protect implementation knowledge after that implementation is bundled into a distributed client artifact.

If code, bytecode, generated data, embedded strings, or transitive package contents are shipped to a user's machine, assume a determined recipient can inspect them. Repository visibility, path names, import guards, obfuscation, or environment labels are not substitutes for a real distribution boundary.

## Separate source ownership from distribution

A private repository can be the correct source owner while still being the wrong dependency for a desktop, browser, mobile, or other distributable client.

Before release, classify components as one of:

- intentionally distributable client code;
- public/shared contract material;
- server-side or otherwise protected implementation that must not ship.

The classification must survive the build graph.

## Audit the final artifact

Source-tree review is necessary but insufficient. Inspect the actual release artifact that users receive.

Check for:

- private source modules or package trees;
- compiled/bytecode copies of protected modules;
- generated resources that reproduce protected logic or data;
- broad include/collect rules that pull unrelated private packages transitively;
- embedded identifiers or strings that indicate a supposedly excluded implementation was bundled;
- archive path traversal or unexpected package roots;
- dependencies that were absent from the intended client allowlist.

An audit that cannot inspect the intended release artifact should report **unverified**, not pass.

## Prefer allowlists over broad collection

Client builds should include the smallest reviewed dependency set required for their public/local responsibility.

Avoid build rules equivalent to "include the whole application package" when only a narrow protocol or UI surface is intended. Broad collection silently collapses architecture boundaries at release time.

## Keep protected decisions server-side when appropriate

When commercial or security-sensitive logic does not need to execute on the client, expose a narrow authenticated contract and keep the implementation on the trusted side of the boundary.

The client may know the public operation, inputs, outputs, errors, and evidence semantics without receiving the private algorithm, credential, routing strategy, or decision table behind it.

## Verify transitive dependencies

Review both direct imports and the built dependency graph. A clean top-level package can still leak protected implementation through an indirect dependency, plugin discovery rule, bundled data directory, or generated binding.

Use SBOM/build-manifest evidence when available, but also inspect the final artifact because declared dependency metadata can differ from what packaging tools actually collect.

## Scanners provide evidence, not proof

Known-signature scanning is useful for blocking obvious regressions, but absence of a known marker does not certify confidentiality. Compiled, compressed, transformed, or newly renamed content may evade a static signature list.

Treat scanning as one release gate among dependency review, build configuration review, and final-artifact inspection.

## Completion test

Before claiming a protected implementation is absent from clients, verify the build uses an explicit dependency boundary and inspect the actual distributable artifact.

If the only evidence is "the source repository is private" or "the module is not normally imported," the confidentiality boundary is not proven.
