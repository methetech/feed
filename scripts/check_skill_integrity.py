#!/usr/bin/env python3
"""Feed-owned structural integrity checks for native Agent Skills."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
SKILL_FILE = "SKILL.md"
MAX_SKILL_MD_LINES = 500

MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
CODE_PATH_RE = re.compile(r"`((?:references|scripts|assets)/[^`\s]+)`")
BUNDLE_DIRS = ("references", "scripts", "assets")


class SkillIntegrityError(ValueError):
    pass


def _contained(root: Path, candidate: Path, *, label: str) -> Path:
    resolved_root = root.resolve()
    resolved = candidate.resolve()
    try:
        resolved.relative_to(resolved_root)
    except ValueError as exc:
        raise SkillIntegrityError(f"{label}: path escapes skill root") from exc
    return resolved


def _local_markdown_target(raw: str) -> str | None:
    target = str(raw or "").strip()
    if not target or target.startswith("#"):
        return None
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1].strip()
    # Markdown destinations may include an optional title after whitespace.
    target = target.split(maxsplit=1)[0]
    parts = urlsplit(target)
    if parts.scheme or parts.netloc:
        return None
    path = unquote(parts.path).strip()
    return path or None


def _validate_referenced_path(skill_dir: Path, raw_path: str, *, label: str) -> str:
    candidate_text = str(raw_path or "").strip()
    if not candidate_text:
        raise SkillIntegrityError(f"{label}: empty local reference")
    candidate = Path(candidate_text)
    if candidate.is_absolute():
        raise SkillIntegrityError(f"{label}: absolute paths are not allowed")
    if ".." in candidate.parts:
        raise SkillIntegrityError(f"{label}: parent traversal is not allowed")
    resolved = _contained(skill_dir, skill_dir / candidate, label=label)
    if not resolved.exists():
        raise SkillIntegrityError(f"{label}: missing referenced path {candidate_text!r}")
    return candidate.as_posix()


def validate_skill(skill_dir: Path) -> tuple[int, int]:
    skill_md = skill_dir / SKILL_FILE
    if not skill_md.is_file():
        raise SkillIntegrityError(f"{skill_dir.name}: missing {SKILL_FILE}")
    if skill_md.is_symlink():
        raise SkillIntegrityError(f"{skill_dir.name}/{SKILL_FILE}: symlinks are not allowed")

    text = skill_md.read_text(encoding="utf-8")
    line_count = len(text.splitlines())
    if line_count > MAX_SKILL_MD_LINES:
        raise SkillIntegrityError(
            f"{skill_dir.name}/{SKILL_FILE}: {line_count} lines exceeds Feed limit "
            f"of {MAX_SKILL_MD_LINES}"
        )

    referenced = set()
    for match in MARKDOWN_LINK_RE.finditer(text):
        local = _local_markdown_target(match.group(1))
        if local is None:
            continue
        referenced.add(
            _validate_referenced_path(
                skill_dir,
                local,
                label=f"{skill_dir.name}/{SKILL_FILE} markdown link",
            )
        )

    for match in CODE_PATH_RE.finditer(text):
        local = match.group(1).rstrip(".,;:")
        referenced.add(
            _validate_referenced_path(
                skill_dir,
                local,
                label=f"{skill_dir.name}/{SKILL_FILE} bundled path",
            )
        )

    bundled_files = 0
    for path in sorted(skill_dir.rglob("*")):
        if path == skill_md:
            continue
        if path.is_symlink():
            raise SkillIntegrityError(
                f"{skill_dir.name}/{path.relative_to(skill_dir).as_posix()}: "
                "symlinks are not allowed"
            )
        if not path.is_file():
            continue
        bundled_files += 1
        relative = path.relative_to(skill_dir).as_posix()
        if relative.startswith("references/"):
            if len(Path(relative).parts) != 2:
                raise SkillIntegrityError(
                    f"{skill_dir.name}/{relative}: reference files must be one level "
                    "below references/"
                )
            if relative not in referenced:
                raise SkillIntegrityError(
                    f"{skill_dir.name}/{relative}: reference file is not directly "
                    f"discoverable from {SKILL_FILE}"
                )

    return line_count, bundled_files


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("skill integrity error: skills directory is missing", file=sys.stderr)
        return 1

    skill_dirs = sorted(
        path for path in SKILLS_DIR.iterdir()
        if path.is_dir() and not path.is_symlink()
    )
    if not skill_dirs:
        print("skill integrity error: no skill directories found", file=sys.stderr)
        return 1

    total_bundled_files = 0
    try:
        for skill_dir in skill_dirs:
            _contained(SKILLS_DIR, skill_dir, label=skill_dir.name)
            _line_count, bundled_files = validate_skill(skill_dir)
            total_bundled_files += bundled_files
    except (OSError, UnicodeError, SkillIntegrityError) as exc:
        print(f"skill integrity error: {exc}", file=sys.stderr)
        return 1

    print(
        f"skill integrity valid: {len(skill_dirs)} skills; "
        f"{total_bundled_files} bundled files"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
