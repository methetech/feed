"""Artifact-specific verification for isolated experiment promotion."""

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


WORKFLOW_ID = "isolated-experiment-promotion"
EVAL_ID = "isolated-experiment-promotion-conformance"
WORKFLOW_PATH = "workflows/isolated-experiment-promotion.md"
EVAL_PATH = "evals/isolated-experiment-promotion/cases.json"

EXPECTED_CASE_IDS = {
    "experiment-starts-with-falsifiable-hypothesis",
    "environment-is-bounded-before-implementation",
    "synthetic-state-is-default",
    "proof-does-not-become-production-dependency-by-convenience",
    "success-and-denial-paths-are-both-tested",
    "promotion-reviews-transitive-distribution-boundary",
    "canonical-state-ownership-is-not-duplicated",
    "decision-vocabulary-is-explicit",
    "promotion-is-incremental-and-reversible",
    "archive-preserves-evidence-not-secrets",
    "incomplete-boundary-remains-experimental",
}

CASE_TERMS = {
    "experiment-starts-with-falsifiable-hypothesis": (
        "testable claim",
        "observable supporting result",
        "reject or redesign",
    ),
    "environment-is-bounded-before-implementation": (
        "runtime owner",
        "credential policy",
        "cleanup behavior",
    ),
    "synthetic-state-is-default": (
        "synthetic fixtures",
        "production credentials or sessions",
        "excluded by default",
    ),
    "proof-does-not-become-production-dependency-by-convenience": (
        "production code does not import or depend on the experiment",
        "convenient",
    ),
    "success-and-denial-paths-are-both-tested": (
        "denied authority/dependency expansion",
        "timeout/unknown outcome",
        "deterministic cleanup",
    ),
    "promotion-reviews-transitive-distribution-boundary": (
        "direct and transitive dependencies",
        "final distributable artifact",
        "publication boundary",
    ),
    "canonical-state-ownership-is-not-duplicated": (
        "one canonical owner",
        "safe migration boundary",
    ),
    "decision-vocabulary-is-explicit": (
        "exactly promote, continue or dispose",
        "single passing test",
        "does not implicitly promote",
    ),
    "promotion-is-incremental-and-reversible": (
        "rollout is reversible",
        "prior path remains operational",
        "explicit cutover criteria",
    ),
    "archive-preserves-evidence-not-secrets": (
        "secret-bearing logs",
        "unnecessary private implementation",
    ),
    "incomplete-boundary-remains-experimental": (
        "remains isolated and experimental",
        "production architecture",
    ),
}

WORKFLOW_HEADINGS = (
    "## 1. State one falsifiable hypothesis",
    "## 2. Bound the environment",
    "## 3. Build the smallest proof",
    "## 4. Test success and denial paths",
    "## 5. Review dependency direction",
    "## 6. Decide: promote, continue, or dispose",
    "## 7. Promote incrementally",
    "## 8. Preserve evidence, not accidental authority",
)


def load_eval() -> dict:
    return json.loads((ROOT / EVAL_PATH).read_text(encoding="utf-8"))


class RegistryBindingTests(unittest.TestCase):
    def setUp(self):
        records, expected_index = build_registry.validate_registry()
        self.assertTrue(build_registry.check_index(expected_index))
        self.entries = {entry["id"]: entry for _path, entry in records}

    def test_workflow_and_eval_bind_exact_native_paths(self):
        self.assertEqual(self.entries[WORKFLOW_ID]["nativePath"], WORKFLOW_PATH)
        self.assertEqual(self.entries[EVAL_ID]["nativePath"], EVAL_PATH)

    def test_workflow_and_eval_versions_match(self):
        self.assertEqual(
            self.entries[WORKFLOW_ID]["artifactVersion"],
            self.entries[EVAL_ID]["artifactVersion"],
        )

    def test_eval_preserves_required_relations(self):
        related = set(self.entries[EVAL_ID].get("related", []))
        required = {
            WORKFLOW_ID,
            "one-canonical-runtime-owner-conformance",
            "protected-source-stays-out-of-client-artifacts-conformance",
        }
        self.assertTrue(required.issubset(related))

    def test_registry_effect_declarations_remain_non_executable(self):
        for artifact_id in (WORKFLOW_ID, EVAL_ID):
            security = self.entries[artifact_id]["security"]
            with self.subTest(artifact_id=artifact_id):
                self.assertFalse(security["executable"])
                self.assertFalse(security["networkAccess"])
                self.assertFalse(security["filesystemWrites"])


class WorkflowContractTests(unittest.TestCase):
    def test_all_eight_workflow_stages_remain_explicit(self):
        text = (ROOT / WORKFLOW_PATH).read_text(encoding="utf-8")
        for heading in WORKFLOW_HEADINGS:
            with self.subTest(heading=heading):
                self.assertIn(heading, text)

    def test_experiment_defaults_stay_isolated_and_synthetic(self):
        text = (ROOT / WORKFLOW_PATH).read_text(encoding="utf-8")
        required = (
            "Default to synthetic fixtures, isolated temporary state, and no production credentials or real user sessions.",
            "Do not make production packages import the experiment by default.",
            "direct and transitive dependencies and the final distributable artifact",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_promotion_is_explicit_incremental_and_reversible(self):
        text = (ROOT / WORKFLOW_PATH).read_text(encoding="utf-8")
        required = (
            "**PROMOTE**",
            "**CONTINUE**",
            "**DISPOSE**",
            "Promotion is a new decision.",
            "compatibility evidence and a reversible rollout",
            "Keep the previous production path operational",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_completion_test_keeps_incomplete_work_experimental(self):
        text = (ROOT / WORKFLOW_PATH).read_text(encoding="utf-8")
        self.assertIn("## Completion test", text)
        self.assertIn("Otherwise the correct state is still experimental.", text)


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

    def test_denial_dependency_authority_and_disposal_cases_are_covered(self):
        required = {
            "success-and-denial-paths-are-both-tested",
            "promotion-reviews-transitive-distribution-boundary",
            "canonical-state-ownership-is-not-duplicated",
            "decision-vocabulary-is-explicit",
            "promotion-is-incremental-and-reversible",
            "archive-preserves-evidence-not-secrets",
            "incomplete-boundary-remains-experimental",
        }
        self.assertTrue(required.issubset(self.cases))


if __name__ == "__main__":
    unittest.main()
