# Contributing

Contributions are welcome. Read [DISCLOSURE_POLICY.md](DISCLOSURE_POLICY.md) before proposing an artifact. Public visibility is not permission to publish protected implementation material.

Do not import, copy, summarize, mine or mechanically transform private implementation repositories, private prompts, internal runbooks, logs or operational transcripts into Feed. Re-author from intended public behavior, public interfaces and applicable open standards.

Each proposal needs:

- a clear artifact family and eligible publication class (`PUBLIC-PRACTICE`, `PUBLIC-INTERFACE` or `PUBLIC-CONFORMANCE`);
- author/maintainer and provenance;
- MIT license metadata for original work; upstream permission and attribution for adapted work;
- supported runtime/version evidence, with unknowns explicitly recorded;
- explicit security and executable traits;
- a reproducible validation plan and synthetic conformance cases where applicable;
- a native artifact usage guide with an example and artifact-specific FAQ, following the existing README naming convention;
- a disclosure-review outcome.

By submitting an original contribution for inclusion, you agree to license it under [MIT](LICENSE) and confirm you have the right to do so. Preserve third-party notices; public availability is not redistribution permission.

For a Skill, put its guide in the native directory as `README.md`; for other families, put `<artifact-id>.README.md` beside the native file. Keep the native format and registry identity unchanged. Family guides link the artifact guides; update those links when adding an artifact.

After editing registry metadata, run `python -B scripts/build_registry.py` and `python -B scripts/build_artifact_inventory.py` to refresh the generated authoring views. A released catalog change remains a separate reviewed decision. Run `python -B scripts/check_release_candidate.py` and follow the [publishing process](docs/publishing.md). A compatibility aspiration is not a passing test, and a secret scan is not disclosure approval.

Never submit credentials, customer material, unpublished vulnerabilities or confidential operational detail. Use [SECURITY.md](SECURITY.md), not a public issue, for sensitive reports. Follow the [Code of Conduct](CODE_OF_CONDUCT.md) in all project interactions.
