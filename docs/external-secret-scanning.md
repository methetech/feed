# External secret scanning

Feed uses an independent external secret scan as a public-release gate in addition to its standard-library publication and reachable-history checks.

The default local gate uses [Yelp detect-secrets](https://github.com/Yelp/detect-secrets), pinned in the validation requirements. The separate Gitleaks wrapper, `scripts/check_external_secrets.py`, remains available with a reviewed installed binary. These are distinct independent detectors, not identical rule sets. Neither is acquired by a scanner wrapper.

## Default local scanner

`scripts/check_detect_secrets.py` builds temporary, private mirrors of the exact visible worktree and all reachable UTF-8 blobs plus commit and tag objects. It rejects unscannable material or exceeded bounds rather than silently skipping it. The pinned scanner is invoked with network verification disabled, no baseline, and inline allowlisting disabled. The wrapper parses the documented JSON result and refuses invalid or nonempty unreviewed findings. Only bounded paths/object identities, line numbers, detector names and counts are printed; raw values, hashes and scanner stderr are never printed or persisted. No hosted CI is required.

Run `python -B scripts/check_release_candidate.py --public-repo --local-venv` after supplying the pinned requirements in that environment. Select `--scanner gitleaks` to run the existing Gitleaks alternative with its own rule set.

## Gitleaks scanner contract

The wrapper requires a Gitleaks build that exposes the modern `git` and `dir` commands. It probes both commands before scanning rather than assuming compatibility from a version string.

The reviewed upstream command model supports:

- `gitleaks git` for Git repository history;
- `--log-opts` for selecting Git history, including `--all`;
- `gitleaks dir` for directory/file scanning;
- `--redact` for suppressing secret values in scanner logging;
- a caller-selected `--exit-code` for distinguishing findings from a clean result.

Re-check the upstream CLI before changing this wrapper because scanner command surfaces can evolve independently of Feed.

## History scope

The default wrapper invocation scans reachable Git history with `--log-opts=--all`.

This complements `scripts/check_git_history_readiness.py`. Feed's own history audit checks publication-specific sensitive filenames, local-environment markers and credential-like assignments; Gitleaks contributes an independent secret-detection ruleset.

Neither scan proves that unreachable Git objects, external caches, forks, backups or previously published copies never contained sensitive material.

## Visible worktree scope

Gitleaks directory scanning is not treated as equivalent to `gitignore` semantics. The wrapper first asks Git for tracked and unignored visible files, copies only regular files from that inventory into a private temporary mirror, and scans the mirror.

This avoids making ignored local development state part of the Feed release decision while still covering untracked files that would be visible to publication staging.

Symlinks in that visible inventory fail closed. The normal publication-readiness gate also rejects publication-staging symlinks.

## Privacy behavior

Scanner stdout and stderr are captured and never echoed by the wrapper. Feed does not persist a Gitleaks finding report during this gate.

The scanner receives `--redact`, but redaction is defense in depth rather than permission to publish scanner output. A findings exit produces only a bounded message identifying the failed scope.

Investigate findings locally. Do not paste raw findings, matched strings or secret-bearing reports into public issues, CI output, Feed artifacts or documentation.

## Commands

Run both scopes:

```sh
python3 scripts/check_external_secrets.py
```

History only:

```sh
python3 scripts/check_external_secrets.py --history-only
```

Visible worktree only:

```sh
python3 scripts/check_external_secrets.py --worktree-only
```

A missing/incompatible Gitleaks binary or scanner execution error fails the explicit gate. It is not automatically installed because dependency acquisition is a separate supply-chain decision.

## Current pre-release state

A clean result from the chosen independent scanner is required before public launch. The standard-library audit and human disclosure review remain independent. Wrapper presence, dependency installation, or another scanner's pass is not proof that Gitleaks ran.
