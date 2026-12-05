#!/usr/bin/env python3
"""Prepare a review-only, content-addressed source snapshot with no Git history."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import stat
import sys
import tempfile
from pathlib import Path, PurePosixPath

import check_license_readiness as licensing
import check_publication_readiness as publication

OUTPUT = ".gdp-public-candidates"
MAX_FILES = 5000
MAX_BYTES = 32_000_000


def safe_relative(name: str) -> PurePosixPath:
    path = PurePosixPath(name)
    if (path.is_absolute() or path.as_posix() != name or not path.parts
            or any(part in {".", ".."} or part.lower() in {".git", ".venv"}
                   or part.lower().startswith(".gdp") or ":" in part
                   or "\\" in part for part in path.parts)):
        raise ValueError("candidate contains an unsafe or private path")
    return path


def checked_path(root: Path, name: str) -> Path:
    candidate = root
    for part in safe_relative(name).parts:
        candidate /= part
        metadata = candidate.lstat()
        if (stat.S_ISLNK(metadata.st_mode) or
                getattr(metadata, "st_file_attributes", 0) &
                getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)):
            raise ValueError("candidate contains a link or reparse point")
    return candidate


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def capture() -> dict[str, tuple[bytes, str]]:
    paths = publication._visible_paths()
    modes = publication._tracked_modes()
    executable = set(publication._check_modes(paths, modes))
    if len(paths) > MAX_FILES or len({p.casefold() for p in paths}) != len(paths):
        raise ValueError("candidate inventory is too large or has case collisions")
    entries = {}
    total = 0
    for name in paths:
        source = checked_path(publication.ROOT, name)
        if not stat.S_ISREG(source.lstat().st_mode):
            raise ValueError("candidate contains a non-regular file")
        if modes.get(name, "100644") not in {"100644", "100755"}:
            raise ValueError("candidate contains an unsupported tracked mode")
        size = source.stat().st_size
        total += size
        if total > MAX_BYTES:
            raise ValueError("candidate exceeds the byte bound")
        data = source.read_bytes()
        if len(data) != size:
            raise ValueError("source changed during capture")
        entries[name] = (data, "100755" if name in executable else "100644")
    return entries


def manifest(entries: dict[str, tuple[bytes, str]]) -> dict:
    records = [{"path": name, "sha256": sha(data), "bytes": len(data), "mode": mode}
               for name, (data, mode) in sorted(entries.items())]
    identity = sha(json.dumps(records, ensure_ascii=False, sort_keys=True,
                              separators=(",", ":")).encode("utf-8"))
    return {"format": 1, "sourceSha256": identity, "fileCount": len(records),
            "totalBytes": sum(row["bytes"] for row in records), "files": records}


def verify(candidate: Path, entries: dict[str, tuple[bytes, str]]) -> dict:
    expected = manifest(entries)
    metadata = candidate.lstat()
    if (not stat.S_ISDIR(metadata.st_mode) or stat.S_ISLNK(metadata.st_mode)
            or getattr(metadata, "st_file_attributes", 0) &
            getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)):
        raise ValueError("candidate directory is not a regular directory")
    root = candidate / "source"
    if set(p.name for p in candidate.iterdir()) != {"source", "manifest.json"}:
        raise ValueError("candidate envelope contains unexpected files")
    for path in (root, candidate / "manifest.json"):
        metadata = path.lstat()
        if stat.S_ISLNK(metadata.st_mode) or (
                getattr(metadata, "st_file_attributes", 0) &
                getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)):
            raise ValueError("candidate envelope contains a link")
    if not root.is_dir() or not (candidate / "manifest.json").is_file():
        raise ValueError("candidate envelope types are invalid")
    if json.loads((candidate / "manifest.json").read_text(encoding="utf-8")) != expected:
        raise ValueError("candidate manifest differs from current exact source")
    found = set()
    expected_dirs = {parent.as_posix()
                     for name in entries for parent in PurePosixPath(name).parents
                     if parent.as_posix() != "."}
    found_dirs = set()
    for path in root.rglob("*"):
        name = path.relative_to(root).as_posix()
        checked_path(root, name)
        if path.is_dir():
            if name not in expected_dirs:
                raise ValueError("candidate has unexpected source directory")
            found_dirs.add(name)
            continue
        if not path.is_file() or name not in entries:
            raise ValueError("candidate has unexpected source content")
        data, mode = entries[name]
        if path.read_bytes() != data:
            raise ValueError("candidate source content changed")
        if os.name != "nt" and bool(path.stat().st_mode & 0o111) != (mode == "100755"):
            raise ValueError("candidate executable mode changed")
        found.add(name)
    if found != set(entries) or found_dirs != expected_dirs:
        raise ValueError("candidate source inventory is incomplete")
    return expected


def write_candidate(candidate: Path, entries: dict[str, tuple[bytes, str]]) -> None:
    root = candidate / "source"
    root.mkdir()
    for name, (data, mode) in sorted(entries.items()):
        target = root / safe_relative(name)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        if os.name != "nt":
            target.chmod(0o755 if mode == "100755" else 0o644)
    (candidate / "manifest.json").write_text(
        json.dumps(manifest(entries), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify only; never write files")
    args = parser.parse_args()
    try:
        if publication.main() or licensing.main():
            raise ValueError("source readiness or licensing failed")
        ignored = publication._run_git("check-ignore", OUTPUT).strip()
        if ignored != OUTPUT:
            raise ValueError("candidate directory is not Git-ignored")
        entries = capture()
        identity = manifest(entries)["sourceSha256"]
        output = publication.ROOT / OUTPUT
        if not args.check:
            output.mkdir(exist_ok=True)
        if (not output.is_dir() or output.is_symlink() or
                getattr(output.lstat(), "st_file_attributes", 0) &
                getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)):
            raise ValueError("candidate output is not a regular directory")
        destination = output / identity
        if not destination.exists() and not args.check:
            with tempfile.TemporaryDirectory(prefix="candidate-", dir=output) as temp:
                staging = Path(temp) / "snapshot"
                staging.mkdir()
                write_candidate(staging, entries)
                verify(staging, entries)
                if capture() != entries:
                    raise ValueError("source changed during candidate creation")
                # Only create a new content-addressed directory; never replace one.
                if destination.exists() or destination.is_symlink():
                    raise ValueError("candidate destination appeared concurrently")
                staging.rename(destination)
        result = verify(destination, entries)
        if capture() != entries:
            raise ValueError("source changed during candidate verification")
    except (OSError, ValueError) as exc:
        print(f"public source candidate failed: {type(exc).__name__}; review local source and candidate",
              file=sys.stderr)
        return 1
    print(f"source candidate verified: {result['fileCount']} files; {result['totalBytes']} bytes")
    print(f"source digest: {identity}")
    print(f"local review directory: {OUTPUT}/{identity}/source")
    print("No Git history copied; no commit, remote mutation, or publication performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
