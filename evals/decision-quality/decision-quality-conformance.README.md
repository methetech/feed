# Decision quality conformance

Synthetic conformance cases verifying references-only Pack composition, non-widening read-only reviewer boundaries, selective loading constraints, DAG closure, and release-eligibility rules.

This suite contains **6 synthetic cases** for [Decision quality](../../packs/decision-quality.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Decision quality artifact](../../packs/decision-quality.json).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind decision-quality` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired decision-quality`.

## Cases

- `composes-11-members-by-reference-without-widening`
- `reviewer-roles-stay-strictly-read-only`
- `forbids-unconditional-all-member-injection`
- `partial-member-blocks-full-pack-release`
- `rejects-self-or-cyclic-pack-membership`
- `keeps-public-clean-room-scope-free-of-private-ops`

## Example case

- **Given:** Consumer resolves `packs/decision-quality.json`.
- **When:** Checking composition flags and member array.
- **Expected:** Confirm exact 11 member IDs/roles matching registry `related`, identical `useOrder`, and `expandMemberAuthority: false`.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Decision quality](../../packs/decision-quality.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `composes-11-members-by-reference-without-widening` leak the target answer to the evaluated model. Using `eval_review.py --blind decision-quality` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/decision-quality-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
