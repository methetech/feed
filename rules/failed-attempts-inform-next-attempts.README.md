# Failed attempts inform next attempts

Capture exact failure mode, classification, and ruled-out premises after every error or falsified experiment so follow-up steps change strategy instead of looping.

**Best for:** Debugging, test troubleshooting, handoffs, and keeping agents out of repeated dead-end retry loops. **When not to use:** Not needed to log transient syntax typos already fixed immediately in the same line edit. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [failed-attempts-inform-next-attempts.md](failed-attempts-inform-next-attempts.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Adopt in diagnostic and handoff templates. Require four minimal fields before retrying a failed path (attempted action, failure signal, classification, ruled-out premise), prohibit blind identical retries, block evasion across permission boundaries, and preserve failure notes across handoffs.
3. Review the companion [conformance suite](../evals/failed-attempts-inform-next-attempts/failed-attempts-inform-next-attempts-conformance.README.md) and record concrete outcomes for your environment.

## Example

After `curl` inside an isolated sandbox fails due to offline egress policy, the agent records "offline network boundary (`permission`), not endpoint bug" instead of writing a Python script to bypass network restrictions.

## Known limitations

Requires host or workflow integration (such as `context-handoff`) to pass negative knowledge into new sessions.

## FAQ

### What is "negative knowledge" in software workflows?

Verified records of what did not work and why — preventing future sessions or teammates from spending tokens and time re-running the exact same failed approach.

### How does this prevent sandbox evasion?

When a check fails with a permission boundary, the rule explicitly requires reporting the blocker rather than trying another binary to route around it.

### What is the verification status?

Declarative `L1/L2` contract tests are `passing` (`tests/test_strategic_revision_verification.py`), [MIT-licensed](../LICENSE). See [registry](../registry/entries/failed-attempts-inform-next-attempts.json).
