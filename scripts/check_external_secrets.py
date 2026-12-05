#!/usr/bin/env python3
"""Run Gitleaks without emitting secret-bearing scanner output."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FINDINGS_EXIT = 23


class ExternalSecretScanError(RuntimeError):
    """Safe diagnostic that never embeds scanner findings."""


def _run(
    argv: list[str],
    *,
    cwd: Path = ROOT,
    timeout: int = 300,
) -> subprocess.CompletedProcess[bytes]:
    try:
        return subprocess.run(
            argv,
            cwd=cwd,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            timeout=timeout,
            env={**os.environ, "NO_COLOR": "1"},
        )
    except subprocess.TimeoutExpired as exc:
        raise ExternalSecretScanError(
            f"scanner timed out after {timeout} seconds"
        ) from exc
    except OSError as exc:
        raise ExternalSecretScanError("scanner process could not start") from exc


def _gitleaks_binary() -> str:
    binary = shutil.which("gitleaks")
    if not binary:
        raise ExternalSecretScanError(
            "gitleaks is required for the external release scan but is not installed"
        )
    return binary


def _probe(binary: str, command: str) -> None:
    result = _run([binary, command, "--help"], timeout=20)
    if result.returncode != 0:
        raise ExternalSecretScanError(
            f"installed gitleaks does not support the required '{command}' command"
        )


def _scan(binary: str, command: list[str], *, label: str, cwd: Path = ROOT) -> None:
    result = _run(
        [
            binary,
            *command,
            "--redact",
            "--no-banner",
            "--no-color",
            "--log-level",
            "error",
            "--exit-code",
            str(FINDINGS_EXIT),
        ],
        cwd=cwd,
    )
    if result.returncode == 0:
        return
    if result.returncode == FINDINGS_EXIT:
        raise ExternalSecretScanError(
            f"{label} scan detected potential secrets; inspect locally with redaction enabled"
        )
    raise ExternalSecretScanError(
        f"{label} scan failed with gitleaks exit code {result.returncode}; "
        "scanner stdout/stderr were intentionally suppressed"
    )


def _visible_worktree_paths() -> list[Path]:
    result = _run(
        ["git", "ls-files", "-co", "--exclude-standard", "-z"],
        timeout=30,
    )
    if result.returncode != 0:
        raise ExternalSecretScanError(
            f"could not enumerate the visible worktree (git exit {result.returncode})"
        )

    paths: list[Path] = []
    for raw in result.stdout.split(b"\0"):
        if not raw:
            continue
        try:
            relative = Path(raw.decode("utf-8"))
        except UnicodeDecodeError as exc:
            raise ExternalSecretScanError(
                "visible worktree contains a non-UTF-8 path"
            ) from exc
        if relative.is_absolute() or ".." in relative.parts:
            raise ExternalSecretScanError("git returned an unsafe worktree path")
        source = ROOT / relative
        if source.is_symlink():
            raise ExternalSecretScanError(
                f"visible worktree contains a symlink: {relative.as_posix()}"
            )
        if source.is_file():
            paths.append(relative)
    return sorted(set(paths), key=lambda path: path.as_posix())


def _copy_visible_worktree(destination: Path) -> int:
    paths = _visible_worktree_paths()
    for relative in paths:
        source = ROOT / relative
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        target.chmod(0o600)
    return len(paths)


def run_scans(*, history: bool, worktree: bool) -> tuple[bool, bool, int]:
    binary = _gitleaks_binary()
    _probe(binary, "git")
    _probe(binary, "dir")

    if history:
        _scan(
            binary,
            ["git", "--log-opts=--all", str(ROOT)],
            label="reachable Git history",
        )

    visible_count = 0
    if worktree:
        old_umask = os.umask(0o077)
        try:
            with tempfile.TemporaryDirectory(prefix="feed-gitleaks-") as temp_name:
                temp_root = Path(temp_name)
                visible_count = _copy_visible_worktree(temp_root)
                _scan(binary, ["dir", str(temp_root)], label="visible worktree")
        finally:
            os.umask(old_umask)

    return history, worktree, visible_count


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--history-only",
        action="store_true",
        help="scan reachable Git history but skip the visible worktree mirror",
    )
    parser.add_argument(
        "--worktree-only",
        action="store_true",
        help="scan the visible worktree mirror but skip Git history",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    if args.history_only and args.worktree_only:
        print(
            "external secret scan error: choose at most one of --history-only and --worktree-only",
            file=sys.stderr,
        )
        return 2

    history = not args.worktree_only
    worktree = not args.history_only
    try:
        history_done, worktree_done, visible_count = run_scans(
            history=history,
            worktree=worktree,
        )
    except ExternalSecretScanError as exc:
        print(f"external secret scan error: {exc}", file=sys.stderr)
        return 1

    scopes = []
    if history_done:
        scopes.append("reachable history")
    if worktree_done:
        scopes.append(f"visible worktree ({visible_count} files)")
    print("external secret scan valid: " + " + ".join(scopes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
