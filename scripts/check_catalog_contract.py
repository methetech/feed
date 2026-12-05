#!/usr/bin/env python3
"""Validate Feed's committed release-only catalog against its public contract."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import build_feed_catalog
import build_registry

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "registry" / "catalog.json"
SCHEMA_PATH = ROOT / "registry" / "catalog-schema-v0.1.json"


class CatalogContractError(ValueError):
    """A deterministic catalog-contract failure safe for public logs."""


def _type_matches(value, expected: str) -> bool:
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
    raise CatalogContractError(f"unsupported schema type: {expected}")


def _resolve_local_ref(ref: str, root_schema: dict, *, path: str):
    if not ref.startswith("#/"):
        raise CatalogContractError(f"{path}: unsupported schema reference {ref!r}")

    current = root_schema
    for raw_part in ref[2:].split("/"):
        part = raw_part.replace("~1", "/").replace("~0", "~")
        if not isinstance(current, dict) or part not in current:
            raise CatalogContractError(f"{path}: unresolved schema reference {ref!r}")
        current = current[part]
    return current


def validate_schema(value, schema, *, root_schema: dict, path: str = "$") -> None:
    if not isinstance(schema, dict):
        raise CatalogContractError(f"{path}: schema node must be an object")

    if "$ref" in schema:
        ref = schema["$ref"]
        if not isinstance(ref, str):
            raise CatalogContractError(f"{path}: schema reference must be a string")
        target = _resolve_local_ref(ref, root_schema, path=path)
        validate_schema(value, target, root_schema=root_schema, path=path)

    if "const" in schema and value != schema["const"]:
        raise CatalogContractError(f"{path}: constant does not match")
    if "enum" in schema and value not in schema["enum"]:
        raise CatalogContractError(f"{path}: value is not in the allowed enum")

    expected_type = schema.get("type")
    if expected_type is not None:
        if not isinstance(expected_type, str) or not _type_matches(value, expected_type):
            raise CatalogContractError(f"{path}: type does not match schema")

    if isinstance(value, str):
        minimum = schema.get("minLength")
        if minimum is not None and len(value) < int(minimum):
            raise CatalogContractError(f"{path}: string is shorter than minLength")
        pattern = schema.get("pattern")
        if pattern is not None and re.search(pattern, value) is None:
            raise CatalogContractError(f"{path}: string does not match required pattern")

    if isinstance(value, (int, float)) and not isinstance(value, bool):
        minimum = schema.get("minimum")
        if minimum is not None and value < minimum:
            raise CatalogContractError(f"{path}: number is smaller than minimum")

    if isinstance(value, list):
        minimum = schema.get("minItems")
        if minimum is not None and len(value) < int(minimum):
            raise CatalogContractError(f"{path}: array is shorter than minItems")
        item_schema = schema.get("items")
        if item_schema is not None:
            for index, item in enumerate(value):
                validate_schema(
                    item,
                    item_schema,
                    root_schema=root_schema,
                    path=f"{path}[{index}]",
                )

    if isinstance(value, dict):
        required = schema.get("required") or []
        for key in required:
            if key not in value:
                raise CatalogContractError(f"{path}: missing required property {key!r}")

        properties = schema.get("properties") or {}
        if not isinstance(properties, dict):
            raise CatalogContractError(f"{path}: schema properties must be an object")
        for key, child in value.items():
            if key in properties:
                validate_schema(
                    child,
                    properties[key],
                    root_schema=root_schema,
                    path=f"{path}.{key}",
                )
            elif schema.get("additionalProperties") is False:
                raise CatalogContractError(f"{path}: unexpected property {key!r}")


def validate_catalog() -> dict:
    schema = build_registry.load_json(SCHEMA_PATH)
    catalog = build_registry.load_json(CATALOG_PATH)
    validate_schema(catalog, schema, root_schema=schema)

    artifacts = catalog["artifacts"]
    if catalog["artifactCount"] != len(artifacts):
        raise CatalogContractError("artifactCount does not match artifacts length")

    ids = [artifact["id"] for artifact in artifacts]
    if len(ids) != len(set(ids)):
        raise CatalogContractError("public catalog contains duplicate artifact ids")
    if ids != sorted(ids):
        raise CatalogContractError("public catalog artifacts are not sorted by id")

    expected = build_feed_catalog.build_catalog()
    if catalog != expected:
        raise CatalogContractError("public catalog is stale relative to the reviewed registry")

    raw = CATALOG_PATH.read_text(encoding="utf-8")
    if raw != build_registry.canonical_json(catalog):
        raise CatalogContractError("public catalog is not canonical UTF-8 JSON")
    return catalog


def main() -> int:
    try:
        catalog = validate_catalog()
    except (
        OSError,
        UnicodeError,
        build_registry.RegistryError,
        build_feed_catalog.CatalogError,
        CatalogContractError,
    ) as exc:
        print(f"catalog contract error: {exc}", file=sys.stderr)
        return 1

    print(
        "catalog contract valid: "
        f"{catalog['artifactCount']} release artifacts; schema and projection canonical"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
