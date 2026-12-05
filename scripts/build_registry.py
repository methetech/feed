#!/usr/bin/env python3
"""Validate Feed registry sidecars and deterministically rebuild the index."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_DIR = ROOT / "registry"
ENTRIES_DIR = REGISTRY_DIR / "entries"
SCHEMA_PATH = REGISTRY_DIR / "schema-v0.1.json"
INDEX_PATH = REGISTRY_DIR / "index.json"

SCHEMA_VERSION = "0.1-draft"
INDEX_STATUS = "pre-release-staging"
INDEX_SCHEMA = "schema-v0.1.json"


class RegistryError(ValueError):
    """Deterministic validation error suitable for a public build gate."""


def _reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise RegistryError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load_json(path: Path):
    try:
        return json.loads(
            path.read_text(encoding="utf-8"),
            object_pairs_hook=_reject_duplicate_keys,
        )
    except RegistryError:
        raise
    except (OSError, json.JSONDecodeError) as exc:
        try:
            label = path.relative_to(ROOT)
        except ValueError:
            label = path
        raise RegistryError(f"{label}: invalid JSON: {exc}") from exc


def canonical_json(value) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def _schema_type_matches(value, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "null":
        return value is None
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    raise RegistryError(f"unsupported schema type: {expected}")


def validate_schema(value, schema, path="$"):
    """Validate the JSON-Schema subset used by registry/schema-v0.1.json."""
    if not isinstance(schema, dict):
        raise RegistryError(f"{path}: schema node must be an object")

    if "const" in schema and value != schema["const"]:
        raise RegistryError(f"{path}: expected constant {schema['const']!r}")

    if "enum" in schema and value not in schema["enum"]:
        raise RegistryError(f"{path}: value is not in the allowed enum")

    expected_type = schema.get("type")
    if expected_type is not None:
        if not isinstance(expected_type, str):
            raise RegistryError(f"{path}: unsupported non-string schema type")
        if not _schema_type_matches(value, expected_type):
            raise RegistryError(f"{path}: expected {expected_type}")

    if isinstance(value, str):
        minimum = schema.get("minLength")
        if minimum is not None and len(value) < int(minimum):
            raise RegistryError(f"{path}: string is shorter than minLength")
        pattern = schema.get("pattern")
        if pattern is not None and re.search(pattern, value) is None:
            raise RegistryError(f"{path}: string does not match required pattern")

    if isinstance(value, list):
        minimum = schema.get("minItems")
        if minimum is not None and len(value) < int(minimum):
            raise RegistryError(f"{path}: array is shorter than minItems")
        item_schema = schema.get("items")
        if item_schema is not None:
            for index, item in enumerate(value):
                validate_schema(item, item_schema, f"{path}[{index}]")

    if isinstance(value, dict):
        required = schema.get("required") or []
        for key in required:
            if key not in value:
                raise RegistryError(f"{path}: missing required property {key!r}")

        properties = schema.get("properties") or {}
        if not isinstance(properties, dict):
            raise RegistryError(f"{path}: schema properties must be an object")
        for key, child in value.items():
            if key in properties:
                validate_schema(child, properties[key], f"{path}.{key}")
            elif schema.get("additionalProperties") is False:
                raise RegistryError(f"{path}: unexpected property {key!r}")


def resolve_repo_path(relative_path: str, *, label: str) -> Path:
    candidate = Path(relative_path)
    if candidate.is_absolute() or ".." in candidate.parts:
        raise RegistryError(f"{label}: path must stay repository-relative")
    resolved = (ROOT / candidate).resolve()
    try:
        resolved.relative_to(ROOT.resolve())
    except ValueError as exc:
        raise RegistryError(f"{label}: path escapes repository root") from exc
    return resolved


def validate_entry(entry_path: Path, schema: dict) -> dict:
    entry = load_json(entry_path)
    validate_schema(entry, schema)

    artifact_id = entry["id"]
    if entry_path.stem != artifact_id:
        raise RegistryError(
            f"{entry_path.relative_to(ROOT)}: filename must match id {artifact_id!r}"
        )

    native_path = resolve_repo_path(
        entry["nativePath"], label=f"{artifact_id}.nativePath"
    )
    if not native_path.exists():
        raise RegistryError(
            f"{artifact_id}.nativePath: target does not exist: {entry['nativePath']}"
        )
    if not native_path.is_file():
        raise RegistryError(f"{artifact_id}.nativePath: target is not a file")

    return entry


def load_entries(schema: dict) -> list[tuple[Path, dict]]:
    if not ENTRIES_DIR.is_dir():
        raise RegistryError("registry/entries directory is missing")

    records = []
    seen_ids = set()
    for entry_path in sorted(ENTRIES_DIR.glob("*.json"), key=lambda p: p.name):
        entry = validate_entry(entry_path, schema)
        artifact_id = entry["id"]
        if artifact_id in seen_ids:
            raise RegistryError(f"duplicate artifact id: {artifact_id}")
        seen_ids.add(artifact_id)
        records.append((entry_path, entry))

    if not records:
        raise RegistryError("registry contains no artifact entries")

    for _entry_path, entry in records:
        for related in entry.get("related") or []:
            if related.startswith("external:"):
                if not related.removeprefix("external:").strip():
                    raise RegistryError(f"{entry['id']}.related: empty external reference")
                continue
            if related not in seen_ids:
                raise RegistryError(
                    f"{entry['id']}.related: unresolved artifact id {related!r}"
                )

    return records


def build_index(records: list[tuple[Path, dict]]) -> dict:
    artifacts = []
    for entry_path, entry in sorted(records, key=lambda item: item[1]["id"]):
        artifacts.append(
            {
                "id": entry["id"],
                "entry": entry_path.relative_to(REGISTRY_DIR).as_posix(),
            }
        )
    return {
        "schemaVersion": SCHEMA_VERSION,
        "status": INDEX_STATUS,
        "entrySchema": INDEX_SCHEMA,
        "artifacts": artifacts,
    }


def validate_registry() -> tuple[list[tuple[Path, dict]], dict]:
    schema = load_json(SCHEMA_PATH)
    records = load_entries(schema)
    return records, build_index(records)


def check_index(expected: dict) -> bool:
    try:
        current = INDEX_PATH.read_text(encoding="utf-8")
    except OSError as exc:
        raise RegistryError(f"registry/index.json: cannot read index: {exc}") from exc
    return current == canonical_json(expected)


def write_index(expected: dict) -> bool:
    rendered = canonical_json(expected)
    try:
        current = INDEX_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        current = ""
    if current == rendered:
        return False
    INDEX_PATH.write_text(rendered, encoding="utf-8", newline="\n")
    return True


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate entries and fail if registry/index.json is not canonical",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    try:
        records, expected = validate_registry()
        if args.check:
            if not check_index(expected):
                raise RegistryError(
                    "registry/index.json is stale; run scripts/build_registry.py"
                )
            action = "index canonical"
        else:
            changed = write_index(expected)
            action = "index updated" if changed else "index unchanged"
    except RegistryError as exc:
        print(f"registry error: {exc}", file=sys.stderr)
        return 1

    print(f"registry valid: {len(records)} artifacts; {action}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
