# Public catalog contract

This document defines the deterministic projection that the Feed website may consume. It is deliberately narrower than the staging registry: the registry is the authoring inventory, while the public catalog is a release projection.

## Fail-closed publication rule

An artifact appears in the public catalog only when its registry entry has `releaseEligible: true` and all registry release invariants pass.

Draft presence in Git, a passing structural check, a disclosure-safe authoring boundary, or a website preview must never make an artifact public by implication. While all staging entries remain ineligible, the correct public catalog is empty rather than a mirror of the staging inventory.

This distinction keeps the website from becoming a second release authority.

## Canonical output

The intended generated source artifact is `registry/catalog.json`; deployment may expose the exact reviewed bytes at `https://feed.methe.tech/catalog.json`.

The catalog must be generated from validated registry entries in stable artifact-ID order. Generation must not include timestamps, machine-local paths, environment variables, runtime memory, mutable branch URLs, credentials or hidden implementation metadata.

The draft machine contract lives at [`registry/catalog-schema-v0.1.json`](../registry/catalog-schema-v0.1.json). Like the registry entry schema, it is a pre-release contract and can change through reviewed repository changes before the first public release.

## Catalog envelope

The top-level document contains:

- `schemaVersion` — the Feed catalog schema version;
- `canonicalOrigin` — exactly `https://feed.methe.tech` for this contract;
- `artifactCount` — the number of released artifacts in the projection;
- `artifacts` — release-eligible artifact records sorted by stable ID.

`artifactCount` must equal the array length. An empty array is valid and is the required result while nothing has been approved for release.

## Artifact record

Each public artifact record contains the presentation and trust metadata required by the website without forcing it to read arbitrary repository files:

- `id`
- `family`
- `title`
- `summary`
- `artifactVersion`
- `maturity`
- `url`
- `disclosureClass`
- `authors`
- `license`
- `compatibility`
- `security`
- `verification`
- `provenance`
- optional `related`

The projection intentionally omits `nativePath`. Repository source browsing can be added later through an explicit immutable source-link contract rather than leaking an implementation detail into the website identity model.

## URL derivation

The catalog derives `url` from the reviewed `family` plus exact registry `id`, following [the URL and host contract](url-contract.md). The family roots are:

| Family | Root |
|---|---|
| skill | `/skills/` |
| prompt | `/prompts/` |
| rule | `/rules/` |
| agent | `/agents/` |
| workflow | `/workflows/` |
| eval | `/evals/` |
| hook | `/hooks/` |
| policy | `/policies/` |
| profile | `/profiles/` |
| connection | `/connections/` |
| pack | `/packs/` |

Titles never participate in canonical identity. A generator must fail closed on an unknown family rather than inventing a route.

## Release invariants

Before an entry can be projected, all of these must be true:

1. the registry and committed index validate deterministically;
2. `releaseEligible` is explicitly `true`;
3. license status is `approved`;
4. verification status is `passing`;
5. the native artifact path passes family/path and orphan checks;
6. related internal artifact IDs resolve;
7. the projection itself validates against the catalog contract;
8. generation is byte-for-byte deterministic for the same repository state.
9. all reference-only Packs pass the shared Pack validator: exact native shape, member/order/registry relations, preserved authority/semantics/licenses, and an acyclic composition graph; every released Pack requires released, non-deprecated members with no exclusively unsupported compatibility declaration. Effectful member distribution is blocked until a distinct transitive review mechanism exists.

The generator must not silently repair or weaken release metadata to make an entry eligible.

`scripts/check_catalog_contract.py` validates the committed projection against
`registry/catalog-schema-v0.1.json`, including local schema references, then checks
artifact count, stable ID ordering, duplicate IDs, canonical UTF-8 JSON and exact
agreement with the current reviewed registry projection. The composed staging gate
in `scripts/check_release_candidate.py` runs this check, so malformed or stale
website-facing catalog data fails closed before deployment work begins.

## Website boundary

The website may filter, sort and localize presentation around the catalog, but it must not manufacture artifact semantics or add draft registry entries that are absent from the release projection.

The deployment should be bound to an immutable or auditable Feed revision. The catalog itself does not embed the current Git commit because a tracked generated file cannot safely use its own containing commit as a stable self-reference. Deployment provenance should bind catalog bytes to a revision outside this self-referential payload.

## Compatibility and missing evidence

Compatibility records are copied only from reviewed registry metadata. An empty compatibility array means no runtime compatibility evidence is being claimed; the website must not reinterpret it as universal support.

The same rule applies to verification evidence: the public projection reports the reviewed record, not a marketing rewrite.

## Non-goals

This contract does not create a package resolver, installer, search backend, database, analytics pipeline, mutable API, DNS change or deployment. It also does not authorize any currently staged artifact for release.

The first implementation should remain a deterministic standard-library generator and validation gate. More elaborate distribution machinery can be added only when a real requirement justifies it.
