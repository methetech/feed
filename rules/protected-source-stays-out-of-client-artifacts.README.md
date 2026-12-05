# Protected source stays out of client artifacts

Protect private implementation at the distribution boundary by allowlisting client dependencies and inspecting final artifacts, not by relying on repository privacy or import conventions.

**Best for:** Preparing a distributable SDK, desktop app, web bundle or release archive. **When not to use:** 100% public open-source libraries with no private companion service, internal modules, or restricted source boundary. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [protected-source-stays-out-of-client-artifacts.md](protected-source-stays-out-of-client-artifacts.md). Add the native rule to the relevant agent guidance or engineering review checklist.
2. Classify intended client code, public contracts and protected implementation. Allowlist dependencies, review generated and transitive files, and inspect the final distributed artifact.
3. Review the companion [conformance suite](../evals/protected-source-stays-out-of-client-artifacts/protected-source-stays-out-of-client-artifacts-conformance.README.md) and record concrete evidence for your own environment.

## Example

Check a packaged client for server-only modules and generated private resources, even if source imports looked clean.

## Known limitations

Advisory rule only; allowlisting client dependencies and inspecting built archives/bundles must be enforced in automated packaging and release checks.

## FAQ

### Does a private source repository protect shipped code?

No. Recipients can inspect distributed artifacts; source privacy is not a packaging boundary.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/protected-source-stays-out-of-client-artifacts.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
