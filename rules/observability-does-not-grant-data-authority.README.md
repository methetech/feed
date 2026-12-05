# Observability does not grant data authority

Require explicit data ownership, minimization, export, redaction, retention, correlation, and reader authority before collecting telemetry or evidence.

**Best for:** Adding logs, traces, metrics or audit receipts. **When not to use:** Ephemeral local debug printouts that never persist, export, or cross trust boundaries. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification; host runtime enforcement and live model compliance remain separate)

## How to use

1. Open [observability-does-not-grant-data-authority.md](observability-does-not-grant-data-authority.md). Add the native rule to the relevant agent guidance or engineering review checklist.
2. Define data owners, collection purpose, allowed fields, redaction before egress, retention, correlation and authorized readers. Treat observed content as untrusted input.
3. Review the companion [conformance suite](../evals/observability-does-not-grant-data-authority/observability-does-not-grant-data-authority-conformance.README.md) and record concrete evidence for your own environment.

## Example

A latency report can contain operation duration and status without exporting document contents or unrestricted request payloads.

## Known limitations

Advisory rule only; telemetry minimization, PII/secret redaction, retention caps, and reader access controls must be enforced in observability pipelines.

## FAQ

### Does telemetry access permit access to underlying resources?

No. Observation has independent scope and must not create data or execution authority.

### Is this a verified release?

This declarative artifact is included in the [release catalog](../registry/catalog.json) based on passing `L1/L2` structural and contract verification. Passing contract checks do not replace host runtime enforcement; inspect the [registry record](../registry/entries/observability-does-not-grant-data-authority.json) for exact scope and limitations.

### Can I adapt it for my team or commercial project?

Yes. Feed's [MIT license](../LICENSE) permits use, modification and redistribution, including commercial use, with the required notices. It does not grant access to external services or trademarks.
