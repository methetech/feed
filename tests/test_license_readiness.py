"""Test license metadata and visibility/release gate separation."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_registry
import check_license_readiness as licensing
import check_release_candidate as candidate


class LicenseReadinessTests(unittest.TestCase):
    def test_original_approved_mit(self):
        licensing.validate_entry({
            "id": "synthetic-example",
            "provenance": {"type": "original"},
            "license": {"status": "approved", "identifier": "MIT"},
        })

    def test_pending_or_wrong_identifier_fails(self):
        for license_record in (
            {"status": "pending"},
            {"status": "approved"},
            {"status": "approved", "identifier": "Apache-2.0"},
        ):
            with self.subTest(license_record=license_record):
                with self.assertRaises(licensing.LicenseReadinessError):
                    licensing.validate_entry({
                        "id": "synthetic-example",
                        "provenance": {"type": "original"},
                        "license": license_record,
                    })

    def test_adapted_material_cannot_be_relicensed_automatically(self):
        with self.assertRaises(licensing.LicenseReadinessError):
            licensing.validate_entry({
                "id": "synthetic-example",
                "provenance": {"type": "adapted"},
                "license": {"status": "approved", "identifier": "MIT"},
            })

    def test_actual_inventory_and_bundle_notices(self):
        records, _ = build_registry.validate_registry()
        expected = sum(entry["family"] == "skill" for _, entry in records)
        self.assertGreater(expected, 0)
        self.assertEqual(licensing.validate_notice(ROOT, records), expected)

    def test_source_visibility_does_not_require_catalog_release(self):
        self.assertTrue(candidate.parse_args(["--public-repo"]).public_repo)
        self.assertFalse(candidate.parse_args(["--public-repo"]).release)
        self.assertNotIn("release eligibility", {gate.name for gate in candidate._public_repo_gates()})
        self.assertIn("release eligibility", {gate.name for gate in candidate._release_only_gates()})


if __name__ == "__main__":
    unittest.main()
