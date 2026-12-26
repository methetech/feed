# Evidence reviewer

Read-only specialist review role that audits status reports, PR claims, and diagnoses for source independence, stage honesty, freshness, and scoped negative findings.

**Best for:** High-impact PR reviews, release readiness checks, and incident postmortems where false confidence is costly. **When not to use:** Avoid spawning an extra review role when a deterministic test or linter directly verifies the claim. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [evidence-reviewer.md](evidence-reviewer.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Load the role with read-only access to primary artifacts (raw diffs, test logs, manifests) **before** sharing author summaries. Expect an evidence inventory (`primary`, `derived`, `simulated`, `unverified`), gap list, and bounded verdict (`SUPPORTED_IN_SCOPE`, `PARTIALLY_SUPPORTED`, `UNSUPPORTED`, or `CONTRADICTED`).
3. Review the companion [conformance suite](../evals/evidence-reviewer/evidence-reviewer-conformance.README.md) and record concrete outcomes for your environment.

## Example

Reviewing a performance fix by checking raw profiler runs against the current commit detects that the claimed benchmark actually predates the serializer change.

## Known limitations

Read-only instruction contract carrying zero mutation, approval, or publication authority; runtime compliance depends on host model quality.

## FAQ

### Why inspect raw diffs and logs before reading the author summary?

Reading a persuasive narrative summary first anchors reviewers onto the author framing and makes shared blind spots harder to spot.

### Can Evidence reviewer approve merges or release promotions?

No. It returns auditable findings and verdicts so the responsible owner or gatekeeper can decide.

### What is the current verification level?

Verification status is `passing` (`L1/L2` structural and contract validation; live model benchmarks L3–L5 remain tracked separately). See [registry](../registry/entries/evidence-reviewer.json) and [MIT license](../LICENSE).
