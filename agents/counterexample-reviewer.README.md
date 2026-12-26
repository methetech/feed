# Counterexample reviewer

Read-only specialist review role that hunts for concrete failure triggers, shared-root dependencies, competing causes, and invariant regressions without manufacturing fake objections.

**Best for:** Stress-testing architecture proposals, outage diagnoses, edge-case security changes, and failover plans. **When not to use:** Skip on trivial typo or formatting edits where counterfactual stress analysis adds pure latency. **Status:** Released v1.0.0 MIT catalog artifact (L1/L2 structural & contract verified; L3–L5 live model benchmarks tracked separately).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and contract validation; live model benchmarks L3–L5 and runtime compatibility remain tracked separately)

## How to use

1. Open [counterexample-reviewer.md](counterexample-reviewer.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Supply the proposed change, contract, or diagnosis with read-only context. Require every reported objection to include a concrete triggering input/condition, observable failure consequence, and smallest discriminating test — explicitly forbidding generic keyword speculation.
3. Review the companion [conformance suite](../evals/counterexample-reviewer/counterexample-reviewer-conformance.README.md) and record concrete outcomes for your environment.

## Example

Reviewing an archive extractor finds a path-traversal edge case when Windows drive-letter prefixes bypass a naive `../` prefix check.

## Known limitations

Advisory read-only role; cannot run destructive fault injection or guarantee absence of undiscovered failures outside inspected scope.

## FAQ

### How does it stay distinct from performative skepticism?

It requires concrete triggering scenarios and observable consequences for every finding, stating cleanly when no material counterexample exists in reviewed scope.

### What is "false redundancy" in system reviews?

When two backups or checks appear independent at the service layer yet share one hidden failure root like DNS, auth storage, or a shared upstream library.

### Is this role runtime-verified?

Verification is `passing` (`L1/L2` structural and contract validation; live model benchmarks L3–L5 remain tracked separately); licensed [MIT](../LICENSE). See [registry](../registry/entries/counterexample-reviewer.json).
