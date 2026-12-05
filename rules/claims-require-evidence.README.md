# Claims require evidence

Require technical state reports, compatibility statements, negative findings, and completion claims to cite concrete, revision-scoped evidence and keep lifecycle stages distinct.

**Best for:** Engineering guidelines, code-review checklists, and agent completion gates where optimistic status rounding causes rework. **When not to use:** Not a replacement for automated test runners or security scanners; acts as behavioral reporting discipline. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [claims-require-evidence.md](claims-require-evidence.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Include the native rule in repository guidance or review checklists. Verify agents keep `proposed`, `queued`, `applied`, `verified`, `deployed`, and `operationally observed` distinct, scope every absence claim, and mark blocked checks honestly.
3. Review the companion [conformance suite](../evals/claims-require-evidence/claims-require-evidence-conformance.README.md) and record concrete outcomes for your environment.

## Example

An assistant finishes editing a migration script in a sandbox lacking DB connectivity and reports "migration edited and syntax-checked; database execution blocked/unverified" rather than "database migration complete."

## Known limitations

Advisory rule only; deterministic CI/test scripts and human code review are still required to enforce proof mechanically.

## FAQ

### Why treat exit code 0 or HTTP 200 as insufficient proof?

Exit 0 only shows a process exited without signaling an error; HTTP 200 only proves serving, not that data persisted or UI semantics held.

### How should an agent report "not found" accurately?

By naming the exact search paths, tools, filters, and uninspected areas (such as generated code or untracked submodules).

### What level of verification does this rule hold?

Declarative contract verification is `passing` at `L1/L2` via executable unit checks (`tests/test_strategic_revision_verification.py`), which does not prove live agent compliance across models. See [registry](../registry/entries/claims-require-evidence.json) and [MIT license](../LICENSE).
