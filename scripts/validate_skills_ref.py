#!/usr/bin/env python3
"""Run the pinned Agent Skills reference validator on Windows or POSIX."""

from __future__ import annotations

import importlib.metadata
import shutil
import subprocess
import sys
from pathlib import Path

import check_skill_integrity

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = "0.1.1"


def main() -> int:
    try:
        actual = importlib.metadata.version("skills-ref")
    except importlib.metadata.PackageNotFoundError:
        print("Install requirements-validation.txt in the validation environment first.", file=sys.stderr)
        return 2
    cli = shutil.which("agentskills")
    if actual != EXPECTED or not cli:
        print("Pinned skills-ref version or agentskills CLI is unavailable.", file=sys.stderr)
        return 2
    directories = sorted(path.parent for path in (ROOT / "skills").glob("*/SKILL.md"))
    if not directories:
        print("No native Skills found.", file=sys.stderr)
        return 1
    try:
        for directory in directories:
            # Keep validation logs repository-relative, including on local workstations.
            completed = subprocess.run(
                [cli, "validate", directory.relative_to(ROOT).as_posix()],
                cwd=ROOT,
                check=False,
            )
            if completed.returncode:
                return 1
    except OSError:
        print("Agent Skills reference validator could not start.", file=sys.stderr)
        return 2
    if check_skill_integrity.main():
        return 1
    print(f"Validated {len(directories)} Feed Skills with skills-ref {EXPECTED}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
