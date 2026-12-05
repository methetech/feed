# Release-readiness reporting

Feed keeps **metadata readiness**, **release eligibility**, and **actual publication authority** separate.

`scripts/report_release_readiness.py` reads only the validated registry and reports the state that is already declared there. It does not approve a license, promote verification evidence, change `releaseEligible`, publish an artifact, alter repository visibility, or deploy the website.

## States

An artifact is **metadata-ready** for the purpose of this report when:

- its license status is `approved`; and
- its verification status is `passing`.

That is intentionally narrower than a complete release decision. Disclosure review, provenance, compatibility requirements, executable/security review, owner approval and other family-specific requirements still apply.

`releaseEligible` is an explicit registry decision. The report never infers it from metadata readiness.

Actual publication is a later effect with its own authority and evidence. A `releaseEligible: true` record is not proof that a repository, package, website or registry entry was published.

## Commands

Human-readable summary (use `--outstanding` to list the exact blocked artifact IDs):

```sh
python3 scripts/report_release_readiness.py
```

Deterministic machine-readable report:

```sh
python3 scripts/report_release_readiness.py --json
```

Future release automation may use:

```sh
python3 scripts/report_release_readiness.py --require-release-eligible
```

The last form exits non-zero when no artifact is explicitly release-eligible. It does not grant release authority when artifacts are eligible.

## Repository visibility vs catalog release

`python -B scripts/check_release_candidate.py --public-repo` checks the source repository candidate, including license consistency, native Skill reference validation and external secret scanning, without requiring a nonempty release catalog. `--release` adds explicit catalog eligibility. Neither substitutes for exact-revision human disclosure review. See [public repository readiness](public-repository-readiness.md).

## Why this exists

The repository can contain many disclosure-safe draft artifacts while none is ready to release. A deterministic report prevents "present in the registry" from being confused with "ready" or "published" and makes license/verification blockers visible without encoding commercial secrets into CI.

Compatibility is reported as evidence state rather than treated as a universal blocker because not every artifact family has the same runtime requirements. Family-specific release rules can become additional explicit gates when they are defined and reviewed.
