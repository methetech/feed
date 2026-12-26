# Diagnose and verify failures

Diagnose software and system failures using evidence-guided localization, competing causal hypotheses, bounded discriminating checks, and full-recovery verification without masking symptoms.

**Best for:** Debugging bugs, test failures, regressions, routing/build mismatches, and multi-symptom incidents. **When not to use:** Obvious single-line syntax or compiler errors whose exact file, line, and cause are already unambiguous. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../../LICENSE) ([bundled notice](LICENSE))
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Installation side effects:** Declared files only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [SKILL.md](SKILL.md). Keep the entire Skill directory intact when installing through your runtime's Agent Skills mechanism.
2. Provide the observed failure signature, affected version, and relevant context. Expect the agent to separate co-occurring symptoms from common causes or cascades, propose a bounded discriminating check before editing, and verify both the fix and retained invariants.
3. Exercise the companion [conformance suite](../../evals/diagnose-and-verify-failures/diagnose-and-verify-failures-conformance.README.md) with multi-cause and symptom-masking scenarios.

## Example

Facing HTTP 404 on `/api/reports`, the agent separates backend route registration, reverse-proxy path rewriting, and stale CDN artifacts with one read-only route-table vs. proxy-config check before applying a minimal proxy fix and testing both valid and nonexistent routes.

## Known limitations

This Skill guides diagnostic reasoning; executing probes or fixes still requires appropriate environment access and explicit authorization for any mutating step.

## FAQ

### Why separate common-cause failures from causal cascades?

Two services failing simultaneously often share one hidden dependency (such as a certificate, DNS zone, or shared parser). Treating them as a cascade wastes time patching the wrong service and hides false redundancy.

### What is "recovery debt" after fixing a failure?

Temporary flags, disabled checks, widened permissions, stale caches, or emergency overrides left behind after service restarts. Full recovery requires reconciling downstream state and removing temporary bypasses.

### Why reject symptom suppression like blanket try/catch or returning "healthy" on probe errors?

Because masking failures turns observable defects into silent data corruption or false operational confidence. Failed probes must report `unknown`, `stale`, or explicit error states per contract.

### Under what license is this Skill distributed?

Original Feed material is distributed under [MIT](../../LICENSE); preserve the [bundled MIT notice](LICENSE) with the directory. Inspect [the registry record](../../registry/entries/diagnose-and-verify-failures.json) for current evidence.
