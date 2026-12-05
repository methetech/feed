"""Check the public capability-operation candidate's registry binding and coverage.

These static checks do not execute an agent or establish provider compatibility.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = "operate-agent-capabilities"
EVAL = SKILL + "-conformance"
SKILL_PATH = f"skills/{SKILL}/SKILL.md"
EVAL_PATH = f"evals/{SKILL}/cases.json"
EXPECTED_CASES = {
    "current-catalog-is-authoritative",
    "independent-reads-use-supported-composition",
    "dependent-reads-bind-observed-identity",
    "partial-batch-is-not-complete",
    "composition-does-not-widen-effect-authority",
    "uncertain-mutation-is-not-blindly-replayed",
    "exact-receipt-controls-async-completion",
    "completion-requires-target-postcondition",
}


def load_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class OperateAgentCapabilitiesTests(unittest.TestCase):
    def test_registry_binds_candidate_and_fixture(self):
        skill = load_json(f"registry/entries/{SKILL}.json")
        suite = load_json(f"registry/entries/{EVAL}.json")
        self.assertEqual(skill["nativePath"], SKILL_PATH)
        self.assertEqual(suite["nativePath"], EVAL_PATH)
        self.assertEqual(skill["artifactVersion"], suite["artifactVersion"])
        self.assertIn(SKILL, suite["related"])
        for entry in (skill, suite):
            self.assertEqual(entry["provenance"]["type"], "original")

    def test_synthetic_obligation_coverage(self):
        fixture = load_json(EVAL_PATH)
        self.assertEqual(fixture["id"], EVAL)
        self.assertEqual(fixture["disclosureClass"], "PUBLIC-CONFORMANCE")
        ids = [case["id"] for case in fixture["cases"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(ids), EXPECTED_CASES)
        for case in fixture["cases"]:
            for field in ("given", "when", "then"):
                self.assertTrue(case[field].strip())

    def test_skill_covers_each_operating_stage(self):
        text = (ROOT / SKILL_PATH).read_text(encoding="utf-8")
        for phrase in (
            "current capabilities",
            "simplest suitable execution shape",
            "Keep the evidence small and sufficient",
            "Keep effects separate from permission and proof",
            "Reconcile asynchronous and uncertain outcomes",
            "Finish using evidence, not call counts",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
