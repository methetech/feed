#!/usr/bin/env python3
"""Validate Feed public conformance Eval fixtures deterministically."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import build_registry

ROOT = Path(__file__).resolve().parents[1]
EVALS_DIR = ROOT / "evals"
CASE_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,119}$")


class EvalIntegrityError(ValueError):
    """Deterministic validation error for public conformance fixtures."""


def _required_text(value, *, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise EvalIntegrityError(f"{label}: expected a non-empty string")
    return value.strip()


def validate_eval(entry: dict) -> int:
    artifact_id = entry["id"]
    native_text = entry["nativePath"]
    native_relative = Path(native_text)

    if not native_relative.parts or native_relative.parts[0] != "evals":
        raise EvalIntegrityError(f"{artifact_id}: Eval nativePath must live under evals/")
    if native_relative.name != "cases.json":
        raise EvalIntegrityError(f"{artifact_id}: Eval nativePath must end in cases.json")

    native_path = build_registry.resolve_repo_path(
        native_text, label=f"{artifact_id}.nativePath"
    )
    document = build_registry.load_json(native_path)
    if not isinstance(document, dict):
        raise EvalIntegrityError(f"{artifact_id}: Eval document must be an object")

    if document.get("schemaVersion") != entry["schemaVersion"]:
        raise EvalIntegrityError(f"{artifact_id}: Eval schemaVersion must match its registry entry")
    if document.get("id") != artifact_id:
        raise EvalIntegrityError(f"{artifact_id}: Eval id must match its registry entry")
    if document.get("family") != "eval":
        raise EvalIntegrityError(f"{artifact_id}: Eval family must be 'eval'")
    if document.get("disclosureClass") != entry["disclosureClass"]:
        raise EvalIntegrityError(f"{artifact_id}: Eval disclosureClass must match its registry entry")
    if document.get("maturity") != entry["maturity"]:
        raise EvalIntegrityError(f"{artifact_id}: Eval maturity must match its registry entry")

    _required_text(document.get("description"), label=f"{artifact_id}.description")

    cases = document.get("cases")
    if not isinstance(cases, list) or not cases:
        raise EvalIntegrityError(f"{artifact_id}: cases must be a non-empty array")

    seen_ids: set[str] = set()
    for index, case in enumerate(cases):
        label = f"{artifact_id}.cases[{index}]"
        if not isinstance(case, dict):
            raise EvalIntegrityError(f"{label}: case must be an object")

        case_id = _required_text(case.get("id"), label=f"{label}.id")
        if CASE_ID_RE.fullmatch(case_id) is None:
            raise EvalIntegrityError(f"{label}.id: expected lower-case kebab-case identifier")
        if case_id in seen_ids:
            raise EvalIntegrityError(f"{artifact_id}: duplicate case id {case_id!r}")
        seen_ids.add(case_id)

        for field in ("given", "when", "then"):
            _required_text(case.get(field), label=f"{label}.{field}")

    return len(cases)


def validate_all() -> tuple[int, int]:
    records, _expected = build_registry.validate_registry()
    eval_entries = [entry for _path, entry in records if entry["family"] == "eval"]
    if not eval_entries:
        raise EvalIntegrityError("registry contains no Eval entries")

    registered_paths: set[str] = set()
    total_cases = 0
    for entry in eval_entries:
        native_path = entry["nativePath"]
        if native_path in registered_paths:
            raise EvalIntegrityError(
                f"multiple Eval entries reference the same nativePath: {native_path}"
            )
        registered_paths.add(native_path)
        total_cases += validate_eval(entry)

    discovered_paths = {
        path.relative_to(ROOT).as_posix()
        for path in EVALS_DIR.rglob("cases.json")
        if path.is_file() and not path.is_symlink()
    }
    missing_registry = sorted(discovered_paths - registered_paths)
    if missing_registry:
        raise EvalIntegrityError("unregistered Eval fixture file: " + missing_registry[0])

    missing_fixture = sorted(registered_paths - discovered_paths)
    if missing_fixture:
        raise EvalIntegrityError("registered Eval fixture is not discoverable: " + missing_fixture[0])

    return len(eval_entries), total_cases


def main() -> int:
    try:
        eval_count, case_count = validate_all()
    except (OSError, UnicodeError, build_registry.RegistryError, EvalIntegrityError) as exc:
        print(f"eval integrity error: {exc}", file=sys.stderr)
        return 1

    print(f"eval integrity valid: {eval_count} evals; {case_count} cases")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
