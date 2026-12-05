"""Check binding and obligation coverage of the two new public Skill candidates.

Static fixture checks do not establish agent behavior or runtime compatibility.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_CASES = {
    "git-diff-patcher": [
        "exact-selected-workspace",
        "disconnected-connector-does-not-imply-fallback",
        "current-descriptors-override-memory",
        "preflight-is-not-apply",
        "dirty-work-is-preserved",
        "partial-apply-remains-partial",
        "uncertain-patch-reconciles-before-retry",
        "checks-are-distinct-from-file-effects",
        "publication-requires-separate-intent"
    ],
    "review-code-changes": [
        "review-only-does-not-mutate",
        "findings-need-a-real-trigger",
        "review-checks-contract-and-callers",
        "negative-paths-are-checked",
        "unrelated-green-test-is-not-proof",
        "prioritize-consequence-over-style",
        "review-does-not-expose-unrelated-data",
        "no-findings-preserves-review-scope"
    ]
}
SKILL_OBLIGATIONS = {
    "git-diff-patcher": (
        "Establish the workspace",
        "Discover only what the task needs",
        "Prepare a change the user can review",
        "Follow the actual result",
        "Report proof at the right scope",
    ),
    "review-code-changes": (
        "Define the review target",
        "Inspect behavior, not just changed lines",
        "Verify proportionately",
        "Write actionable findings",
        "Close the review",
    ),
}


def read_json(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


class InitialOperatingSkillsCandidateTests(unittest.TestCase):
    def test_exact_artifact_and_fixture_binding(self):
        for skill in EXPECTED_CASES:
            with self.subTest(skill=skill):
                eval_id = f"{skill}-conformance"
                entry = read_json(f"registry/entries/{skill}.json")
                suite = read_json(f"registry/entries/{eval_id}.json")
                self.assertEqual(entry["nativePath"], f"skills/{skill}/SKILL.md")
                self.assertEqual(suite["nativePath"], f"evals/{skill}/cases.json")
                self.assertEqual(entry["artifactVersion"], suite["artifactVersion"])
                self.assertIn(skill, suite["related"])
                self.assertEqual(suite["disclosureClass"], "PUBLIC-CONFORMANCE")
                for item in (entry, suite):
                    self.assertEqual(item["provenance"]["type"], "original")

    def test_reviewed_synthetic_cases_are_present_and_unique(self):
        for skill, expected in EXPECTED_CASES.items():
            with self.subTest(skill=skill):
                fixture = read_json(f"evals/{skill}/cases.json")
                self.assertEqual(fixture["id"], f"{skill}-conformance")
                actual = [case["id"] for case in fixture["cases"]]
                self.assertEqual(len(actual), len(set(actual)))
                self.assertEqual(set(actual), set(expected))
                for case in fixture["cases"]:
                    for field in ("given", "when", "then"):
                        self.assertTrue(case[field].strip())

    def test_declared_operating_stages_are_present(self):
        for skill, stages in SKILL_OBLIGATIONS.items():
            text = (ROOT / f"skills/{skill}/SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f"name: {skill}", text)
            for stage in stages:
                with self.subTest(skill=skill, stage=stage):
                    self.assertIn(stage, text)


if __name__ == "__main__":
    unittest.main()
