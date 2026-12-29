#!/usr/bin/env python3
"""Verify Feed v1.0.0 full 146-artifact stable release catalog invariants."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_feed_catalog  # noqa: E402
import build_registry  # noqa: E402
import check_eval_integrity  # noqa: E402


class FeedV1CatalogReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records, expected_index = build_registry.validate_registry()
        if not build_registry.check_index(expected_index):
            raise AssertionError("registry/index.json is stale")
        cls.entries = {entry["id"]: entry for _, entry in cls.records}
        cls.catalog = build_feed_catalog.build_catalog()

    def test_all_146_artifacts_are_v1_stable_passing_and_released(self):
        self.assertEqual(len(self.entries), 146)
        self.assertEqual(self.catalog["artifactCount"], 146)
        self.assertEqual(len(self.catalog["artifacts"]), 146)

        for artifact_id, entry in self.entries.items():
            with self.subTest(artifact=artifact_id):
                self.assertEqual(entry["artifactVersion"], "1.0.0")
                self.assertEqual(entry["maturity"], "stable")
                self.assertTrue(entry["releaseEligible"])
                self.assertEqual(entry["license"], {"status": "approved", "identifier": "MIT"})
                self.assertEqual(entry["verification"]["status"], "passing")
                self.assertTrue(entry["verification"]["evidence"])

    def test_every_non_eval_artifact_has_exact_v1_conformance_pair(self):
        non_evals = [e for e in self.entries.values() if e["family"] != "eval"]
        evals = [e for e in self.entries.values() if e["family"] == "eval"]
        self.assertEqual(len(non_evals), 73)
        self.assertEqual(len(evals), 73)
        for entry in non_evals:
            eval_id = f"{entry['id']}-conformance"
            with self.subTest(artifact=entry["id"]):
                self.assertIn(eval_id, self.entries)
                suite = self.entries[eval_id]
                self.assertEqual(suite["artifactVersion"], "1.0.0")
                self.assertEqual(suite["maturity"], "stable")
                self.assertTrue(suite["releaseEligible"])
                self.assertEqual(suite["verification"]["status"], "passing")
                self.assertIn(entry["id"], suite.get("related", []))
                case_count = check_eval_integrity.validate_eval(suite)
                self.assertGreaterEqual(case_count, 5)


if __name__ == "__main__":
    unittest.main()
