#!/usr/bin/env python3
"""Compose Feed's deterministic staging and release-candidate gates."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Gate:
    name: str
    argv: tuple[str, ...]


def _python(script: str, *args: str) -> tuple[str, ...]:
    return (sys.executable, str(ROOT / "scripts" / script), *args)


def _unittest_discovery() -> tuple[str, ...]:
    return (
        sys.executable,
        "-m",
        "unittest",
        "discover",
        "-s",
        str(ROOT / "tests"),
        "-p",
        "test_*.py",
    )


def _staging_gates() -> list[Gate]:
    return [
        Gate("registry", _python("build_registry.py", "--check")),
        Gate("human-readable source inventory", _python("build_artifact_inventory.py", "--check")),
        Gate("public catalog contract", _python("check_catalog_contract.py")),
        Gate("public catalog conformance tests", _unittest_discovery()),
        Gate("skill integrity", _python("check_skill_integrity.py")),
        Gate("eval integrity", _python("check_eval_integrity.py")),
        Gate("native-path integrity", _python("check_registry_native_paths.py")),
        Gate("README and FAQ integrity", _python("check_readme_integrity.py")),
        Gate("publication readiness", _python("check_publication_readiness.py")),
        Gate("reachable Git history", _python("check_git_history_readiness.py")),
        Gate("release metadata report", _python("report_release_readiness.py")),
        Gate("MIT license consistency", _python("check_license_readiness.py")),
        Gate("Git whitespace", ("git", "diff", "--check")),
    ]


def _public_repo_gates(scanner: str = "detect-secrets") -> list[Gate]:
    return [
        Gate("Agent Skills reference validation", _python("validate_skills_ref.py")),
        Gate(f"external secret scan ({scanner})", _python(
            "check_detect_secrets.py" if scanner == "detect-secrets" else "check_external_secrets.py"
        )),
    ]


def _release_only_gates() -> list[Gate]:
    return [Gate("release eligibility", _python("report_release_readiness.py", "--require-release-eligible"))]


def _run_gate(gate: Gate) -> bool:
    print(f"\n==> {gate.name}", flush=True)
    try:
        completed = subprocess.run(
            list(gate.argv),
            cwd=ROOT,
            check=False,
        )
    except OSError as exc:
        print(
            f"release gate error: {gate.name} could not start: {exc.__class__.__name__}",
            file=sys.stderr,
        )
        return False

    if completed.returncode == 0:
        print(f"PASS: {gate.name}")
        return True

    print(
        f"FAIL: {gate.name} (exit {completed.returncode})",
        file=sys.stderr,
    )
    return False


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--public-repo",
        action="store_true",
        help="add reference validation and external secret scan without requiring catalog release",
    )
    modes.add_argument(
        "--release",
        action="store_true",
        help=(
            "add fail-closed public-release gates: explicit release eligibility, "
            "pinned Agent Skills reference validation and the external secret scan"
        ),
    )
    parser.add_argument(
        "--scanner", choices=("detect-secrets", "gitleaks"), default="detect-secrets",
        help="select the independent offline scan; Gitleaks is an additional supported option",
    )
    parser.add_argument(
        "--local-venv",
        action="store_true",
        help="run checks in an explicitly prepared, ignored .venv",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    if args.local_venv:
        folder = ROOT / ".venv" / ("Scripts" if os.name == "nt" else "bin")
        python = folder / ("python.exe" if os.name == "nt" else "python")
        if not python.is_file():
            print("Prepare the project-local .venv first.", file=sys.stderr)
            return 2
        mode = ["--release"] if args.release else ["--public-repo"] if args.public_repo else []
        env = {**os.environ, "PATH": str(folder) + os.pathsep + os.environ.get("PATH", "")}
        return subprocess.run(
            [str(python), "-B", str(Path(__file__).resolve()), *mode, "--scanner", args.scanner],
            cwd=ROOT, env=env, check=False,
        ).returncode
    gates = _staging_gates()
    if args.public_repo or args.release:
        gates.extend(_public_repo_gates(args.scanner))
    if args.release:
        gates.extend(_release_only_gates())

    failed: list[str] = []
    for gate in gates:
        if not _run_gate(gate):
            failed.append(gate.name)

    mode = "release" if args.release else "public-repo" if args.public_repo else "staging"
    passed_count = len(gates) - len(failed)
    print(
        f"\nFeed {mode} gate summary: {passed_count}/{len(gates)} passed; "
        f"{len(failed)} failed"
    )

    if failed:
        for name in failed:
            print(f"  - {name}", file=sys.stderr)
        return 1

    print(
        "Checks passed. This is not publication approval; "
        "exact-candidate disclosure review and owner authorization remain independent."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
