# Define acceptance criteria

Convert a vague feature request or fix goal into falsifiable functional postconditions, negative/fail-closed cases, protected invariants, and right-sized proof checks.

**Best for:** Turning broad user asks into concrete verification contracts before writing code or delegating sub-tasks. **When not to use:** Avoid ceremony when acceptance is already pinned by a failing deterministic test case. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [define-acceptance-criteria.md](define-acceptance-criteria.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Provide the user ask, exact target repo/component, and known constraints. Ask for testable input-to-postcondition criteria, explicit negative cases, retained invariants that must not regress, cheapest reliable verification modality per item, and open owner questions.
3. Review the companion [conformance suite](../evals/define-acceptance-criteria/define-acceptance-criteria-conformance.README.md) and record concrete outcomes for your environment.

## Example

For a "make the catalog filter faster and cleaner" ask, output defines p95 search latency on a 500-item fixture, URL query state preservation on refresh, empty-state negative checks, and no regression on keyboard focus.

## Known limitations

Drafts test criteria before execution; does not run tests itself or invent missing product preferences without owner confirmation.

## FAQ

### Why separate syntactic checks from semantic acceptance?

Checking that an HTTP 200 returned or an ARIA label exists does not prove real persistence, keyboard usability, or end-to-end correctness.

### Why include negative and fail-closed criteria from the start?

Happy-path tests alone fail to catch broken permissions, malformed input handling, or stale cache bypasses.

### What is the verification and license state of this prompt?

Verification status is `passing` (`L1/L2` structural and contract validation; live model benchmarks L3–L5 remain tracked separately); original content is [MIT-licensed](../LICENSE). See the [registry record](../registry/entries/define-acceptance-criteria.json).
