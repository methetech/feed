# Local evaluation

Declarative runtime preset for executing repeatable, blinded agent and Skill evaluations in disposable synthetic workspaces without mutating live repositories, accessing real secrets, or opening default network egress.

**Best for:** Configuring local sandbox runners for paired Skill benchmarking (`L3–L5`) under reproducible, privacy-safe constraints. **When not to use:** Do not expect loading this JSON file to create a sandbox; your harness must implement and enforce every declared constraint. **Status:** Catalog release (`releaseEligible: true`; declarative `L1/L2` contract verified; host runtime enforcement remains separate).

## Trust summary

- **License:** [MIT](../LICENSE)
- **Executable scripts:** None
- **Network / credential access required:** No
- **External dependencies:** None
- **Use side effects:** Advisory / declarative contract only
- **Verification:** `passing` (Level 1–2 structural and executable contract verification via `tests/test_strategic_revision_verification.py`; runtime enforcement or behavioral compliance remains separate)

## How to use

1. Open [local-evaluation.json](local-evaluation.json). Read the native JSON preset and map its bounds explicitly in an isolated runner.
2. Inspect the native JSON keys (`workspaceIsolation`, `dataAndCredentials`, `effectBounds`, `reproducibility`, `activation`) and wire them to your container or temp-workspace runner. Confirm `activationIsAuthorization` and `activationIsEnforcement` remain `false` and runtime versions/digests are recorded per run.
3. Review the companion [conformance suite](../evals/local-evaluation/local-evaluation-conformance.README.md) and record concrete outcomes for your environment.

## Example

Before running `eval_review.py --blind` cases locally, an evaluation harness maps `local-evaluation.json` to mount a fresh synthetic repo copy in `/tmp`-style scratch storage with network disabled and model/harness version logging turned on.

## Known limitations

Pure declarative JSON configuration preset; grants zero permissions and enforces zero OS isolation without a supporting runtime.

## FAQ

### Does selecting `local-evaluation` automatically sandbox commands?

No. Notice `activation.activationIsEnforcement: false` — the host runner or container must enforce workspace, network, and credential isolation.

### Why require `recordModelAndVersion: true` inside the preset?

Because behavioral results without pinned model, runtime version, and artifact SHA-256 digests cannot be reproduced or fairly promoted.

### Is this profile contractually tested?

Yes: `L1/L2` structural and negative-mutation tests (`tests/test_strategic_revision_verification.py`) are `passing` under [MIT](../LICENSE). See [registry](../registry/entries/local-evaluation.json).
