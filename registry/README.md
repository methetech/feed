# Static registry design

The [index](index.json) inventories the authoring artifact set and points at per-artifact sidecars. Its envelope and [draft entry schema](schema-v0.1.json) are not stable public APIs.

The human-readable [source inventory](../docs/artifact-inventory.md) is generated from the same registry using `python -B scripts/build_artifact_inventory.py`. It lists draft sources and metadata for browsing; it never substitutes for the release-only catalog. Run the same script with `--check` to detect stale output.

[`scripts/build_registry.py`](../scripts/build_registry.py) is the deterministic staging gate. It validates each sidecar against the JSON-Schema subset used by the draft schema, rejects duplicate IDs and unresolved internal references, verifies native paths remain inside the repository and exist, and regenerates the sorted index using only the Python standard library. Run `python3 scripts/build_registry.py --check` for a non-mutating validation gate or `python3 scripts/build_registry.py` to rebuild the index.

Source metadata uses one JSON sidecar per artifact under `registry/entries`, independent of the native directory. JSON avoids an additional YAML parser for Feed metadata; native YAML frontmatter remains native. The current `0.1-draft` schema exists to validate staging entries before any external consumer is supported.

Draft entries require: schema version; stable ID; semantic type; title; summary; artifact version; repository-relative native path; disclosure class; maturity; authors; explicit license state and SPDX identifier (MIT for original Feed material); provenance; compatibility records; security effects; verification evidence; and release eligibility. Related IDs remain optional until composition needs them.

The disclosure class must be one of the classes allowed by [the disclosure policy](../DISCLOSURE_POLICY.md): `PUBLIC-PRACTICE`, `PUBLIC-INTERFACE` or `PUBLIC-CONFORMANCE`. `HOLD_INTERNAL` and `REAUTHOR_OR_REDACT` are review outcomes, not registry values; material with either outcome is not registrable.

Compatibility records include runtime/version, status and limitations. Security records include executable content, filesystem writes, network access and required permissions. Verification records distinguish untested from passing, with evidence references; do not equate a declaration with verification. Related artifacts must resolve or be explicitly external.

Provenance must survive adapters and generated forms. Store enough public metadata to attribute authorship and an adapted artifact's upstream source without embedding private repository identities or internal source references.

Reject absolute paths, traversal and symlink escapes. Generate sorted UTF-8 JSON with no environment-dependent data. Preserve native sources, reproducibly generate the index, validate every entry and prevent duplicate IDs. Generated files must never contain secrets, runtime memory, private source paths or non-public implementation metadata.
