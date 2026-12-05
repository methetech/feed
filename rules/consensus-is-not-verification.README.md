# Consensus is not verification

Prevent correlated agent reviews, paraphrased summaries, or majority voting from masquerading as independent evidence or overriding policy boundaries.

**Best for:** Multi-agent review setups, research synthesis, and architecture critiques prone to echo chambers. **When not to use:** Do not invoke extra adversarial reviews when a deterministic compiler, linter, or unit test already proves the property. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [consensus-is-not-verification.md](consensus-is-not-verification.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Adopt in review and multi-agent guidelines. Require lineage tracing so shared-source echoes count once, enforce blinded inspection of raw diffs/logs before reading author framing, and resolve factual disputes with targeted checks instead of voting.
3. Review the companion [conformance suite](../evals/consensus-is-not-verification/consensus-is-not-verification-conformance.README.md) and record concrete outcomes for your environment.

## Example

Three summaries claim a timeout was fixed based on one note; an independent reviewer inspects the raw test log, discovers the suite only tested mocks, and flags the correlated blind spot.

## Known limitations

Does not design or implement multi-agent orchestration; defines review hygiene within existing workflows.

## FAQ

### Can an AI reviewing its own output serve as independent verification?

No. Self-critique helps surface missing cases as hypotheses, not independent confirmation of correctness.

### When does consensus actually add zero value?

When all agreeing parties read the same faulty summary instead of raw artifacts, or when deterministic checks can decide the factual question directly.

### Why is verification marked passing here?

Declarative `L1/L2` contract tests verify rule wording and all 7 conformance obligations (`tests/test_strategic_revision_verification.py`). Runtime model compliance remains unmeasured. See [registry](../registry/entries/consensus-is-not-verification.json) and [MIT](../LICENSE).
