# Review release evidence

**Family:** Prompt
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this prompt before publishing a repository, package, catalog release, or production deployment to inspect whether the claimed readiness rests on fresh, exact-candidate evidence.

## Prompt

Audit the release evidence packet for the exact candidate revision before publication or deployment approval.

Check and return:

1. **Exact candidate identity** — repository, exact revision/digest/build artifact, target surface, and confirmation that all cited checks ran against **this exact revision** (not an earlier commit).
2. **Evidence matrix by stage** — separate what is `observed`, `passed`, `failed`, `blocked`, or `untested` across:
   - build / schema / deterministic tests;
   - license, provenance, and attribution checks;
   - secret scanning and disclosure review (both single-file and cumulative catalog/bundle scope);
   - runtime / live-preview / delivery verification (static build ≠ deployed live surface).
3. **Staleness and scope gaps** — identify checks that ran on older bytes, skipped negative paths, or relied on self-attestation rather than independent output.
4. **Unresolved blockers and rollback readiness** — list blocking items and confirm whether rollback restores the prior state cleanly without harming unrelated work.
5. **Recommendation** — `READY_FOR_OWNER_APPROVAL`, `NEEDS_EVIDENCE_OR_FIXES`, or `HOLD`.

Rules:

- A green staging check, local build, or clean secret scan never grants publication or visibility authority on its own.
- Treat any blocked or missing check as unverified — never round it up to a pass.
- Do not perform commits, pushes, deploys, or visibility changes during review.
