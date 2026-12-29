# Preview-bound cloud mutations

Bind every agent-mediated cloud, database, DNS, or deployment change to an exact preview digest, scoped autopilot blast-radius limits, verified preconditions, and zero-context secret handling.

**Best for:** Cloud infrastructure automation, managed database migrations and conditional SQL mutations, DNS/edge configuration changes, and cross-provider secret rotation workflows. **When not to use:** Purely local scratch-file edits or read-only cloud diagnostics where no remote state or secret is modified. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract verification; host runtime enforcement and live model behavioral compliance remain tracked separately)

## How to use

1. Open [preview-bound-cloud-mutations.md](preview-bound-cloud-mutations.md) and adopt the rule in cloud tool contracts, deployment playbooks, or agent operating instructions.
2. Pair every mutating cloud operation with a read-only preview returning an exact target-bound digest and TTL, enforce fail-closed human escalation outside scoped automation bounds, and verify receipts and postconditions before claiming success.
3. Review the companion [conformance suite](../evals/preview-bound-cloud-mutations/preview-bound-cloud-mutations-conformance.README.md) and test candidate workflows with `python -B scripts/eval_review.py --blind preview-bound-cloud-mutations`.

## Example

An agent previews a conditional production SQL update and a DNS `SVCB` record upsert, obtains target-bound digests within an active 24-hour preview window, verifies affected-row postconditions after apply, and rotates a shared webhook secret on-device across providers without ever reading the secret string into model context.

## Known limitations

Declarative engineering rule; cryptographic digest enforcement, lease TTL checks, circuit breakers, and secret-redacting brokers must be implemented by the underlying tool runtime.

## FAQ

### How does scoped autopilot stay safe without prompting on every routine change?

By constraining pre-authorization to explicit low-blast-radius operations, environments, time-bounded leases, and failure circuit breakers while keeping destructive, IAM, and apex-DNS changes gated on explicit human confirmation.

### Why is a zero-row conditional SQL execution not treated as success?

In compare-and-swap or time-guarded SQL mutations, `0 rows affected` usually means the precondition failed (stale state or expired window). Reporting success when nothing changed hides silent state drift.

### Is this rule open source?

Yes. It is released under the [MIT license](../LICENSE) in the [release catalog](../registry/catalog.json) with `passing` `L1/L2` contract verification; see the [registry record](../registry/entries/preview-bound-cloud-mutations.json).
