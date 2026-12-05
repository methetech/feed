#!/usr/bin/env python3
"""Require canonical, linked, MIT-licensed documentation for every Feed artifact."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = ("skills", "prompts", "rules", "agents", "workflows", "evals",
            "hooks", "policies", "profiles", "connections", "packs")
LINK = re.compile(r"!?\[[^\]]+\]\(([^)]+)\)")


class ReadmeError(ValueError):
    pass


def guide_path(entry: dict) -> Path:
    native = Path(entry["nativePath"])
    return native.parent / ("README.md" if entry["family"] == "skill"
                            else entry["id"] + ".README.md")


def check_guide(root: Path, name: Path, required_target: Path | None = None, entry: dict | None = None) -> str:
    path = root / name
    if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
        raise ReadmeError(f"{name}: missing guide or invalid location")
    text = path.read_text(encoding="utf-8")
    if not re.match(r"# [^\n]+\n", text):
        raise ReadmeError(f"{name}: missing title")
    howto = re.search(r"(?ms)^## How to use\s*\n(.*?)(?=^## |\Z)", text)
    faq = re.search(r"(?ms)^## FAQ\s*\n(.*?)(?=^## |\Z)", text)
    if not howto or len(howto.group(1).strip()) < 40 or not faq:
        raise ReadmeError(f"{name}: missing substantive usage or FAQ")
    questions = re.findall(r"(?ms)^### [^\n]+\n(.*?)(?=^### |\Z)", faq.group(1))
    if len(questions) < 3 or any(len(q.strip()) < 20 for q in questions):
        raise ReadmeError(f"{name}: each of at least three FAQ questions needs an answer")
    targets = set()
    for match in LINK.finditer(text):
        raw = match.group(1).strip()
        uri = urlsplit(raw)
        if uri.scheme or uri.netloc or not uri.path:
            continue
        target = (path.parent / unquote(uri.path)).resolve()
        if not target.is_relative_to(root.resolve()) or not target.exists():
            raise ReadmeError(f"{name}: invalid local link {raw}")
        targets.add(target)
    if (root / "LICENSE").resolve() not in targets or "MIT" not in text:
        raise ReadmeError(f"{name}: missing MIT license link")
    if required_target is not None and (root / required_target).resolve() not in targets:
        raise ReadmeError(f"{name}: missing native artifact link")
    if entry is not None:
        v_status = (entry.get("verification") or {}).get("status")
        if v_status == "partial" and re.search(
            r"records\s+`?passing`?\s+verification|\*\*Verification:\*\*\s*`?passing`?",
            text,
            re.I,
        ):
            raise ReadmeError(f"{name}: claims passing verification while registry status is partial")
        if v_status == "passing" and re.search(
            r"records\s+`?partial`?\s+verification|\*\*Verification:\*\*\s*`?partial`?",
            text,
            re.I,
        ):
            raise ReadmeError(f"{name}: claims partial verification while registry status is passing")
        if entry.get("family") != "eval":
            if not re.search(r"\*\*When not to use:\*\*", text):
                raise ReadmeError(f"{name}: missing '**When not to use:**' boundary")
            if not re.search(r"(?m)^## Trust summary\s*$", text):
                raise ReadmeError(f"{name}: missing '## Trust summary' section")
            if not re.search(r"(?m)^## Known limitations\s*$", text):
                raise ReadmeError(f"{name}: missing '## Known limitations' section")
        else:
            if "eval_review.py --blind" not in howto.group(1):
                raise ReadmeError(f"{name}: eval guide missing 'eval_review.py --blind' command in How to use")
    return text


def validate_all(root: Path = ROOT) -> int:
    check_guide(root, Path("README.md"))
    family_text = {family: check_guide(root, Path(family) / "README.md")
                   for family in FAMILIES}
    expected = set()
    for sidecar in sorted((root / "registry" / "entries").glob("*.json")):
        entry = json.loads(sidecar.read_text(encoding="utf-8"))
        native = Path(entry["nativePath"])
        if not native.parts or native.parts[0] not in FAMILIES or native.is_absolute() or ".." in native.parts:
            raise ReadmeError(f"{sidecar.name}: invalid native path")
        name = guide_path(entry)
        check_guide(root, name, native, entry=entry)
        expected.add(name)
        family = native.parts[0]
        family_targets = {(root / family / unquote(urlsplit(m.group(1)).path)).resolve()
                          for m in LINK.finditer(family_text[family])
                          if not urlsplit(m.group(1)).scheme and not urlsplit(m.group(1)).netloc}
        if (root / name).resolve() not in family_targets:
            raise ReadmeError(f"{name}: not linked from family guide")
    actual = set()
    for family in FAMILIES:
        for path in (root / family).rglob("*"):
            if path.is_file() and (path.name.endswith(".README.md") or
                                   path.name == "README.md" and path.parent != root / family):
                actual.add(path.relative_to(root))
    if actual != expected:
        raise ReadmeError(f"guide inventory mismatch: missing={sorted(map(str, expected - actual))}; unexpected={sorted(map(str, actual - expected))}")
    return len(expected)


def main() -> int:
    try:
        count = validate_all()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"README integrity error: {exc}", file=sys.stderr)
        return 1
    print(f"README integrity valid: landing, {len(FAMILIES)} family guides, {count} artifact guides")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
