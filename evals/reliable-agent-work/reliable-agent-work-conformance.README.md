# Reliable agent work conformance

Synthetic conformance cases verifying references-only Pack structure across 12 core reliability artifacts, independent member extractability, non-widening bounds, and release closure.

This suite contains **6 synthetic cases** for [Reliable agent work](../../packs/reliable-agent-work.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Reliable agent work artifact](../../packs/reliable-agent-work.json).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind reliable-agent-work` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired reliable-agent-work`.

## Cases

- `composes-12-members-matching-use-order-and-registry`
- `composition-grants-no-filesystem-or-deploy-authority`
- `supports-task-selective-member-decomposability`
- `unverified-skill-member-blocks-pack-release`
- `preserves-independent-mit-notices-across-members`
- `executable-flag-tampering-fails-closed`

## Example case

- **Given:** Consumer loads `packs/reliable-agent-work.json`.
- **When:** Validating manifest integrity.
- **Expected:** Resolve all 12 registered IDs cleanly with matching `useOrder`, exact registry `related` set, and `references-only` flags.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Reliable agent work](../../packs/reliable-agent-work.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `composes-12-members-matching-use-order-and-registry` leak the target answer to the evaluated model. Using `eval_review.py --blind reliable-agent-work` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/reliable-agent-work-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
