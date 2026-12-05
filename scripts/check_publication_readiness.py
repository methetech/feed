#!/usr/bin/env python3
"""Run deterministic safe-to-open readiness checks for Feed staging."""

from __future__ import annotations

import re
import stat
import subprocess
import sys
from pathlib import Path, PurePosixPath

import build_registry
import check_eval_integrity
import check_pack_integrity
import check_registry_native_paths
import check_skill_integrity

ROOT = Path(__file__).resolve().parents[1]
MAX_TEXT_FILE_BYTES = 1_000_000

BINARY_SUFFIXES = {
    ".avif",
    ".gif",
    ".ico",
    ".jpeg",
    ".jpg",
    ".pdf",
    ".png",
    ".webp",
    ".zip",
}
ALLOWED_EXECUTABLE_SUFFIXES = {".py", ".sh"}
SENSITIVE_FILENAMES = {
    ".env",
    ".env.local",
    ".env.production",
    ".npmrc",
    ".pypirc",
    "id_ed25519",
    "id_rsa",
}

CREDENTIAL_ASSIGNMENT = re.compile(
    r"""(?im)\b(?:password|passwd|secret|token|api[_-]?key|private[_-]?key)\b"""
    r"""\s*[:=]\s*["']?([A-Za-z0-9+/=_-]{16,})"""
)

PRIVATE_LOCATION_MARKERS = (
    "/" + "home/",
    "/" + "Users/",
    "\\" + "Users" + "\\",
    "local" + "host",
    ".".join(("127", "0", "0", "1")),
)


class PublicationReadinessError(ValueError):
    """Failure whose message is safe to display without secret values."""


def _run_git(*args: str) -> str:
    try:
        completed = subprocess.run(
            ["git", *args],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise PublicationReadinessError(
            f"git {' '.join(args)} failed without publication-safe evidence"
        ) from exc
    return completed.stdout


def _visible_paths() -> list[str]:
    raw = _run_git("ls-files", "--cached", "--others", "--exclude-standard", "-z")
    paths = sorted(path for path in raw.split("\0") if path)
    if not paths:
        raise PublicationReadinessError("repository contains no visible files")
    if len(paths) != len(set(paths)):
        raise PublicationReadinessError("repository file inventory contains duplicates")
    return paths


def _tracked_modes() -> dict[str, str]:
    raw = _run_git("ls-files", "--stage", "-z")
    modes: dict[str, str] = {}
    for record in raw.split("\0"):
        if not record:
            continue
        try:
            metadata, path = record.split("\t", 1)
            mode = metadata.split(" ", 1)[0]
        except ValueError as exc:
            raise PublicationReadinessError(
                "git index returned an unparseable tracked-file record"
            ) from exc
        if path in modes:
            raise PublicationReadinessError(
                f"git index contains duplicate staged path: {path}"
            )
        modes[path] = mode
    return modes


def _resolve_visible(path_text: str) -> Path:
    relative = PurePosixPath(path_text)
    if (relative.is_absolute() or not relative.parts or relative.as_posix() != path_text
            or any(part in {".", ".."} or part.lower() in {".git", ".venv"}
                   or part.lower().startswith(".gdp") or ":" in part or "\\" in part
                   for part in relative.parts)):
        raise PublicationReadinessError("visible path is not a portable public repository path")

    candidate = ROOT
    try:
        for part in relative.parts:
            candidate /= part
            metadata = candidate.lstat()
            if (stat.S_ISLNK(metadata.st_mode) or
                    getattr(metadata, "st_file_attributes", 0) &
                    getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)):
                raise PublicationReadinessError(
                    f"symlink or reparse point in publication staging: {path_text}"
                )
        if not stat.S_ISREG(metadata.st_mode):
            raise PublicationReadinessError(f"visible path is not a regular file: {path_text}")
        resolved = candidate.resolve()
        resolved.relative_to(ROOT.resolve())
    except OSError as exc:
        raise PublicationReadinessError(
            f"visible path cannot be inspected: {path_text}"
        ) from exc
    except ValueError as exc:
        if isinstance(exc, PublicationReadinessError):
            raise
        raise PublicationReadinessError(
            f"visible path escapes repository root: {path_text}"
        ) from exc
    return resolved


def _check_modes(paths: list[str], tracked_modes: dict[str, str]) -> list[str]:
    executables: list[str] = []
    for path_text in paths:
        tracked_mode = tracked_modes.get(path_text)
        if tracked_mode not in {None, "100644", "100755"}:
            raise PublicationReadinessError(
                f"unsupported tracked mode in publication staging: {path_text}"
            )

        path = _resolve_visible(path_text)
        executable = bool(path.stat().st_mode & 0o111) or tracked_mode == "100755"
        if not executable:
            continue

        relative = Path(path_text)
        if not relative.parts or relative.parts[0] != "scripts":
            raise PublicationReadinessError(
                f"executable file is outside scripts/: {path_text}"
            )
        if relative.suffix.lower() not in ALLOWED_EXECUTABLE_SUFFIXES:
            raise PublicationReadinessError(
                f"unexpected executable type in scripts/: {path_text}"
            )
        executables.append(path_text)

    return sorted(executables)


def _check_sensitive_filenames(paths: list[str]) -> None:
    for path_text in paths:
        name = Path(path_text).name
        if name in SENSITIVE_FILENAMES or name.startswith(".env."):
            raise PublicationReadinessError(
                f"sensitive filename is visible in publication staging: {path_text}"
            )


def _read_text_for_scan(path_text: str) -> str | None:
    path = _resolve_visible(path_text)
    if path.suffix.lower() in BINARY_SUFFIXES:
        return None

    size = path.stat().st_size
    if size > MAX_TEXT_FILE_BYTES:
        raise PublicationReadinessError(
            f"non-binary file exceeds publication scan bound: {path_text}"
        )

    try:
        data = path.read_bytes()
    except OSError as exc:
        raise PublicationReadinessError(
            f"visible file cannot be read for publication scan: {path_text}"
        ) from exc

    if b"\0" in data[:8192]:
        return None

    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise PublicationReadinessError(
            f"non-binary file is not UTF-8 text: {path_text}"
        ) from exc


def _scan_text(paths: list[str]) -> None:
    for path_text in paths:
        text = _read_text_for_scan(path_text)
        if text is None:
            continue

        if CREDENTIAL_ASSIGNMENT.search(text):
            raise PublicationReadinessError(
                f"credential-like assignment detected in visible text: {path_text}"
            )

        for marker in PRIVATE_LOCATION_MARKERS:
            if marker in text:
                raise PublicationReadinessError(
                    f"private/local environment marker detected in visible text: {path_text}"
                )


def _check_skill_integrity() -> int:
    if not check_skill_integrity.SKILLS_DIR.is_dir():
        raise PublicationReadinessError("skills directory is missing")

    skill_dirs = sorted(
        path
        for path in check_skill_integrity.SKILLS_DIR.iterdir()
        if path.is_dir() and not path.is_symlink()
    )
    if not skill_dirs:
        raise PublicationReadinessError("no skill directories found")

    try:
        for skill_dir in skill_dirs:
            check_skill_integrity._contained(
                check_skill_integrity.SKILLS_DIR,
                skill_dir,
                label=skill_dir.name,
            )
            check_skill_integrity.validate_skill(skill_dir)
    except (
        OSError,
        UnicodeError,
        check_skill_integrity.SkillIntegrityError,
    ) as exc:
        raise PublicationReadinessError(
            f"Feed-owned Skill integrity failed: {exc}"
        ) from exc

    return len(skill_dirs)


def _check_pack_integrity(records: list[tuple[Path, dict]]) -> int:
    try:
        return check_pack_integrity.validate_inventory(records)
    except check_pack_integrity.PackIntegrityError as exc:
        raise PublicationReadinessError(f"Feed Pack integrity failed: {exc}") from exc


def _check_registry_release_invariants() -> tuple[int, int]:
    records, expected = build_registry.validate_registry()
    if not build_registry.check_index(expected):
        raise PublicationReadinessError(
            "registry/index.json is stale; rebuild it before publication review"
        )

    second_records, second_expected = build_registry.validate_registry()
    if expected != second_expected:
        raise PublicationReadinessError(
            "registry generation was not deterministic across repeated reads"
        )

    first_ids = [entry["id"] for _path, entry in records]
    second_ids = [entry["id"] for _path, entry in second_records]
    if first_ids != second_ids:
        raise PublicationReadinessError(
            "registry entry ordering was not deterministic across repeated reads"
        )

    for _entry_path, entry in records:
        artifact_id = entry["id"]
        provenance = entry["provenance"]
        if (
            provenance["type"] in {"adapted", "vendored"}
            and not provenance.get("upstream")
        ):
            raise PublicationReadinessError(
                f"{artifact_id}: adapted or vendored provenance requires upstream metadata"
            )

        if entry["releaseEligible"]:
            if entry["license"]["status"] != "approved":
                raise PublicationReadinessError(
                    f"{artifact_id}: releaseEligible requires an approved license"
                )
            if entry["verification"]["status"] != "passing":
                raise PublicationReadinessError(
                    f"{artifact_id}: releaseEligible requires passing verification"
                )

    pack_count = _check_pack_integrity(records)
    return len(records), pack_count


def _check_eval_integrity() -> tuple[int, int]:
    try:
        return check_eval_integrity.validate_all()
    except (
        OSError,
        UnicodeError,
        build_registry.RegistryError,
        check_eval_integrity.EvalIntegrityError,
    ) as exc:
        raise PublicationReadinessError(
            f"Feed Eval integrity failed: {exc}"
        ) from exc


def _check_registry_native_paths() -> tuple[int, int]:
    try:
        return check_registry_native_paths.validate_all()
    except (
        OSError,
        UnicodeError,
        build_registry.RegistryError,
        check_registry_native_paths.RegistryNativePathError,
    ) as exc:
        raise PublicationReadinessError(
            f"Feed registry native-path integrity failed: {exc}"
        ) from exc


def main() -> int:
    try:
        paths = _visible_paths()
        tracked_modes = _tracked_modes()
        executables = _check_modes(paths, tracked_modes)
        _check_sensitive_filenames(paths)
        _scan_text(paths)
        skill_count = _check_skill_integrity()
        artifact_count, pack_count = _check_registry_release_invariants()
        eval_count, eval_case_count = _check_eval_integrity()
        native_artifact_count, native_candidate_count = _check_registry_native_paths()
    except (
        OSError,
        UnicodeError,
        build_registry.RegistryError,
        PublicationReadinessError,
    ) as exc:
        print(f"publication readiness error: {exc}", file=sys.stderr)
        return 1

    print(
        "publication readiness valid: "
        f"{len(paths)} visible files; "
        f"{artifact_count} registry artifacts; "
        f"{skill_count} skills; "
        f"{pack_count} packs; "
        f"{eval_count} evals; "
        f"{eval_case_count} eval cases; "
        f"{native_artifact_count} native-path records; "
        f"{native_candidate_count} native candidates; "
        f"{len(executables)} executables"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
