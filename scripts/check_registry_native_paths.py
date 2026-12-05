#!/usr/bin/env python3
"""Validate Feed registry family/native-path alignment and discoverability."""

from __future__ import annotations

import sys
from pathlib import Path

import build_registry

ROOT = Path(__file__).resolve().parents[1]

FAMILY_ROOTS = {
    "skill": "skills",
    "prompt": "prompts",
    "rule": "rules",
    "agent": "agents",
    "workflow": "workflows",
    "eval": "evals",
    "hook": "hooks",
    "policy": "policies",
    "profile": "profiles",
    "connection": "connections",
    "pack": "packs",
}


class RegistryNativePathError(ValueError):
    """Deterministic family/native-path validation failure."""


def _expected_shape(entry: dict) -> None:
    artifact_id = entry["id"]
    family = entry["family"]
    native = Path(entry["nativePath"])

    expected_root = FAMILY_ROOTS[family]
    if not native.parts or native.parts[0] != expected_root:
        raise RegistryNativePathError(
            f"{artifact_id}: {family} nativePath must live under {expected_root}/"
        )

    if family == "skill":
        expected = Path("skills") / artifact_id / "SKILL.md"
        if native != expected:
            raise RegistryNativePathError(
                f"{artifact_id}: Skill nativePath must be {expected.as_posix()}"
            )
    elif family == "eval":
        if native.name != "cases.json" or len(native.parts) < 3:
            raise RegistryNativePathError(
                f"{artifact_id}: Eval nativePath must be evals/<suite>/cases.json"
            )
    elif family in {"profile", "connection", "pack"}:
        expected = Path(expected_root) / f"{artifact_id}.json"
        if native != expected:
            raise RegistryNativePathError(
                f"{artifact_id}: {family} nativePath must be {expected.as_posix()}"
            )
    elif family in {"prompt", "rule", "agent", "workflow", "policy"}:
        expected = Path(expected_root) / f"{artifact_id}.md"
        if native != expected:
            raise RegistryNativePathError(
                f"{artifact_id}: {family} nativePath must be {expected.as_posix()}"
            )


def _candidate_paths() -> set[str]:
    candidates: set[str] = set()

    for path in (ROOT / "skills").glob("*/SKILL.md"):
        if path.is_file() and not path.is_symlink():
            candidates.add(path.relative_to(ROOT).as_posix())

    for path in (ROOT / "evals").glob("*/cases.json"):
        if path.is_file() and not path.is_symlink():
            candidates.add(path.relative_to(ROOT).as_posix())

    for root in ("prompts", "rules", "agents", "workflows", "policies", "hooks"):
        directory = ROOT / root
        if not directory.is_dir():
            continue
        for suffix in ("*.md", "*.json"):
            for path in directory.glob(suffix):
                if path.is_file() and not path.is_symlink() and path.name != "README.md" and not path.name.endswith(".README.md"):
                    candidates.add(path.relative_to(ROOT).as_posix())

    for root in ("profiles", "connections", "packs"):
        directory = ROOT / root
        if not directory.is_dir():
            continue
        for path in directory.glob("*.json"):
            if path.is_file() and not path.is_symlink():
                candidates.add(path.relative_to(ROOT).as_posix())

    return candidates


def validate_all() -> tuple[int, int]:
    records, expected = build_registry.validate_registry()
    if not build_registry.check_index(expected):
        raise RegistryNativePathError(
            "registry/index.json is stale; rebuild it before native-path validation"
        )

    registered: set[str] = set()
    for _entry_path, entry in records:
        _expected_shape(entry)
        native_path = entry["nativePath"]
        if native_path in registered:
            raise RegistryNativePathError(
                f"multiple registry entries reference nativePath {native_path}"
            )
        registered.add(native_path)

        if entry["family"] in {"profile", "connection", "pack", "eval"}:
            native = build_registry.load_json(
                build_registry.resolve_repo_path(
                    native_path, label=f"{entry['id']}.nativePath"
                )
            )
            if not isinstance(native, dict):
                raise RegistryNativePathError(
                    f"{entry['id']}: JSON native artifact must be an object"
                )
            if native.get("id") != entry["id"]:
                raise RegistryNativePathError(
                    f"{entry['id']}: native artifact id does not match registry id"
                )
            if native.get("family") != entry["family"]:
                raise RegistryNativePathError(
                    f"{entry['id']}: native artifact family does not match registry family"
                )

    candidates = _candidate_paths()
    orphaned = sorted(candidates - registered)
    if orphaned:
        raise RegistryNativePathError(
            f"unregistered native artifact candidate: {orphaned[0]}"
        )

    return len(records), len(candidates)


def main() -> int:
    try:
        artifact_count, candidate_count = validate_all()
    except (
        OSError,
        UnicodeError,
        build_registry.RegistryError,
        RegistryNativePathError,
    ) as exc:
        print(f"registry native-path error: {exc}", file=sys.stderr)
        return 1

    print(
        f"registry native paths valid: {artifact_count} artifacts; "
        f"{candidate_count} native candidates"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
