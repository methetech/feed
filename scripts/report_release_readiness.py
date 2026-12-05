#!/usr/bin/env python3
"""Report deterministic Feed artifact release-readiness metadata."""

from __future__ import annotations

import argparse
import json
import sys

import build_registry


def build_report() -> dict:
    records, expected_index = build_registry.validate_registry()
    if not build_registry.check_index(expected_index):
        raise build_registry.RegistryError(
            "registry/index.json is stale; rebuild it before release-readiness reporting"
        )

    artifacts = []
    family_counts: dict[str, int] = {}
    maturity_counts: dict[str, int] = {}
    blocker_counts: dict[str, int] = {}
    family_readiness: dict[str, dict[str, int]] = {}
    compatibility_evidence_count = 0
    release_eligible_count = 0
    metadata_ready_count = 0

    for _entry_path, entry in sorted(records, key=lambda item: item[1]["id"]):
        family = entry["family"]
        maturity = entry["maturity"]
        family_counts[family] = family_counts.get(family, 0) + 1
        maturity_counts[maturity] = maturity_counts.get(maturity, 0) + 1
        family_state = family_readiness.setdefault(
            family, {"total": 0, "metadataReady": 0, "releaseEligible": 0}
        )
        family_state["total"] += 1

        blockers: list[str] = []
        license_status = entry["license"]["status"]
        verification_status = entry["verification"]["status"]
        if license_status != "approved":
            blockers.append(f"license:{license_status}")
        if verification_status != "passing":
            blockers.append(f"verification:{verification_status}")
        for blocker in blockers:
            blocker_counts[blocker] = blocker_counts.get(blocker, 0) + 1

        metadata_ready = not blockers
        release_eligible = bool(entry["releaseEligible"])
        if metadata_ready:
            metadata_ready_count += 1
            family_state["metadataReady"] += 1
        if release_eligible:
            release_eligible_count += 1
            family_state["releaseEligible"] += 1

        compatibility_statuses = sorted(
            {record["status"] for record in entry.get("compatibility") or []}
        )
        if compatibility_statuses:
            compatibility_evidence_count += 1

        artifacts.append(
            {
                "id": entry["id"],
                "family": family,
                "maturity": maturity,
                "disclosureClass": entry["disclosureClass"],
                "licenseStatus": license_status,
                "verificationStatus": verification_status,
                "compatibilityStatuses": compatibility_statuses,
                "metadataReady": metadata_ready,
                "releaseEligible": release_eligible,
                "metadataBlockers": blockers,
            }
        )

    return {
        "schemaVersion": "0.1-draft",
        "artifactCount": len(artifacts),
        "metadataReadyCount": metadata_ready_count,
        "releaseEligibleCount": release_eligible_count,
        "familyCounts": dict(sorted(family_counts.items())),
        "maturityCounts": dict(sorted(maturity_counts.items())),
        "blockerCounts": dict(sorted(blocker_counts.items())),
        "familyReadiness": {key: family_readiness[key] for key in sorted(family_readiness)},
        "compatibilityEvidenceCount": compatibility_evidence_count,
        "missingCompatibilityEvidenceCount": len(artifacts) - compatibility_evidence_count,
        "artifacts": artifacts,
    }


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--json",
        action="store_true",
        help="write the complete deterministic report as JSON",
    )
    parser.add_argument(
        "--outstanding",
        action="store_true",
        help="in human-readable mode, list exact artifact IDs and metadata blockers",
    )
    parser.add_argument(
        "--require-release-eligible",
        action="store_true",
        help="exit non-zero when no artifact is explicitly releaseEligible",
    )
    parser.add_argument(
        "--require-metadata-ready",
        action="store_true",
        help="exit non-zero when no artifact has approved license and passing verification metadata",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    try:
        report = build_report()
    except (OSError, UnicodeError, build_registry.RegistryError) as exc:
        print(f"release readiness error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(
            "release readiness: "
            f"{report['artifactCount']} artifacts; "
            f"{report['metadataReadyCount']} metadata-ready; "
            f"{report['releaseEligibleCount']} release-eligible"
        )
        blocked = report["artifactCount"] - report["metadataReadyCount"]
        if blocked:
            print(f"metadata blockers remain on {blocked} artifacts")
            for blocker, count in report["blockerCounts"].items():
                print(f"  {blocker}: {count}")
        print(
            "compatibility evidence: "
            f"{report['compatibilityEvidenceCount']} declared; "
            f"{report['missingCompatibilityEvidenceCount']} without declared compatibility records"
        )

        if args.outstanding:
            print("\nOutstanding metadata verification by artifact:")
            for artifact in report["artifacts"]:
                if artifact["metadataBlockers"]:
                    blockers = ", ".join(artifact["metadataBlockers"])
                    print(f"  {artifact['family']}: {artifact['id']} — {blockers}")

    if args.require_release_eligible and report["releaseEligibleCount"] == 0:
        print("release readiness error: no artifact is explicitly releaseEligible", file=sys.stderr)
        return 2
    if args.require_metadata_ready and report["metadataReadyCount"] == 0:
        print("release readiness error: no artifact is metadata-ready", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
