# Constraints survive context loss

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Context compaction, session resets, and handoffs drop operating constraints far more easily than feature descriptions. Active prohibitions, scope limits, and protected invariants must survive every transition intact.

## Preserve constraints explicitly across turns

Whenever summarizing, compacting, or handing off work, carry these forward explicitly rather than assuming the next turn will infer them:

- **Explicit prohibitions and scope limits** (read-only boundaries, no-deploy rules, untouched paths, privacy rules).
- **Protected invariants** (existing features, responsive layouts, schemas, or API contracts that must not regress).
- **Unresolved blockers and open states** — never let compaction rewrite an unfinished or uncertain item into a completed fact.
- **Explicit wake conditions** for paused or waiting tasks so continuation triggers stay observable.

## Re-anchor to live state after any context break

- After a reset or compaction, read authoritative live state (diffs, files, tests, receipts) before acting on a compressed summary.
- Treat prior session permissions, leases, and approvals as non-transferable until revalidated against current target identity and authority.
- Keep critical integrity and safety constraints compact and visible so they remain active even when detailed reference docs are unloaded.

## Completion test

Before acting after compaction or handoff, verify that every active user prohibition, scope boundary, and protected invariant is explicitly accounted for and live target state matches the summary.
