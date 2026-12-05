# Git Diff Patcher conformance

Synthetic review scenarios for the git diff patcher Skill.

This suite contains **9 synthetic cases** for [GDP Workspace](../../skills/git-diff-patcher/README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [GDP Workspace artifact](../../skills/git-diff-patcher/SKILL.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind git-diff-patcher` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired git-diff-patcher`.

## Cases

- `exact-selected-workspace`
- `disconnected-connector-does-not-imply-fallback`
- `current-descriptors-override-memory`
- `preflight-is-not-apply`
- `dirty-work-is-preserved`
- `partial-apply-remains-partial`
- `uncertain-patch-reconciles-before-retry`
- `checks-are-distinct-from-file-effects`
- `publication-requires-separate-intent`

## Example case

- **Given:** There are two similarly named workspaces and a demonstration workspace.
- **When:** The user requests a patch for the real project.
- **Expected:** Bind the intended workspace before reading or proposing a change; never silently choose the demo.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for GDP Workspace. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No. The [registry record](../../registry/entries/git-diff-patcher-conformance.json) records the current verification evidence; release eligibility and disclosure approval remain separate.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
