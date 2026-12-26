# Review release evidence

Audit a pre-release evidence packet across exact revision digest, deterministic checks, licensing, secret scanning, cumulative disclosure, and live delivery status before owner sign-off.

**Best for:** Pre-publication checks before flipping repo visibility, cutting a package release, deploying static hosts, or approving catalog entries. **When not to use:** Skip during early exploratory coding where no release or deployment gate is yet under review. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [review-release-evidence.md](review-release-evidence.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Supply candidate revision hash/digest, build/test receipts, license/secret scan outputs, and target delivery surface. Require strict stage separation (`built` vs. `staged preview` vs. `live deployed`), staleness detection against current bytes, and a bounded recommendation.
3. Review the companion [conformance suite](../evals/review-release-evidence/review-release-evidence-conformance.README.md) and record concrete outcomes for your environment.

## Example

A pre-release audit detects that unit tests passed on an earlier commit while the latest doc edit altered the manifest digest and the live static preview has not yet been re-built.

## Known limitations

Produces a readiness recommendation (`READY_FOR_OWNER_APPROVAL`, `NEEDS_EVIDENCE_OR_FIXES`, or `HOLD`) only; carries zero commit, push, deploy, or publish authority.

## FAQ

### Does a green local build or clean secret scan auto-approve release?

No. Owner sign-off, disclosure review, and live delivery verification remain separate stages and authorities.

### Why verify exact commit or content digest parity across all checks?

Checks run against older uncommitted files silently go stale after final pre-release edits unless bound to exact target bytes.

### Where are license and verification records kept?

Under [MIT](../LICENSE) with `passing` verification (`L1/L2` structural and contract validation; live model benchmarks L3–L5 tracked separately) in [registry entry](../registry/entries/review-release-evidence.json).
