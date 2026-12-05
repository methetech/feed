# Repetition requires justification

Eliminate blind command retries, redundant test re-runs, ritual multi-turn hoops, and duplicated configs/instructions unless new signal or recovery requires them.

**Best for:** Agent tooling efficiency, prompt/config architecture hygiene, and diagnosing stuck retry loops. **When not to use:** Do not block deliberate idempotent retries that follow explicit state reconciliation or fault recovery. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [repetition-requires-justification.md](repetition-requires-justification.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Adopt in engineering and agent guidance. Reject identical retries without new input/diagnosis, verify existing canonical owners before duplicating rules or schemas, and compile stable deterministic repetition into tested scripts.
3. Review the companion [conformance suite](../evals/repetition-requires-justification/repetition-requires-justification-conformance.README.md) and record concrete outcomes for your environment.

## Example

Instead of hand-editing 35 JSON entries across 10 turns or re-running an unchanged failing test 3 times, the agent diagnoses the root failure once and runs one deterministic, dry-run-checked script.

## Known limitations

Does not automatically inspect tool loops at runtime; pairs with `reduce-repetitive-agent-work` and loop diagnostics.

## FAQ

### When IS repeating a command or check justified?

When inputs, target files, environment variables, or preconditions actually changed — or after reconciling an unknown non-idempotent failure state.

### Why tie instruction duplication to command repetition?

Duplicating rules across repo/user/skill tiers creates both token overhead and contradiction drift over time.

### What verification and license apply?

Declarative `L1/L2` contract verification is `passing` (`tests/test_strategic_revision_verification.py`); open-source [MIT](../LICENSE). See [registry](../registry/entries/repetition-requires-justification.json).
