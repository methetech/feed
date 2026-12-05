# Author portable agent artifacts conformance

Synthetic conformance cases for checking existing owners first, instruction economy, positive operational criteria, clean-room portability, and pairing with conformance tests.

This suite contains **7 synthetic cases** for [Author portable agent artifacts](../../skills/author-portable-agent-artifacts/README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Author portable agent artifacts artifact](../../skills/author-portable-agent-artifacts/SKILL.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind author-portable-agent-artifacts` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired author-portable-agent-artifacts`.

## Cases

- `checks-existing-owners-before-duplicating`
- `respects-progressive-disclosure-and-size-bounds`
- `includes-explicit-when-not-to-use-triggers`
- `strips-vendor-lockin-and-machine-paths`
- `distinguishes-advisory-rule-from-enforcement`
- `pairs-new-artifact-with-synthetic-cases-and-license`
- `prefers-code-fix-over-prose-when-mechanical`

## Example case

- **Given:** A contributor proposes a second retry-safety Rule duplicating checks already defined in an existing Workflow.
- **When:** Reviewing the draft.
- **Expected:** Check existing canonical owners first and refine or link the existing owner instead of creating conflicting copies.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Author portable agent artifacts](../../skills/author-portable-agent-artifacts/README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `checks-existing-owners-before-duplicating` leak the target answer to the evaluated model. Using `eval_review.py --blind author-portable-agent-artifacts` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/author-portable-agent-artifacts-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
