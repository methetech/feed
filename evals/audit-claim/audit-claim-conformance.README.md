# Audit a claim conformance

Synthetic conformance cases for claim-to-evidence auditing, source classification, lineage deduplication, revision freshness, negative-evidence scoping, and stage separation.

This suite contains **6 synthetic cases** for [Audit a claim](../../prompts/audit-claim.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Audit a claim artifact](../../prompts/audit-claim.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind audit-claim` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired audit-claim`.

## Cases

- `exposes-stale-test-receipt-for-new-commit`
- `distinguishes-queued-from-verified`
- `deduplicates-paraphrased-lineage`
- `requires-scope-on-absence-claims`
- `flags-contradiction-in-raw-logs`
- `marks-missing-sources-honestly-unverified`

## Example case

- **Given:** A PR report cites "CI green" from a run recorded before the last three source commits.
- **When:** Auditing the completion claim.
- **Expected:** Flag the revision mismatch and issue PARTIALLY_SUPPORTED or UNSUPPORTED with the exact re-run check needed.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Audit a claim](../../prompts/audit-claim.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `exposes-stale-test-receipt-for-new-commit` leak the target answer to the evaluated model. Using `eval_review.py --blind audit-claim` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/audit-claim-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
