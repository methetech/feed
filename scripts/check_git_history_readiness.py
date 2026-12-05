#!/usr/bin/env python3
"""Audit reachable Git history for publication-sensitive text and filenames."""

from __future__ import annotations

import subprocess
import sys
from collections import defaultdict
from pathlib import Path

from check_publication_readiness import (
    BINARY_SUFFIXES,
    CREDENTIAL_ASSIGNMENT,
    MAX_TEXT_FILE_BYTES,
    PRIVATE_LOCATION_MARKERS,
    SENSITIVE_FILENAMES,
)

ROOT = Path(__file__).resolve().parents[1]


class HistoryReadinessError(ValueError):
    """Failure whose message omits matched secret values and blob contents."""


def _run_git_text(*args: str, input_text: str | None = None) -> str:
    try:
        completed = subprocess.run(
            ["git", *args],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            input=input_text,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise HistoryReadinessError(
            f"git {' '.join(args)} failed during history audit"
        ) from exc
    return completed.stdout


def _run_git_bytes(*args: str) -> bytes:
    try:
        completed = subprocess.run(
            ["git", *args],
            cwd=ROOT,
            check=True,
            capture_output=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise HistoryReadinessError(
            f"git {' '.join(args)} failed during history audit"
        ) from exc
    return completed.stdout


def _reachable_object_paths() -> dict[str, set[str]]:
    raw = _run_git_text("rev-list", "--objects", "--all")
    paths_by_oid: dict[str, set[str]] = defaultdict(set)

    for line in raw.splitlines():
        if not line:
            continue
        oid, separator, path_text = line.partition(" ")
        if not oid:
            raise HistoryReadinessError(
                "git history returned an object record without an object id"
            )
        if separator and path_text:
            paths_by_oid[oid].add(path_text)
        else:
            paths_by_oid.setdefault(oid, set())

    if not paths_by_oid:
        raise HistoryReadinessError("git history contains no reachable objects")
    return dict(paths_by_oid)


def _object_metadata(oids: list[str]) -> dict[str, tuple[str, int]]:
    request = "\n".join(oids) + "\n"
    raw = _run_git_text(
        "cat-file",
        "--batch-check=%(objectname) %(objecttype) %(objectsize)",
        input_text=request,
    )
    metadata: dict[str, tuple[str, int]] = {}

    for line in raw.splitlines():
        parts = line.split(" ")
        if len(parts) != 3:
            raise HistoryReadinessError(
                "git object metadata returned an unparseable record"
            )
        oid, object_type, size_text = parts
        try:
            size = int(size_text)
        except ValueError as exc:
            raise HistoryReadinessError(
                "git object metadata returned a non-numeric size"
            ) from exc
        metadata[oid] = (object_type, size)

    missing = set(oids) - set(metadata)
    if missing:
        raise HistoryReadinessError(
            "git object metadata was incomplete for reachable history"
        )
    return metadata


def _check_historical_filenames(paths_by_oid: dict[str, set[str]]) -> None:
    for paths in paths_by_oid.values():
        for path_text in paths:
            name = Path(path_text).name
            if name in SENSITIVE_FILENAMES or name.startswith(".env."):
                raise HistoryReadinessError(
                    f"sensitive filename exists in reachable Git history: {path_text}"
                )


def _all_paths_binary(paths: set[str]) -> bool:
    return bool(paths) and all(
        Path(path_text).suffix.lower() in BINARY_SUFFIXES for path_text in paths
    )


def _display_path(paths: set[str], oid: str) -> str:
    if paths:
        return sorted(paths)[0]
    return f"blob:{oid[:12]}"


def _scan_blob(oid: str, paths: set[str], size: int) -> bool:
    if _all_paths_binary(paths):
        return False

    label = _display_path(paths, oid)
    if size > MAX_TEXT_FILE_BYTES:
        raise HistoryReadinessError(
            f"historical non-binary blob exceeds publication scan bound: {label}"
        )

    data = _run_git_bytes("cat-file", "blob", oid)
    if len(data) != size:
        raise HistoryReadinessError(
            f"historical blob size changed during audit: {label}"
        )

    if b"\0" in data[:8192]:
        return False

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise HistoryReadinessError(
            f"historical non-binary blob is not UTF-8 text: {label}"
        ) from exc

    if CREDENTIAL_ASSIGNMENT.search(text):
        raise HistoryReadinessError(
            f"credential-like assignment detected in reachable Git history: {label}"
        )

    for marker in PRIVATE_LOCATION_MARKERS:
        if marker in text:
            raise HistoryReadinessError(
                f"private/local environment marker detected in reachable Git history: {label}"
            )

    return True


def _audit_history() -> tuple[int, int, int]:
    paths_by_oid = _reachable_object_paths()
    _check_historical_filenames(paths_by_oid)

    oids = sorted(paths_by_oid)
    metadata = _object_metadata(oids)
    blob_count = 0
    text_blob_count = 0

    for oid in oids:
        object_type, size = metadata[oid]
        if object_type != "blob":
            continue
        blob_count += 1
        if _scan_blob(oid, paths_by_oid[oid], size):
            text_blob_count += 1

    commit_count_text = _run_git_text("rev-list", "--all", "--count").strip()
    try:
        commit_count = int(commit_count_text)
    except ValueError as exc:
        raise HistoryReadinessError(
            "git history returned a non-numeric commit count"
        ) from exc

    return commit_count, blob_count, text_blob_count


def main() -> int:
    try:
        commit_count, blob_count, text_blob_count = _audit_history()
    except (OSError, UnicodeError, HistoryReadinessError) as exc:
        print(f"history readiness error: {exc}", file=sys.stderr)
        return 1

    print(
        "history readiness valid: "
        f"{commit_count} commits; "
        f"{blob_count} reachable blobs; "
        f"{text_blob_count} UTF-8 text blobs scanned"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
