"""Artifact-specific verification for the protected-source distribution boundary."""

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


RULE_ID = "protected-source-stays-out-of-client-artifacts"
EVAL_ID = "protected-source-stays-out-of-client-artifacts-conformance"
RULE_PATH = "rules/protected-source-stays-out-of-client-artifacts.md"
EVAL_PATH = "evals/protected-source-stays-out-of-client-artifacts/cases.json"

EXPECTED_CASE_IDS = {
    "public-contract-only-passes",
    "protected-source-tree-fails",
    "compiled-protected-copy-fails",
    "broad-package-collection-fails",
    "transitive-private-dependency-fails",
    "generated-private-resource-fails",
    "archive-traversal-is-rejected",
    "missing-final-artifact-is-unverified",
    "known-signature-absence-is-not-certification",
}

CASE_TERMS = {
    "public-contract-only-passes": (
        "intended client shell",
        "allowlisted public contract package",
        "subject to the remaining release checks",
    ),
    "protected-source-tree-fails": (
        "classified as protected implementation source",
        "release is blocked",
    ),
    "compiled-protected-copy-fails": (
        "compiled or bytecode form",
        "source-language absence",
    ),
    "broad-package-collection-fails": (
        "entire application namespace",
        "explicitly allowlisted",
        "transitively enter the artifact",
    ),
    "transitive-private-dependency-fails": (
        "depends transitively on protected implementation",
        "release is blocked",
    ),
    "generated-private-resource-fails": (
        "generated data or a resource reproduces protected implementation knowledge",
        "part of the distribution boundary",
    ),
    "archive-traversal-is-rejected": (
        "escape the expected package root",
        "rejects the artifact",
    ),
    "missing-final-artifact-is-unverified": (
        "actual distributable cannot be inspected",
        "unverified/fail-closed",
    ),
    "known-signature-absence-is-not-certification": (
        "static scan finds none",
        "partial evidence, not proof",
    ),
}

REQUIRED_SECTIONS = (
    "## Separate source ownership from distribution",
    "## Audit the final artifact",
    "## Prefer allowlists over broad collection",
    "## Keep protected decisions server-side when appropriate",
    "## Verify transitive dependencies",
    "## Scanners provide evidence, not proof",
    "## Completion test",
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

    def test_rule_and_eval_versions_match(self):
        self.assertEqual(
            self.entries[RULE_ID]["artifactVersion"],
            self.entries[EVAL_ID]["artifactVersion"],
        )

    def test_eval_relates_to_rule(self):
        self.assertIn(RULE_ID, self.entries[EVAL_ID].get("related", []))

    def test_registry_effect_declarations_remain_non_executable(self):
        for artifact_id in (RULE_ID, EVAL_ID):
            security = self.entries[artifact_id]["security"]
            with self.subTest(artifact_id=artifact_id):
                self.assertFalse(security["executable"])
                self.assertFalse(security["networkAccess"])
                self.assertFalse(security["filesystemWrites"])


class RuleContractTests(unittest.TestCase):
    def test_required_distribution_boundary_sections_remain_explicit(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        for heading in REQUIRED_SECTIONS:
            with self.subTest(heading=heading):
                self.assertIn(heading, text)

    def test_shipped_content_is_treated_as_inspectable(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        self.assertIn(
            "If code, bytecode, generated data, embedded strings, or transitive package contents are shipped to a user's machine, assume a determined recipient can inspect them.",
            text,
        )

    def test_final_artifact_is_required_for_a_pass(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        self.assertIn(
            "An audit that cannot inspect the intended release artifact should report **unverified**, not pass.",
            text,
        )

    def test_scanners_are_partial_evidence_not_confidentiality_proof(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "absence of a known marker does not certify confidentiality",
            "Treat scanning as one release gate among dependency review, build configuration review, and final-artifact inspection.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)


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


if __name__ == "__main__":
    unittest.main()
