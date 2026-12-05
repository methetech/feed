# Publishing process

Feed is MIT-licensed and every committed artifact is authored for public disclosure. Repository visibility and artifact release are separate decisions.

## 1. Establish publication eligibility before authoring

Identify one eligible class from [DISCLOSURE_POLICY.md](../DISCLOSURE_POLICY.md):

- `PUBLIC-PRACTICE`
- `PUBLIC-INTERFACE`
- `PUBLIC-CONFORMANCE`

If the intended value depends on non-public implementation know-how, stop and keep the material internal. Do not place it in Feed with a “private” label.

## 2. Author through the public boundary

Use the intended public behavior/interface, public standards and legitimately redistributable sources. Follow the [clean-room public re-authoring guide](clean-room-reauthoring.md) when real private/live engineering work motivates the artifact.

Do not copy, summarize, mine or mechanically transform private implementation source, hidden prompts, runbooks, logs, internal schemas, incident records or operational documents. When internal work motivates the artifact, re-author the public artifact from first principles at the public abstraction level.

## 3. Record provenance and credit

Before review, record:

- artifact author/maintainer;
- original vs adapted status;
- upstream source and immutable revision when applicable;
- license and attribution obligations;
- any generated/exported forms.

Conversions must not erase credit.

## 4. Run disclosure review

Apply all five mandatory tests:

1. **Reconstruction** — would the artifact materially accelerate reproduction of a non-public differentiator?
2. **Operational advantage** — does it reveal private algorithms, decision criteria, tuning, control flow, state semantics or operational playbooks?
3. **Attack map** — does it materially improve understanding of private trust boundaries, permissions, exceptions or infrastructure?
4. **Substitution** — does it transfer implementation knowledge that substitutes for a material paid service rather than exposing useful capability or interoperability?
5. **Competitor email** — would the owner be comfortable sending the exact artifact unchanged to a capable competitor?

Record one outcome:

- `ALLOW`
- `REAUTHOR_OR_REDACT`
- `HOLD_INTERNAL`

`REAUTHOR_OR_REDACT` requires a fresh review. `HOLD_INTERNAL` means the artifact leaves this repository.

## 5. Validate native form and containment

Keep native files intact and add Feed metadata separately when required. Validate:

- native format;
- contained paths;
- local references;
- schema/versioned metadata;
- deterministic generated output;
- package boundaries.

Review generated files as publication output, not as harmless build artifacts.

For native Agent Skills, install `requirements-validation.txt` in an isolated Python environment. Run `python -B scripts/check_release_candidate.py --public-repo --local-venv` for a project-local `.venv`, or run `python -B scripts/validate_skills_ref.py` in an activated validation environment. The Windows/POSIX wrapper fails if the installed `skills-ref` version differs from the reviewed pin, validates every current Skill directory with the reference implementation, then runs Feed-owned containment and local-reference integrity checks. Security/executable-effect and disclosure review remain separate gates.

## 6. Review security and executable effects

Run `python3 scripts/check_publication_readiness.py` as the standard-library safe-to-open gate before release review. It inventories tracked and unignored files, rejects symlinks and misplaced executables, checks sensitive filenames, local-environment markers and credential-like assignments without printing matched values, revalidates Feed-owned Skill containment, proves deterministic registry output, validates registered Eval fixture identity and structure, validates Pack member/order/non-widening-authority invariants, and enforces release metadata preconditions.

`python3 scripts/check_eval_integrity.py` is the focused Eval gate. Every registered Eval must resolve to a repository-contained `evals/**/cases.json`, agree with its registry identity/disclosure/maturity metadata, contain a non-empty description, and provide unique kebab-case cases with non-empty `given`, `when`, and `then` fields. Orphan `cases.json` fixtures are rejected so public conformance evidence cannot silently bypass the registry.

Run `python3 scripts/check_git_history_readiness.py` separately before public release. It audits every blob reachable from current Git refs for sensitive filenames, local-environment markers and credential-like assignments while reporting only paths/object identities rather than matched values.

These gates are deterministic repository evidence, not substitutes for an external secret scanner, license review, runtime-specific validation or the human disclosure decision. A passing reachable-history audit also does not prove that unreachable objects, external caches or previously published copies never contained sensitive material.

- scan for secrets;
- inventory executable files and external URLs;
- inspect shell/process behavior and dependencies;
- document filesystem and network effects;
- verify no private endpoints or environment identities are embedded;
- never expose scanner findings containing secrets in public logs.

Automated scanning is evidence, not disclosure approval.

## 7. Run public-facing evals

Run declared evals in a bounded environment and record runtime/version, inputs, result and limitations. Failed or missing evidence must remain visible.

Only publish the conformance evidence deliberately selected for public release. Do not assume an internal regression or adversarial suite belongs in Feed.

## 8. Review compatibility and licensing

Original Feed material uses MIT; preserve upstream notices and review third-party permissions. A compatibility aspiration is not a passing test. Re-review any transformation that changes permissions, executable effects or semantics.

## 9. Generate and diff registry output

Generate stable sorted JSON without timestamps or machine-local paths. Repeat the build when practical and compare output. Review the complete diff, not only native source files.

Current staging commands:

- `python3 scripts/build_registry.py --check` validates sidecars, contained native paths, internal references and the committed canonical authoring index without writing files;
- `python3 scripts/build_feed_catalog.py --check` proves that the committed `registry/catalog.json` exactly matches the deterministic release-only projection without rewriting it;
- `python3 scripts/check_catalog_contract.py` validates that release-only catalog against its draft public schema, canonical encoding and current reviewed registry projection;
- `python3 scripts/build_registry.py` performs the same validation and rewrites `registry/index.json` only when deterministic output differs.

`registry/index.json` and `registry/catalog.json` serve different trust boundaries. The index inventories authoring artifacts and can contain entries that are not releasable. The catalog is the website/discovery contract and contains only artifacts that have passed release eligibility, approved-license and verification-evidence checks. Zero public artifacts is a valid catalog state.

`python3 scripts/check_release_candidate.py` composes the catalog contract with the other deterministic staging gates. A stale, schema-invalid or over-inclusive `registry/catalog.json` therefore blocks the normal staging pass rather than waiting for website deployment. Site integrations must consume the release catalog, not infer public visibility from staging registry entries.

## 10. Release approval

For a repository visibility change, follow [public repository readiness](public-repository-readiness.md) and run `python -B scripts/check_release_candidate.py --public-repo`; for a release-catalog candidate, use `--release`. Neither command grants publication authority.

An `ALLOW` disclosure result does not itself change repository visibility or publish an artifact. Release requires the normal owner/maintainer approval, licensing completion and applicable validation.

Deprecations should identify their replacement without silently rewriting older versions. Public signing, CI provider and installation support require explicit implementation decisions. This repository currently contains a validated authoring registry and draft artifacts, but no artifact is publicly released or installable by implication.
