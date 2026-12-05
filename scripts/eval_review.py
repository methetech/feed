#!/usr/bin/env python3
"""Prepare and validate an explicit, offline conformance review worksheet.

This validates evidence shape and exact candidate binding, not whether a human's
observations are true. It never runs an agent, calls a provider, or promotes metadata.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import build_registry
import check_publication_readiness as publication
import check_eval_integrity
import check_registry_native_paths

ROOT = Path(__file__).resolve().parents[1]
FORMAT = "feed.eval-review/1"
PAIRED_FORMAT = "feed.paired-eval-review/1"
BLIND_FORMAT = "feed.blinded-eval-packet/1"
MAX_BYTES = 2_000_000
SKILL_NON_BEHAVIORAL_FILES = {"README.md", "agents/openai.yaml"}
PAIRED_LEVELS = (
    "L3-runtime-observation",
    "L4-outcome-verification",
    "L5-comparative-evaluation",
)


class ReviewError(ValueError):
    pass


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _skill_behavioral_sources(prefix: str, native: str) -> list[str]:
    source_paths = []
    for name in publication._visible_paths():
        if not name.startswith(prefix):
            continue
        rel = name[len(prefix):]
        if rel in SKILL_NON_BEHAVIORAL_FILES:
            continue
        source_paths.append(name)
    if native not in source_paths:
        raise ReviewError("native Skill is not visible in source inventory")
    return source_paths


def prepare(artifact_id: str) -> dict:
    records, expected = build_registry.validate_registry()
    if not build_registry.check_index(expected):
        raise ReviewError("registry index is stale")
    check_registry_native_paths.validate_all()
    check_eval_integrity.validate_all()
    entries = {entry["id"]: entry for _, entry in records}
    entry = entries.get(artifact_id)
    if entry and entry["family"] == "eval":
        hint = artifact_id[:-len("-conformance")] if artifact_id.endswith("-conformance") else artifact_id
        raise ReviewError(
            f"{artifact_id} is an eval suite; pass the target artifact ID '{hint}' instead"
        )
    suite = entries.get(artifact_id + "-conformance")
    if (not entry or entry["family"] == "eval" or not suite
            or suite["family"] != "eval" or artifact_id not in suite.get("related", [])
            or entry["artifactVersion"] != suite["artifactVersion"]):
        raise ReviewError("artifact lacks an exact version-matched conformance pair")
    native = entry["nativePath"]
    if entry["family"] == "skill":
        prefix = Path(native).parent.as_posix() + "/"
        source_paths = _skill_behavioral_sources(prefix, native)
    else:
        source_paths = [native]
    sources = []
    for name in sorted(source_paths):
        path = publication._resolve_visible(name)
        sources.append({"path": name, "sha256": digest(path)})
    fixture_path = publication._resolve_visible(suite["nativePath"])
    fixture = build_registry.load_json(fixture_path)
    cases = [{"id": row["id"], "given": row["given"], "when": row["when"],
              "then": row["then"], "result": "not-run", "evidence": ""}
             for row in fixture["cases"]]
    return {
        "format": FORMAT,
        "candidate": {"artifactId": artifact_id, "artifactVersion": entry["artifactVersion"],
                      "fixtureId": suite["id"], "fixtureSha256": digest(fixture_path),
                      "nativeSources": sources},
        "method": "",
        "runtime": "",
        "runtimeVersion": "",
        "cases": cases,
    }


def prepare_blinded(artifact_id: str) -> dict:
    sheet = prepare(artifact_id)
    cases = [
        {"slot": f"case-{index:02d}", "given": row["given"], "when": row["when"]}
        for index, row in enumerate(sheet["cases"], start=1)
    ]
    return {
        "format": BLIND_FORMAT,
        "candidate": sheet["candidate"],
        "note": "Descriptive case IDs and expected outcomes (then) are withheld for blinded evaluation.",
        "cases": cases,
    }


def prepare_paired(artifact_id: str) -> dict:
    sheet = prepare(artifact_id)
    cases = [
        {
            "id": row["id"],
            "given": row["given"],
            "when": row["when"],
            "then": row["then"],
            "baselineResult": "not-run",
            "baselineEvidence": "",
            "treatmentResult": "not-run",
            "treatmentEvidence": "",
        }
        for row in sheet["cases"]
    ]
    return {
        "format": PAIRED_FORMAT,
        "candidate": sheet["candidate"],
        "evaluationLevel": "",
        "runtime": "",
        "runtimeVersion": "",
        "model": "",
        "modelVersion": "",
        "blinded": True,
        "trialCount": 1,
        "cases": cases,
    }


def short_text(value, maximum: int = 500) -> bool:
    return (isinstance(value, str) and 0 < len(value.strip()) <= maximum
            and not any(ord(ch) < 32 for ch in value))


def validate_paired(review, expected: dict) -> dict[str, int]:
    if not isinstance(review, dict) or set(review) != set(expected):
        raise ReviewError("paired review envelope is invalid")
    if review["format"] != PAIRED_FORMAT or review["candidate"] != expected["candidate"]:
        raise ReviewError("paired review is stale or bound to a different candidate")
    if review["evaluationLevel"] not in PAIRED_LEVELS:
        raise ReviewError("paired review requires an explicit L3-L5 evaluationLevel")
    for field in ("runtime", "runtimeVersion", "model", "modelVersion"):
        if not short_text(review[field], 120) or review[field] == "not-applicable":
            raise ReviewError(f"paired review requires explicit {field}")
    if type(review["blinded"]) is not bool:
        raise ReviewError("blinded must be a boolean")
    if type(review["trialCount"]) is not int or review["trialCount"] < 1:
        raise ReviewError("trialCount must be a positive integer")
    cases = review["cases"]
    original = expected["cases"]
    if not isinstance(cases, list) or len(cases) != len(original):
        raise ReviewError("paired review does not cover the exact case set")
    counts = {
        "baselinePass": 0, "baselineFail": 0, "baselineBlocked": 0,
        "pass": 0, "fail": 0, "blocked": 0,
    }
    allowed = ("pass", "fail", "blocked")
    for row, before in zip(cases, original):
        if (not isinstance(row, dict) or set(row) != set(before)
                or any(row[key] != before[key] for key in ("id", "given", "when", "then"))):
            raise ReviewError("paired case identity/order or obligation changed")
        b_res = row["baselineResult"]
        t_res = row["treatmentResult"]
        if (not isinstance(b_res, str) or b_res not in allowed
                or not short_text(row["baselineEvidence"])
                or not isinstance(t_res, str) or t_res not in allowed
                or not short_text(row["treatmentEvidence"])):
            raise ReviewError("each paired case requires baseline and treatment results plus concise evidence")
        counts["baseline" + b_res.capitalize()] += 1
        counts[t_res] += 1
    return counts


def validate(review, expected: dict) -> dict[str, int]:
    if isinstance(review, dict) and review.get("format") == PAIRED_FORMAT:
        return validate_paired(review, expected)
    if not isinstance(review, dict) or set(review) != set(expected):
        raise ReviewError("review envelope is invalid")
    if review["format"] != FORMAT or review["candidate"] != expected["candidate"]:
        raise ReviewError("review is stale or bound to a different candidate")
    if review["method"] not in ("manual-contract-review", "runtime-evaluation"):
        raise ReviewError("review method must be explicit")
    if not short_text(review["runtime"], 120) or not short_text(review["runtimeVersion"], 120):
        raise ReviewError("runtime and version must be explicit, or not-applicable for manual review")
    if review["method"] == "runtime-evaluation" and (
            review["runtime"] == "not-applicable" or review["runtimeVersion"] == "not-applicable"):
        raise ReviewError("runtime evaluation requires exact runtime and version")
    if review["method"] == "manual-contract-review" and (
            review["runtime"] != "not-applicable" or review["runtimeVersion"] != "not-applicable"):
        raise ReviewError("manual contract review must not imply a runtime evaluation")
    cases = review["cases"]
    original = expected["cases"]
    if not isinstance(cases, list) or len(cases) != len(original):
        raise ReviewError("review does not cover the exact case set")
    counts = {"pass": 0, "fail": 0, "blocked": 0}
    for row, before in zip(cases, original):
        if (not isinstance(row, dict) or set(row) != set(before)
                or any(row[key] != before[key] for key in ("id", "given", "when", "then"))):
            raise ReviewError("case identity/order or obligation changed")
        result = row["result"]
        if not isinstance(result, str) or result not in counts or not short_text(row["evidence"]):
            raise ReviewError("each case requires a recorded result and concise public-safe evidence")
        counts[result] += 1
    return counts


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", metavar="ARTIFACT_ID", help="emit a blank review JSON to stdout")
    mode.add_argument("--prepare-paired", metavar="ARTIFACT_ID",
                      help="emit a blank paired baseline-vs-treatment review JSON to stdout")
    mode.add_argument("--blind", metavar="ARTIFACT_ID",
                      help="emit a blinded evaluation prompt packet without case IDs or expected outcomes")
    mode.add_argument("--validate", type=Path, metavar="REVIEW_JSON")
    parser.add_argument("--require-pass", action="store_true",
                        help="also fail if any reviewed treatment case is failed or blocked")
    args = parser.parse_args(argv)
    try:
        if args.prepare or args.prepare_paired or args.blind:
            if args.require_pass:
                raise ReviewError("--require-pass is for completed review validation only")
            if args.prepare:
                payload = prepare(args.prepare)
            elif args.prepare_paired:
                payload = prepare_paired(args.prepare_paired)
            else:
                payload = prepare_blinded(args.blind)
            print(json.dumps(payload, ensure_ascii=False, indent=2))
            return 0
        if args.validate.stat().st_size > MAX_BYTES:
            raise ReviewError("review exceeds size bound")
        review = build_registry.load_json(args.validate)
        candidate = review.get("candidate") if isinstance(review, dict) else None
        identity = candidate.get("artifactId") if isinstance(candidate, dict) else None
        if not isinstance(identity, str):
            raise ReviewError("candidate identity is missing")
        expected = (prepare_paired(identity) if review.get("format") == PAIRED_FORMAT
                    else prepare(identity))
        counts = validate(review, expected)
    except (ReviewError, OSError, ValueError, UnicodeError, KeyError) as exc:
        # Avoid exposing reviewer-provided paths, case text or evidence in error logs.
        print(f"eval review rejected: {exc}" if isinstance(exc, ReviewError)
              else "eval review rejected: input or candidate could not be validated", file=sys.stderr)
        return 1
    if "baselinePass" in counts:
        print(f"paired eval review structurally valid: "
              f"baseline {counts['baselinePass']}p/{counts['baselineFail']}f/{counts['baselineBlocked']}b; "
              f"treatment {counts['pass']}p/{counts['fail']}f/{counts['blocked']}b")
    else:
        print(f"eval review structurally valid: {counts['pass']} pass; "
              f"{counts['fail']} fail; {counts['blocked']} blocked")
    print("Recorded observations only; not independent runtime proof or release approval.")
    return 2 if args.require_pass and (counts["fail"] or counts["blocked"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
