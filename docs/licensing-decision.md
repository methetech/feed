# Licensing decision — MIT

**Decision date:** 2026-11-27. **Status:** accepted by the owner. **SPDX identifier:** MIT.

The canonical grant is [LICENSE](../LICENSE), using the [OSI-approved MIT License](https://opensource.org/license/mit).

| Layer | Decision |
|---|---|
| Tooling | MIT |
| Original native artifacts and instructions | MIT |
| Documentation, schemas and registry contracts | MIT |
| Original synthetic Eval fixtures and examples | MIT |
| Third-party or adapted material | Review upstream permissions and preserve required notices; no automatic relicensing |
| Contributions | Original contributions under MIT; compatible upstream terms only after review |

The goal is broad reuse by people, agents and commercial software, including modified and closed-source versions, with the copyright and permission notices retained. The license is not a grant of trademark rights or access to separate products and services.

## Migration

The reviewed registry inventory contains 58 entries declaring original provenance, all formerly license-pending. Set each original entry to `{"status": "approved", "identifier": "MIT"}`; preserve authorship, provenance, verification, compatibility and release eligibility. The root notice covers original supporting files. All Skill bundles carry a native MIT identifier and a standalone notice.

The decision does not certify upstream ownership or grant publication authority. If adapted or vendored material is identified, verify the upstream license, immutable revision, redistribution permissions and required notices before including it. The current public-repository license gate rejects non-original entries until a reviewed upstream-notice process is implemented.

## Contributions

Contributors retain their copyright and license their original contributions under MIT when submitting them for inclusion. They must have the right to submit the material. Adapted work requires upstream provenance, permission and notices.

## Independent gates

Licensing is not verification, disclosure approval, catalog eligibility or actual publication. Preserve the five mandatory disclosure tests and human owner approval for commercially or security-sensitive material. See [public repository readiness](public-repository-readiness.md) and [publishing](publishing.md).
