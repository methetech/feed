#!/usr/bin/env python3
"""Offline, privacy-bounded independent secret scan with Yelp detect-secrets."""

from __future__ import annotations

import importlib.metadata
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import check_git_history_readiness as history
import check_publication_readiness as publication

EXPECTED_VERSION = "1.5.0"
MAX_SCAN_BYTES = 32_000_000
MAX_OBJECTS = 5000


class ScanError(ValueError):
    pass


def scanner_path() -> str:
    try:
        actual = importlib.metadata.version("detect-secrets")
    except importlib.metadata.PackageNotFoundError as exc:
        raise ScanError("install the pinned validation requirements in the local environment") from exc
    cli = shutil.which("detect-secrets")
    if actual != EXPECTED_VERSION or not cli:
        raise ScanError("pinned detect-secrets CLI unavailable")
    return cli


def validated_text(data: bytes) -> bytes:
    if len(data) > publication.MAX_TEXT_FILE_BYTES:
        raise ScanError("one source exceeds the publication text scan bound")
    if b"\0" in data:
        raise ScanError("binary source requires separate independent scanning")
    try:
        data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ScanError("non-UTF-8 source requires separate independent scanning") from exc
    return data


def mirror_current(root: Path) -> tuple[int, set[str]]:
    paths = publication._visible_paths()
    names = set()
    total = 0
    for relative in paths:
        source = publication._resolve_visible(relative)
        data = validated_text(source.read_bytes())
        total += len(data)
        if total > MAX_SCAN_BYTES or len(paths) > MAX_OBJECTS:
            raise ScanError("visible inventory exceeds scanner resource bounds")
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        names.add(target.relative_to(root).as_posix())
    return len(paths), names


def mirror_history(root: Path) -> tuple[int, int, set[str]]:
    paths = history._reachable_object_paths()
    metadata = history._object_metadata(sorted(paths))
    relevant = [(oid, kind, size) for oid, (kind, size) in metadata.items()
                if kind in {"blob", "commit", "tag"}]
    if not relevant or len(relevant) > MAX_OBJECTS:
        raise ScanError("reachable Git inventory is empty or exceeds scanner bounds")
    if sum(size for _, _, size in relevant) > MAX_SCAN_BYTES:
        raise ScanError("reachable Git inventory exceeds scanner byte bound")
    blobs = 0
    metadata_count = 0
    names = set()
    for oid, kind, size in sorted(relevant):
        if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", oid):
            raise ScanError("invalid reachable object identity")
        if size > publication.MAX_TEXT_FILE_BYTES:
            raise ScanError("reachable Git object exceeds text scan bound")
        data = history._run_git_bytes("cat-file", kind, oid)
        if len(data) != size:
            raise ScanError("reachable Git object length mismatch")
        validated_text(data)
        name = f"{oid}.{kind}.txt"
        (root / name).write_bytes(data)
        names.add(name)
        if kind == "blob":
            blobs += 1
        else:
            metadata_count += 1
    return blobs, metadata_count, names


def unique_json_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ScanError("scanner JSON contains duplicate keys")
        value[key] = item
    return value


def parse_findings(raw: bytes, names: set[str]) -> list[tuple[str, int, str]]:
    try:
        result = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_json_object)
    except (UnicodeError, ValueError) as exc:
        raise ScanError("scanner did not return valid JSON evidence") from exc
    if (not isinstance(result, dict) or result.get("version") != EXPECTED_VERSION
            or not isinstance(result.get("plugins_used"), list) or not result["plugins_used"]
            or not all(isinstance(plugin, dict) and isinstance(plugin.get("name"), str)
                       for plugin in result["plugins_used"])
            or not isinstance(result.get("results"), dict)):
        raise ScanError("scanner evidence lacks the pinned version, plugins or findings map")
    findings = []
    seen = set()
    for path, rows in sorted(result["results"].items()):
        normalized = path.replace("\\", "/").removeprefix("./")
        if normalized in seen or normalized not in names or not isinstance(rows, list):
            raise ScanError("scanner result does not bind to the exact mirror inventory")
        seen.add(normalized)
        for row in rows:
            if not isinstance(row, dict):
                raise ScanError("scanner finding must be an object")
            kind = row.get("type")
            line = row.get("line_number")
            if not isinstance(kind, str) or not re.fullmatch(r"[A-Za-z0-9 _-]{1,80}", kind):
                raise ScanError("invalid detector type in scanner evidence")
            if type(line) is not int or line < 1:
                raise ScanError("invalid line identity in scanner evidence")
            findings.append((normalized, line, kind))
    return findings


def scan(cli: str, root: Path, names: set[str]) -> list[tuple[str, int, str]]:
    completed = subprocess.run(
        [cli, "scan", "--all-files", "--no-verify", "--disable-filter",
         "detect_secrets.filters.allowlist.is_line_allowlisted", "."],
        cwd=root, stdin=subprocess.DEVNULL, capture_output=True,
        check=False, timeout=180,
    )
    if completed.returncode:
        raise ScanError(f"scanner exited with code {completed.returncode}; output suppressed")
    return parse_findings(completed.stdout, names)


def report(scope: str, findings: list[tuple[str, int, str]]) -> None:
    if not findings:
        print(f"{scope}: no potential secrets")
        return
    print(f"{scope}: {len(findings)} potential findings; values and hashes suppressed")
    for path, line, kind in findings[:20]:
        # History names are object IDs, not old private paths.
        print(f"  {path}:{line} [{kind}]")
    if len(findings) > 20:
        print(f"  {len(findings) - 20} additional findings not printed")


def main() -> int:
    try:
        cli = scanner_path()
        old_umask = os.umask(0o077)
        try:
            with tempfile.TemporaryDirectory(prefix="feed-independent-scan-") as temp:
                base = Path(temp)
                current = base / "current"
                historical = base / "historical"
                current.mkdir()
                historical.mkdir()
                file_count, current_names = mirror_current(current)
                blobs, metadata_count, historical_names = mirror_history(historical)
                current_findings = scan(cli, current, current_names)
                historical_findings = scan(cli, historical, historical_names)
                print(f"detect-secrets {EXPECTED_VERSION}: {file_count} visible files; "
                      f"{blobs} reachable blobs; {metadata_count} commit/tag objects")
                report("visible worktree", current_findings)
                report("reachable Git history and metadata", historical_findings)
                if current_findings or historical_findings:
                    raise ScanError("potential findings need exact local review")
        finally:
            os.umask(old_umask)
    except (OSError, ValueError, history.HistoryReadinessError,
            publication.PublicationReadinessError, subprocess.TimeoutExpired) as exc:
        # Scanner stderr and raw JSON are deliberately never echoed.
        print(f"independent secret scan failed: {exc}" if isinstance(exc, ScanError)
              else "independent secret scan failed: bounded scan could not complete", file=sys.stderr)
        return 1
    print("independent secret scan valid; no network verification or baseline exclusions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
