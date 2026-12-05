# Public repository readiness

Feed is MIT-licensed. Opening the source repository and publishing a release catalog are separate decisions. A public Git repository exposes draft files and reachable history regardless of the catalog filter. Do not rely on release eligibility to protect content from exposure.

1. Freeze the candidate revision. Inventory all branches, tags and other refs that would become public. Review the current tree, historical contents and commit metadata, not merely the latest diff.
2. Confirm original license metadata and standalone notices, upstream permissions, the five mandatory disclosure tests, and **catalog-level cumulative (mosaic) disclosure risk** across combined artifacts. Keep protected implementation, internal architecture, raw private evidence, personal setup details, and private source paths out of Feed. Historical content requires review even when removed from the current tree.
3. Verify the root guide, all 11 family guides, and each native artifact's linked usage guide, FAQ, and MIT notice with `python -B scripts/check_readme_integrity.py`. The full gate also requires this check. For the website, synchronize the MTT source snapshot with the exact reviewed Feed checkout and verify its build; do not promote drafts simply to populate the catalog.
4. In an isolated environment, install the pinned validation requirements (`requirements-validation.txt`), including the independent local `detect-secrets` scanner (`1.5.0`) and `skills-ref` (`0.1.1`). A reviewed Gitleaks binary is an optional alternate scanner via `--scanner gitleaks`. Follow [external scanning](external-secret-scanning.md); never expose raw findings.
5. Run `python -B scripts/check_release_candidate.py --public-repo` on the target revision (or with `--local-venv` for an ignored project-local `.venv`). Retain the summary, exact revision, and validator versions. GitHub Actions and hosted CI are not required. Do not substitute staging checks for this gate.
6. Resolve all rights, confidentiality, cumulative-disclosure, and history findings. If remediation requires rewriting or removing shared history, preserve and verify a safe private backup separately and obtain explicit owner approval. Never reuse an outdated clean-root candidate after source content changes — regenerate a fresh candidate digest and root commit. Confirm a usable private vulnerability-reporting channel.
7. Only after explicit owner authorization, change visibility. Verify the remote revision and actual visibility; passing local checks do not change GitHub settings.

An empty catalog is valid for an open-source pre-release, while an initial public launch benefits from promoting a deliberately reviewed, verified core set into `registry/catalog.json` via explicit owner sign-off (`--release`). Drafts may be browsed and reused under MIT when public but are not supported releases. DNS, deployment, and service access remain separate.

## If history needs remediation

A current-tree correction cannot remove an old committed disclosure. Resolve the finding on all affected reachable refs, or prepare an independently reviewed clean-history source candidate while preserving the old history privately. This requires explicit owner authorization, a protected backup, and an exact remote-ref inventory. Never force-push, delete history, discard unrelated working changes, or switch repository visibility simply because a scanner passes.

Before visibility change, also enable or confirm GitHub private vulnerability reporting where available. The documented fallback is a published technical support address, not a promised security response SLA.

## Prepare a source-only review candidate

Run `python -B scripts/prepare_public_candidate.py` to make a separate, local source-only snapshot in the ignored `.gdp-public-candidates/` directory. Run the same command with `--check` to verify its byte-for-byte source manifest without writing. The manifest is outside `source/` and records exact paths, bytes, hashes, and executable modes. The candidate has no Git metadata, ignored files, or private history; it makes no commits, pushes, or remote changes. The local byte digest is not a Git commit identifier; later Git line-ending normalization can change the committed representation.

Review the source candidate and the independent scan results together. A candidate is not a backup of existing history and does not authorize changing the existing repository or publishing the candidate. Preserve and verify private history separately before any history changes. Use a reviewed clean Git root only after owner approval; re-run the public-repo gate against that exact proposed revision before visibility changes.

## Pre-publication acceptance checklist

- [ ] All native artifact formats validate cleanly (including `skills-ref 0.1.1` for every Skill).
- [ ] Unnecessary overlap and generic-artifact product branding bleed are resolved.
- [ ] Root, all 11 family, and all per-artifact README/FAQ guides are complete and non-placeholder.
- [ ] MIT license scope, provenance, registry records, and Skill bundle notices are consistent.
- [ ] Single-file public/private disclosure review (five tests) is complete for every candidate.
- [ ] Catalog-level cumulative (mosaic) disclosure review is complete across combined families.
- [ ] All local conformance and contract unit tests pass.
- [ ] Independent external secret scan (`detect-secrets` and/or Gitleaks) is clean on worktree and reachable history.
- [ ] Runtime verification levels (L1–L5) and compatibility claims are strictly bounded to actual recorded evidence.
- [ ] Owner-approved initial release catalog (`registry/catalog.json`) is reviewed and matches its contract (or explicitly approved as empty pre-release).
- [ ] GitHub repository source and website snapshot match by exact SHA-256 digest.
- [ ] Website routes, raw source viewer, and download links are verified on the isolated static build.
- [ ] Fresh public candidate digest (`prepare_public_candidate.py`) is generated and verified for the exact final tree.
- [ ] Private vulnerability-reporting channel is confirmed and owner explicitly approves visibility / history changes.

This checklist is not proof of review completion. A clean scan does not prove that no protected know-how exists.
