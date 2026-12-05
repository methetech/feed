# Bounded local command execution

A narrow local process boundary using explicit argv, scoped working directories, resource bounds, fail-closed validation, and observable process evidence.

**Best for:** Exposing a narrowly scoped local process operation. **When not to use:** In-process library calls or sandboxed pure computations that do not spawn OS child processes. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [bounded-local-command-execution.md](bounded-local-command-execution.md). Adopt the native policy as requirements for deterministic enforcement in your own system.
2. Specify an executable and literal argv shape, an exact working directory, an operation allowlist, one total deadline and bounded stdout/stderr. Define denial and receipt behavior; implement the checks in the target runtime.
3. Review the companion [conformance suite](../evals/bounded-local-command-execution/bounded-local-command-execution-conformance.README.md) and record concrete evidence for your own environment.

## Example

For a file inventory, reject an out-of-root working directory and treat unexpected shell metacharacters as literal input or reject them.

## Known limitations

Declarative policy only; argv allowlisting, working-directory containment, deadlines, and output caps must be enforced deterministically by the host runtime.

## FAQ

### Does this provide a ready-made command allowlist?

No. The policy describes guarantees; each adopter must define and enforce its own narrow operations.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/bounded-local-command-execution.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
