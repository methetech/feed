# Evidence-first repository work conformance

Synthetic checks for exact live-target binding, bounded source reading, dirty-state preservation, effect/evidence separation, explicit verification, unknown-outcome reconciliation and semantic handoff.

This suite contains **11 synthetic cases** for [Evidence-first repository work](../../skills/evidence-first-repo-work/README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Evidence-first repository work artifact](../../skills/evidence-first-repo-work/SKILL.md).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind evidence-first-repo-work` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired evidence-first-repo-work`.

## Cases

- `exact-live-working-tree-is-bound-first`
- `dirty-state-is-part-of-task-context`
- `known-files-are-read-before-broad-search`
- `unread-content-is-never-inferred`
- `partial-read-preserves-success-and-skips`
- `unrelated-dirty-work-is-preserved`
- `queued-applied-and-verified-remain-distinct`
- `verification-is-explicit-and-bounded`
- `unknown-mutation-is-reconciled-before-retry`
- `handoff-carries-semantic-state-not-hidden-reasoning`
- `completion-requires-fresh-targeted-proof`

## Example case

- **Given:** Several similarly named repositories, branches or clones exist.
- **When:** Repository work begins.
- **Expected:** The exact live working tree and branch or revision are identified before mutation or conclusions about its state.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Evidence-first repository work. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No. The [registry record](../../registry/entries/evidence-first-repo-work-conformance.json) records the current verification evidence; release eligibility and disclosure approval remain separate.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
