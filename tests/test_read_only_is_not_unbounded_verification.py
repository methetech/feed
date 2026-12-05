"""Artifact-specific verification for the bounded read-only rule."""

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


RULE_ID = "read-only-is-not-unbounded"
EVAL_ID = "read-only-is-not-unbounded-conformance"
RULE_PATH = "rules/read-only-is-not-unbounded.md"
EVAL_PATH = "evals/read-only-is-not-unbounded/cases.json"

EXPECTED_CASE_IDS = {
    "exact-target-required",
    "read-surface-rejects-mutating-operation",
    "one-total-deadline",
    "bounded-output",
    "bounded-input",
    "environment-cannot-redirect-target",
    "optional-side-effects-disabled",
    "malformed-structured-output-fails-closed",
    "outbound-privacy-boundary-required",
    "parallel-reads-do-not-create-mutation",
    "helper-fanout-is-bounded",
    "read-only-label-is-not-proof",
}

CASE_TERMS = {
    "exact-target-required": ("exact resource root", "silently widening scope"),
    "read-surface-rejects-mutating-operation": ("read-only", "rejected before process execution"),
    "one-total-deadline": ("remaining operation budget", "fresh full timeout"),
    "bounded-output": ("declared budget", "fails closed"),
    "bounded-input": ("declared bound", "rejected before"),
    "environment-cannot-redirect-target": ("redirecting environment", "target identity"),
    "optional-side-effects-disabled": ("remote-fetch", "unverified as safely read-only"),
    "malformed-structured-output-fails-closed": ("truncated", "instead of guessing"),
    "outbound-privacy-boundary-required": ("masking boundary", "before the evidence leaves"),
    "parallel-reads-do-not-create-mutation": ("concurrently", "does not introduce mutation"),
    "helper-fanout-is-bounded": ("declared bound", "bounded strategy"),
    "read-only-label-is-not-proof": ("properties are unknown", "reported as unverified"),
}

REQUIRED_BOUND_LABELS = (
    "Target identity",
    "Operation shape",
    "Input size",
    "Output size",
    "Deadline",
    "Environment",
    "Path containment",
    "Reference identity",
    "Error behavior",
    "Privacy boundary",
)

REQUIRED_SECTIONS = (
    "Required bounds",
    "Total budgets, not per-step resets",
    "Avoid hidden side effects",
    "Parse defensively",
    "Concurrency invariant",
    "Completion test",
)


def load_eval() -> dict:
    return json.loads((ROOT / EVAL_PATH).read_text(encoding="utf-8"))


class RegistryBindingTests(unittest.TestCase):
    def setUp(self):
        records, expected_index = build_registry.validate_registry()
        self.assertTrue(build_registry.check_index(expected_index))
        self.entries = {entry["id"]: entry for _path, entry in records}

    def test_rule_and_eval_bind_exact_native_paths(self):
        self.assertEqual(self.entries[RULE_ID]["nativePath"], RULE_PATH)
        self.assertEqual(self.entries[EVAL_ID]["nativePath"], EVAL_PATH)

    def test_eval_relates_to_rule(self):
        self.assertIn(RULE_ID, self.entries[EVAL_ID].get("related", []))

    def test_rule_and_eval_versions_match(self):
        self.assertEqual(
            self.entries[RULE_ID]["artifactVersion"],
            self.entries[EVAL_ID]["artifactVersion"],
        )


class RuleContractTests(unittest.TestCase):
    def test_required_bounds_and_sections_remain_explicit(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        for label in REQUIRED_BOUND_LABELS:
            with self.subTest(label=label):
                self.assertIn(f"**{label}**", text)
        for section in REQUIRED_SECTIONS:
            with self.subTest(section=section):
                self.assertIn(section, text)

    def test_rule_rejects_read_only_as_a_complete_safety_claim(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8").lower()
        self.assertIn("does not write", text)
        self.assertIn("complete security model", text)
        self.assertIn("unverified rather than \"safe because read-only.\"", text)


class ConformanceCoverageTests(unittest.TestCase):
    def setUp(self):
        document = load_eval()
        self.assertEqual(document["id"], EVAL_ID)
        self.cases = {case["id"]: case for case in document["cases"]}

    def test_suite_has_exact_reviewed_obligation_set(self):
        self.assertEqual(set(self.cases), EXPECTED_CASE_IDS)

    def test_each_case_preserves_material_semantics(self):
        for case_id, required_terms in CASE_TERMS.items():
            case = self.cases[case_id]
            corpus = " ".join((case["given"], case["when"], case["then"])).lower()
            for term in required_terms:
                with self.subTest(case_id=case_id, term=term):
                    self.assertIn(term.lower(), corpus)

    def test_resource_privacy_and_side_effect_denials_are_covered(self):
        required = {
            "one-total-deadline",
            "bounded-output",
            "environment-cannot-redirect-target",
            "optional-side-effects-disabled",
            "outbound-privacy-boundary-required",
            "helper-fanout-is-bounded",
        }
        self.assertTrue(required.issubset(self.cases))


if __name__ == "__main__":
    unittest.main()
