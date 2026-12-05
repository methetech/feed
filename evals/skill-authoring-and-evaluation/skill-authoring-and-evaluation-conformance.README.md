# Skill authoring and evaluation conformance

Synthetic conformance cases verifying 13-member authoring/evaluation Pack composition, install/isolation contract honesty, disclosure-review separation from publish authority, and release gating.

This suite contains **6 synthetic cases** for [Skill authoring and evaluation](../../packs/skill-authoring-and-evaluation.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Skill authoring and evaluation artifact](../../packs/skill-authoring-and-evaluation.json).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind skill-authoring-and-evaluation` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired skill-authoring-and-evaluation`.

## Cases

- `resolves-13-members-and-exact-order`
- `keeps-policies-and-profile-non-enforcing-references`
- `separates-disclosure-review-from-release-authority`
- `guards-against-adding-bloated-untested-skills`
- `blocks-pack-release-while-members-are-draft-partial`
- `forbids-copying-member-prose-into-pack-manifest`

## Example case

- **Given:** Validator inspects `packs/skill-authoring-and-evaluation.json`.
- **When:** Checking schema and registry.
- **Expected:** Resolve all 13 members across Skills, Prompts, Rule, Agents, Workflow, Policies, and Profile in matching `useOrder`.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Skill authoring and evaluation](../../packs/skill-authoring-and-evaluation.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `resolves-13-members-and-exact-order` leak the target answer to the evaluated model. Using `eval_review.py --blind skill-authoring-and-evaluation` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/skill-authoring-and-evaluation-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
