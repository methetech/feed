"""Artifact-specific verification for side-effect-free capability discovery."""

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


RULE_ID = "capability-discovery-is-side-effect-free"
EVAL_ID = "capability-discovery-is-side-effect-free-conformance"
RULE_PATH = "rules/capability-discovery-is-side-effect-free.md"
EVAL_PATH = "evals/capability-discovery-is-side-effect-free/cases.json"

EXPECTED_CASE_IDS = {
    "listing-does-not-initialize-executor",
    "descriptor-inspection-does-not-invoke",
    "discovery-does-not-read-credentials",
    "discovery-does-not-reserve-capacity",
    "duplicate-canonical-identity-fails",
    "unknown-lookup-does-not-broaden",
    "visible-but-unavailable-remains-describable",
    "visible-and-ready-is-still-not-authority",
    "live-inspection-is-explicitly-bounded",
    "catalog-refresh-does-not-trigger-effects",
    "invocation-revalidates-catalog-precondition",
}

CASE_TERMS = {
    "listing-does-not-initialize-executor": ("reviewed metadata", "execution runtimes"),
    "descriptor-inspection-does-not-invoke": ("no capability effect", "external invocation"),
    "discovery-does-not-read-credentials": ("credential material", "neither required nor read"),
    "discovery-does-not-reserve-capacity": ("does not reserve execution capacity", "hidden execution claim"),
    "duplicate-canonical-identity-fails": ("fails closed", "ordering or import side effects"),
    "unknown-lookup-does-not-broaden": ("absent or unsupported", "broader effects"),
    "visible-but-unavailable-remains-describable": ("discoverable as metadata", "readiness is represented separately"),
    "visible-and-ready-is-still-not-authority": ("consent or policy authority", "do not authorize invocation"),
    "live-inspection-is-explicitly-bounded": ("explicit observational capability", "privacy, resource, and authority bounds"),
    "catalog-refresh-does-not-trigger-effects": ("update the catalog view", "does not initialize every runtime"),
    "invocation-revalidates-catalog-precondition": ("revalidates the relevant catalog precondition", "stale discovery"),
}

REQUIRED_SECTIONS = (
    "## Keep the catalog declarative",
    "## Do not auto-load private execution code",
    "## Stable identity without activation",
    "## Discovery does not imply readiness or authority",
    "## Inspection remains inspection",
    "## Cache and generation changes",
    "## Review test",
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
    def test_required_discovery_boundary_sections_remain_explicit(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        for heading in REQUIRED_SECTIONS:
            with self.subTest(heading=heading):
                self.assertIn(heading, text)

    def test_discovery_does_not_activate_execution_dependencies(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "initialize an executor",
            "read or unlock credentials",
            "reserve execution capacity",
            "mutate a queue, journal, repository, or external service",
            "describing a capability must not itself exercise that capability",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_exact_identity_readiness_and_authority_remain_separate(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Duplicate identities, ambiguous lookups, or malformed descriptors should fail closed",
            "It must not broaden the search into a different effect-bearing implementation",
            "Do not collapse those layers into discovery.",
            "technically ready while unauthorized",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_live_inspection_and_refresh_preserve_explicit_boundaries(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "explicitly as an observational capability",
            "must not initialize every listed runtime or replay capability effects",
            "revalidate it at the invocation boundary",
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
