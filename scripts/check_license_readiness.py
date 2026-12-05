#!/usr/bin/env python3
"""Check the original-MIT repository license policy without approving release."""

from __future__ import annotations

import sys
from pathlib import Path

import build_registry

ROOT = Path(__file__).resolve().parents[1]
# Compare the exact reviewed public notice, rather than storing an opaque digest.
NOTICE = """MIT License

Copyright (c) 2026 Mete Avcı (Me the Tech)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


class LicenseReadinessError(ValueError):
    pass


def validate_entry(entry: dict) -> None:
    artifact_id = entry["id"]
    if entry["provenance"]["type"] != "original":
        raise LicenseReadinessError(
            f"{artifact_id}: non-original material needs a reviewed upstream-notice process"
        )
    if entry["license"] != {"status": "approved", "identifier": "MIT"}:
        raise LicenseReadinessError(f"{artifact_id}: original material must declare approved MIT")


def validate_notice(root: Path, records: list[tuple[Path, dict]]) -> int:
    notice = (root / "LICENSE").read_text(encoding="utf-8")
    if notice != NOTICE:
        raise LicenseReadinessError("root LICENSE differs from the reviewed MIT notice")

    skills = 0
    for _, entry in records:
        validate_entry(entry)
        if entry["family"] != "skill":
            continue
        native = root / entry["nativePath"]
        parts = native.read_text(encoding="utf-8").split("---", 2)
        if len(parts) != 3 or parts[0] or "license: MIT" not in parts[1].splitlines():
            raise LicenseReadinessError(f"{entry['id']}: missing native MIT license metadata")
        if (native.parent / "LICENSE").read_text(encoding="utf-8") != notice:
            raise LicenseReadinessError(f"{entry['id']}: bundled LICENSE differs from root notice")
        skills += 1
    return skills


def main() -> int:
    try:
        records, expected = build_registry.validate_registry()
        if not build_registry.check_index(expected):
            raise LicenseReadinessError("registry index is stale")
        count = validate_notice(ROOT, records)
    except (OSError, UnicodeError, build_registry.RegistryError, LicenseReadinessError) as exc:
        print(f"license readiness error: {exc}", file=sys.stderr)
        return 1
    print(f"license readiness valid: {len(records)} original MIT artifacts; {count} Skill notices")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
