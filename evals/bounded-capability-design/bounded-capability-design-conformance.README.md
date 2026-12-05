# Bounded capability Pack conformance

Synthetic checks for references-only Pack composition, member resolution, semantic and license preservation, non-widening authority, release eligibility, distribution review and decomposable public-safe composition.

This suite contains **10 synthetic cases** for [Bounded capability design](../../packs/bounded-capability-design.README.md). It specifies expected behavior, not an executable test runner or a measured pass rate.

## How to use

1. Open [cases.json](cases.json) and the associated native [Bounded capability design artifact](../../packs/bounded-capability-design.json).
2. For each case, arrange the `given` conditions using synthetic data, exercise `when` through an authorized implementation or evaluation harness, and compare the observable result against `then`.
3. Record the case ID, exact implementation or agent version, evidence, result and any limitation. Mark missing evidence as unverified, not a pass.

4. **Try it yourself ("Feed Labs" Baseline vs. With Feed):** Export blinded scenarios with `python -B scripts/eval_review.py --blind bounded-capability-design` (stripped of descriptive IDs and `then` hints), compare a fresh baseline session against an identical session with the native artifact loaded, and log paired results using `--prepare-paired bounded-capability-design`.

## Cases

- `references-only-composition-does-not-copy-members`
- `member-native-semantics-are-preserved`
- `member-license-and-provenance-survive-composition`
- `pack-cannot-widen-member-authority`
- `discovery-is-not-effect-authority`
- `all-members-and-use-order-resolve`
- `member-ineligibility-blocks-full-pack-release`
- `future-executable-members-require-transitive-review`
- `composition-remains-public-safe`
- `pack-remains-decomposable`

## Example case

- **Given:** A Pack composes several independently registered Feed artifacts.
- **When:** The Pack is consumed or reviewed.
- **Expected:** Composition is expressed through references to member IDs and ordering rather than by copying, rewriting or embedding the member artifacts.

## FAQ

### What does this suite actually establish?

It defines the expected conformance obligations for Bounded capability design. Assess the individual outcomes rather than treating fixture validity as runtime success.

### Do I need a particular provider or real account?

No provider-specific setup is prescribed by the fixture format. Use synthetic targets and a compatible, authorized evaluation environment; avoid live credentials and real side effects.

### Does passing these cases make the artifact a release?

No. The [registry record](../../registry/entries/bounded-capability-design-conformance.json) records the current verification evidence; release eligibility and disclosure approval remain separate.

### What license applies?

The original fixture and this guide are [MIT-licensed](../../LICENSE); preserve the notices if you reuse them.
