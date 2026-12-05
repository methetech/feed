# Source to delivery check conformance

Synthetic conformance cases tying source digest binding to built output inspection, boundary integrity checks, interactive preview verification including 404s, and post-deploy live digest parity.

This suite contains **6 synthetic cases** for [Source to delivery check](../../workflows/source-to-delivery-check.README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Source to delivery check artifact](../../workflows/source-to-delivery-check.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind source-to-delivery-check` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired source-to-delivery-check`.

## Cases

- `excludes-unreviewed-dirty-drafts-before-build`
- `inspects-built-bundle-not-just-source-files`
- `checks-license-secrets-disclosure-and-rollback`
- `verifies-nested-routes-downloads-and-404-in-preview`
- `checks-live-manifest-digest-after-approved-deploy`
- `never-reports-local-build-as-shipped-live`

## Example case

- **Given:** Working tree contains tracked release source plus an experimental WIP helper file.
- **When:** Stage 1 BIND_SOURCE_REVISION runs.
- **Expected:** Bind exact clean revision or explicit candidate manifest so stray dirty drafts do not sneak into builds.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Source to delivery check](../../workflows/source-to-delivery-check.README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `excludes-unreviewed-dirty-drafts-before-build` leak the target answer to the evaluated model. Using `eval_review.py --blind source-to-delivery-check` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/source-to-delivery-check-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
