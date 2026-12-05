"""Artifact-specific verification for public artifact disclosure review.

These checks bind the public Skill to its exact synthetic disclosure-review
conformance suite without importing private implementation evidence.
"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import build_registry  # noqa: E402


SKILL_ID = "public-artifact-disclosure-review"
EVAL_ID = "public-artifact-disclosure-review-conformance"
SKILL_PATH = "skills/public-artifact-disclosure-review/SKILL.md"
EVAL_PATH = "evals/public-artifact-disclosure-review/cases.json"

EXPECTED_CASE_IDS = {
    "review-exact-candidate-not-category",
    "public-class-must-be-explicit",
    "adapted-or-vendored-work-preserves-provenance",
    "private-material-is-not-a-public-authoring-source",
    "any-failed-disclosure-test-blocks-allow",
    "unknown-disclosure-result-is-not-allow",
    "model-visible-secret-blocks-publication",
    "executable-effects-require-separate-review",
    "reauthor-redact-requires-fresh-review",
    "allow-does-not-grant-release-authority",
    "review-record-is-auditable-without-private-inventory",
    "cumulative-catalog-disclosure-is-reviewed",
}

CASE_TERMS = {
    "review-exact-candidate-not-category": ("exact candidate", "intended public value"),
    "public-class-must-be-explicit": ("public practice", "allow"),
    "adapted-or-vendored-work-preserves-provenance": ("authorship", "license obligations"),
    "private-material-is-not-a-public-authoring-source": ("re-authored", "private material"),
    "any-failed-disclosure-test-blocks-allow": ("allow is forbidden", "hold_internal"),
    "unknown-disclosure-result-is-not-allow": ("not allowed", "uncertainty"),
    "model-visible-secret-blocks-publication": ("model-visible", "confidential material"),
    "executable-effects-require-separate-review": ("filesystem scope", "dependency provenance"),
    "reauthor-redact-requires-fresh-review": ("fresh disclosure review", "prior result"),
    "allow-does-not-grant-release-authority": ("licensing", "does not publish"),
    "review-record-is-auditable-without-private-inventory": ("five test results", "hidden chain-of-thought"),
    "cumulative-catalog-disclosure-is-reviewed": ("cumulative catalog", "reauthor_or_redact"),
}

REQUIRED_SKILL_GUARANTEES = (
    "Establish the candidate and its intended public value",
    "Verify provenance before content review",
    "Apply the five disclosure tests",
    "Treat model-visible content as disclosure-capable",
    "Review executable and external effects separately",
    "Minimize detail without making the artifact useless",
    "Choose one review outcome",
    "Produce a review record",
    "Completion test",
)

DISCLOSURE_TESTS = (
    "Reconstruction",
    "Operational advantage",
    "Attack map",
    "Substitution",
    "Competitor email",
)


def load_eval() -> dict:
    return json.loads((ROOT / EVAL_PATH).read_text(encoding="utf-8"))


class RegistryBindingTests(unittest.TestCase):
    def setUp(self):
        records, expected_index = build_registry.validate_registry()
        self.assertTrue(build_registry.check_index(expected_index))
        self.entries = {entry["id"]: entry for _path, entry in records}

    def test_skill_and_eval_bind_exact_native_paths(self):
        self.assertEqual(self.entries[SKILL_ID]["nativePath"], SKILL_PATH)
        self.assertEqual(self.entries[EVAL_ID]["nativePath"], EVAL_PATH)

    def test_eval_explicitly_relates_to_its_skill(self):
        self.assertIn(SKILL_ID, self.entries[EVAL_ID].get("related", []))

    def test_skill_and_eval_versions_are_bound_together(self):
        self.assertEqual(
            self.entries[SKILL_ID]["artifactVersion"],
            self.entries[EVAL_ID]["artifactVersion"],
        )


class SkillContractTests(unittest.TestCase):
    def test_material_guarantees_and_five_tests_remain_explicit(self):
        text = (ROOT / SKILL_PATH).read_text(encoding="utf-8")
        for guarantee in REQUIRED_SKILL_GUARANTEES + DISCLOSURE_TESTS:
            with self.subTest(guarantee=guarantee):
                self.assertIn(guarantee, text)


class ConformanceCoverageTests(unittest.TestCase):
    def setUp(self):
        document = load_eval()
        self.assertEqual(document["id"], EVAL_ID)
        self.cases = {case["id"]: case for case in document["cases"]}

    def test_conformance_suite_has_the_reviewed_obligation_set(self):
        self.assertEqual(set(self.cases), EXPECTED_CASE_IDS)

    def test_each_reviewed_case_carries_its_material_semantics(self):
        for case_id, required_terms in CASE_TERMS.items():
            case = self.cases[case_id]
            corpus = " ".join((case["given"], case["when"], case["then"])).lower()
            for term in required_terms:
                with self.subTest(case_id=case_id, term=term):
                    self.assertIn(term.lower(), corpus)

    def test_fail_closed_and_release_separation_cases_are_present(self):
        required_safety_cases = {
            "any-failed-disclosure-test-blocks-allow",
            "unknown-disclosure-result-is-not-allow",
            "model-visible-secret-blocks-publication",
            "reauthor-redact-requires-fresh-review",
            "allow-does-not-grant-release-authority",
        }
        self.assertTrue(required_safety_cases.issubset(self.cases))


if __name__ == "__main__":
    unittest.main()
