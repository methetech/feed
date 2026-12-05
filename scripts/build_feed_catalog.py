#!/usr/bin/env python3
"""Build Feed's deterministic release-only public catalog."""

from __future__ import annotations

import argparse
import copy
import sys
from pathlib import Path

import build_registry
import check_registry_native_paths
import check_pack_integrity

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "registry" / "catalog.json"
CATALOG_SCHEMA_PATH = ROOT / "registry" / "catalog-schema-v0.1.json"
SCHEMA_VERSION = "0.1-draft"
CANONICAL_ORIGIN = "https://feed.methe.tech"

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


class CatalogError(ValueError):
    """A deterministic public-catalog projection failure."""


def _validate_release_metadata(entry: dict) -> None:
    artifact_id = entry["id"]
    license_record = entry["license"]
    verification = entry["verification"]

    if license_record.get("status") != "approved":
        raise CatalogError(
            f"{artifact_id}: releaseEligible artifact requires approved license"
        )
    if not license_record.get("identifier"):
        raise CatalogError(
            f"{artifact_id}: releaseEligible artifact requires a public license identifier"
        )
    if verification.get("status") != "passing":
        raise CatalogError(
            f"{artifact_id}: releaseEligible artifact requires passing verification"
        )
    evidence = verification.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        raise CatalogError(
            f"{artifact_id}: passing verification requires public-safe evidence"
        )


def _validate_pack_release_closure(entry: dict, release_ids: set[str]) -> None:
    if entry["family"] != "pack":
        return

    native_path = build_registry.resolve_repo_path(
        entry["nativePath"], label=f"{entry['id']}.nativePath"
    )
    pack = build_registry.load_json(native_path)
    members = pack.get("members")
    if not isinstance(members, list):
        raise CatalogError(f"{entry['id']}: Pack members must be an array")

    missing = []
    for member in members:
        if not isinstance(member, dict) or not isinstance(member.get("id"), str):
            raise CatalogError(f"{entry['id']}: Pack member id is invalid")
        member_id = member["id"]
        if member_id not in release_ids:
            missing.append(member_id)

    if missing:
        raise CatalogError(
            f"{entry['id']}: release Pack references non-released members: "
            + ", ".join(sorted(missing))
        )


def _project_entry(entry: dict, release_ids: set[str]) -> dict:
    family = entry["family"]
    root = FAMILY_ROOTS.get(family)
    if root is None:
        raise CatalogError(f"{entry['id']}: unsupported public catalog family {family!r}")

    record = {
        "id": entry["id"],
        "family": family,
        "title": entry["title"],
        "summary": entry["summary"],
        "artifactVersion": entry["artifactVersion"],
        "maturity": entry["maturity"],
        "url": f"{CANONICAL_ORIGIN}/{root}/{entry['id']}",
        "disclosureClass": entry["disclosureClass"],
        "authors": copy.deepcopy(entry["authors"]),
        "license": copy.deepcopy(entry["license"]),
        "compatibility": copy.deepcopy(entry.get("compatibility") or []),
        "security": copy.deepcopy(entry["security"]),
        "verification": copy.deepcopy(entry["verification"]),
        "provenance": copy.deepcopy(entry["provenance"]),
    }

    public_related = sorted(
        related
        for related in entry.get("related") or []
        if related in release_ids
    )
    if public_related:
        record["related"] = public_related
    return record


def build_catalog() -> dict:
    if not CATALOG_SCHEMA_PATH.is_file():
        raise CatalogError("registry/catalog-schema-v0.1.json is missing")
    build_registry.load_json(CATALOG_SCHEMA_PATH)

    records, expected_index = build_registry.validate_registry()
    if not build_registry.check_index(expected_index):
        raise CatalogError(
            "registry/index.json is stale; rebuild the staging registry first"
        )

    try:
        check_registry_native_paths.validate_all()
        check_pack_integrity.validate_inventory(records)
    except (
        OSError,
        UnicodeError,
        build_registry.RegistryError,
        check_registry_native_paths.RegistryNativePathError,
        check_pack_integrity.PackIntegrityError,
    ) as exc:
        raise CatalogError(f"registry native-path or Pack integrity failed: {exc}") from exc

    release_entries = sorted(
        (entry for _entry_path, entry in records if entry["releaseEligible"]),
        key=lambda entry: entry["id"],
    )
    release_ids = {entry["id"] for entry in release_entries}

    for entry in release_entries:
        _validate_release_metadata(entry)
        _validate_pack_release_closure(entry, release_ids)

    artifacts = [_project_entry(entry, release_ids) for entry in release_entries]
    return {
        "schemaVersion": SCHEMA_VERSION,
        "canonicalOrigin": CANONICAL_ORIGIN,
        "artifactCount": len(artifacts),
        "artifacts": artifacts,
    }


def _render(catalog: dict) -> str:
    return build_registry.canonical_json(catalog)


def check_catalog(expected: dict) -> bool:
    try:
        current = CATALOG_PATH.read_text(encoding="utf-8")
    except OSError as exc:
        raise CatalogError(f"registry/catalog.json cannot be read: {exc}") from exc
    return current == _render(expected)


def write_catalog(expected: dict) -> bool:
    rendered = _render(expected)
    try:
        current = CATALOG_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        current = ""
    if current == rendered:
        return False
    CATALOG_PATH.write_text(rendered, encoding="utf-8", newline="\n")
    return True


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail when registry/catalog.json is not the canonical release projection",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    try:
        expected = build_catalog()
        if args.check:
            if not check_catalog(expected):
                raise CatalogError(
                    "registry/catalog.json is stale; run scripts/build_feed_catalog.py"
                )
            action = "catalog canonical"
        else:
            changed = write_catalog(expected)
            action = "catalog updated" if changed else "catalog unchanged"
    except (OSError, UnicodeError, build_registry.RegistryError, CatalogError) as exc:
        print(f"catalog error: {exc}", file=sys.stderr)
        return 1

    print(
        f"public catalog valid: {expected['artifactCount']} release artifacts; {action}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
