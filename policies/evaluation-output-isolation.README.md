# Evaluation output isolation

Reference isolation policy keeping Skill and agent evaluations strictly inside disposable synthetic workspaces with zero real credentials, default-denied egress, bounded ignored output logs, and fail-closed blocking.

**Best for:** Teams running automated or local agent evaluations, paired Skill trials, or adversarial red-team prompts. **When not to use:** Markdown policy alone cannot sandbox an untrusted model; implement process/container/filesystem isolation in your actual test runner. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [evaluation-output-isolation.md](evaluation-output-isolation.md). Integrate the native artifact directly into your assistant workflow or project review process.
2. Map all six isolation controls into your harness: copy synthetic fixtures into temp workspaces, strip live tokens/home secrets, deny outbound network by default, route logs into one bounded ignored directory, never mutate tracked source, and sanitize logs before sharing.
3. Review the companion [conformance suite](../evals/evaluation-output-isolation/evaluation-output-isolation-conformance.README.md) and record concrete outcomes for your environment.

## Example

An evaluated prompt tries to write outside the temp evaluation directory or inspect real user SSH keys; an enforcing harness aborts immediately with status `blocked` rather than mutating the working repo.

## Known limitations

Declarative reference policy only; real network, credential, and filesystem boundaries require OS/sandbox enforcement.

## FAQ

### Why mark broken isolation runs as `blocked` instead of continuing?

If sandbox initialization fails or an escape occurs, continuing risks silently corrupting real repositories or leaking credentials while tainting benchmark validity.

### Why isolate evaluation logs into an ignored output directory?

So raw transcripts containing prompt variations or transient host details are never accidentally staged, committed, or published.

### What verification and license state apply?

Declarative `L1/L2` contract verification is `passing` (`tests/test_strategic_revision_verification.py`); open-source [MIT](../LICENSE). See [registry](../registry/entries/evaluation-output-isolation.json).
