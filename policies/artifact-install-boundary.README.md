# Artifact install boundary

Reference supply-chain security policy requiring source pinning, manifest SHA-256 verification, destination path containment, effect disclosure, non-widening permissions, and fail-closed rejection before installing third-party agent artifacts.

**Best for:** Engineering teams building Skill installers, plugin loaders, or client marketplaces that ingest external markdown/script packages. **When not to use:** Do not mistake reading this Markdown policy for runtime enforcement; install containment must be implemented in code. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [artifact-install-boundary.md](artifact-install-boundary.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Read the six mandatory install controls and map each one to mechanical checks in your installer: immutable source revision/digest pinning, whole-package manifest verification, symlink/traversal rejection, script/network scan disclosure, zero auto-granted permissions, and clean reversible uninstall.
3. Review the companion [conformance suite](../evals/artifact-install-boundary/artifact-install-boundary-conformance.README.md) and record concrete outcomes for your environment.

## Example

An installer receives a Skill bundle containing a symlink pointing outside its destination directory or an undeclared `scripts/` helper; enforcing this policy aborts cleanly without writing partial files.

## Known limitations

Reference security contract only (`Enforcement: Reference policy`); a Markdown file cannot intercept filesystem writes or network calls on its own.

## FAQ

### Why treat installing a Markdown Skill as a supply-chain event?

Skills often bundle executable `scripts/`, external `references/`, or adversarial instructions that can exfiltrate data or hijack agent behavior if installed unchecked.

### Is trusting a Skill JSON metadata flag enough for capability disclosure?

No. Installers must inspect actual directory contents to confirm no undeclared scripts, configs, or symlinks exist.

### How is this policy verified?

Declarative `L1/L2` contract tests verify all six controls and negative failure fixtures (`passing` in `tests/test_strategic_revision_verification.py`), [MIT](../LICENSE). Runtime enforcement depends on adopter implementation. See [registry](../registry/entries/artifact-install-boundary.json).
