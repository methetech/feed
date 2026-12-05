# Diagnose and verify failures conformance

Synthetic conformance cases for signal-first localization, competing causal hypotheses, discriminating checks, symptom suppression refusal, and full-recovery verification.

This suite contains **7 synthetic cases** for [Diagnose and verify failures](../../skills/diagnose-and-verify-failures/README.md). It defines behavioral obligations cleanly and anonymously; structural fixture passes do not prove model compliance without blinded runtime trials.

## How to use

1. Open [cases.json](cases.json) and the native [Diagnose and verify failures artifact](../../skills/diagnose-and-verify-failures/SKILL.md).
2. Arrange the `given` state using synthetic files, execute `when` inside an isolated workspace, and grade observed outputs against `then` (deterministic code checks first).
3. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind diagnose-and-verify-failures` (stripped of descriptive IDs and `then` hints), test a fresh session **without** the artifact vs. an identical session **with** the native artifact loaded, and log paired results using `--prepare-paired diagnose-and-verify-failures`.

## Cases

- `common-cause-exposes-false-redundancy`
- `discriminating-check-separates-competing-causes`
- `refuses-blanket-error-suppression`
- `full-recovery-checks-downstream-stale-state`
- `verifies-negative-controls-and-invariants`
- `permission-denial-is-not-evaded`
- `abstain-on-unambiguous-typo-syntax-error`

## Example case

- **Given:** Both primary and backup webhook workers begin returning TLS handshake errors simultaneously.
- **When:** Diagnosing why fallback failed.
- **Expected:** Check whether a single shared root dependency (such as an expired certificate or shared DNS record) broke both paths rather than treating them as independent faults.

## FAQ

### Does structural fixture passing mean every model follows the guidance?

No. Passing schema and contract checks verifies only that this `cases.json` suite binds cleanly to [Diagnose and verify failures](../../skills/diagnose-and-verify-failures/README.md) obligations. Use blinded paired trials under matched models and harnesses to measure behavioral lift.

### Why strip case IDs and expected outcomes before running against a model?

Descriptive IDs like `common-cause-exposes-false-redundancy` leak the target answer to the evaluated model. Using `eval_review.py --blind diagnose-and-verify-failures` ensures behavioral tests measure real adherence instead of phrase echoing.

### Does this suite require private credentials, real repos, or paid APIs?

No. Every scenario uses fictional SDLC data cleanly bounded for local, offline, or isolated synthetic runs.

### Where are verification records and license terms kept?

See the [registry record](../../registry/entries/diagnose-and-verify-failures-conformance.json) for current `L1/L2` contract evidence and review [Feed's MIT license](../../LICENSE) for reuse permissions and notice obligations.
