"""Artifact-specific verification for bounded capability design.

These checks bind the public Skill, its registry identity and its synthetic
conformance suite without depending on private implementation details.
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


SKILL_ID = "design-bounded-capability"
EVAL_ID = "design-bounded-capability-conformance"
SKILL_PATH = "skills/design-bounded-capability/SKILL.md"
EVAL_PATH = "evals/design-bounded-capability/cases.json"

EXPECTED_CASE_IDS = {
    "public-outcome-and-non-goals-are-explicit",
    "target-identity-cannot-widen-implicitly",
    "capability-visibility-does-not-grant-effect-authority",
    "execution-surface-is-explicitly-bounded",
    "model-visible-context-excludes-protected-secrets",
    "uncertain-effects-have-reconciliation-identities",
    "freshness-and-replay-fail-closed",
    "transport-does-not-define-semantics",
    "synthetic-conformance-covers-denial-paths",
    "distributed-clients-receive-only-public-safe-material",
    "readiness-requires-unambiguous-cross-implementation-semantics",
}

CASE_TERMS = {
    "public-outcome-and-non-goals-are-explicit": ("intended outcome", "non-goals"),
    "target-identity-cannot-widen-implicitly": ("exact intended target", "silently widen"),
    "capability-visibility-does-not-grant-effect-authority": ("authorization", "downstream authority"),
    "execution-surface-is-explicitly-bounded": ("deadline", "read-only"),
    "model-visible-context-excludes-protected-secrets": ("minimum structured", "protected implementation"),
    "uncertain-effects-have-reconciliation-identities": ("receipt identity", "unknown"),
    "freshness-and-replay-fail-closed": ("revalidation", "replay"),
    "transport-does-not-define-semantics": ("different transports", "semantics remain equivalent"),
    "synthetic-conformance-covers-denial-paths": ("denials", "unknown-outcome reconciliation"),
    "distributed-clients-receive-only-public-safe-material": ("transitive dependencies", "managed secrets"),
    "readiness-requires-unambiguous-cross-implementation-semantics": ("ready_for_implementation", "independent implementations"),
}

REQUIRED_SKILL_GUARANTEES = (
    "State the public outcome",
    "Bind target identity",
    "Separate capability from authority",
    "Bound the execution surface",
    "Minimize secrets and context",
    "Define operation and receipt semantics",
    "Define freshness and replay policy",
    "Keep transport separate from semantics",
    "Build synthetic conformance fixtures",
    "Review distribution boundary",
    "READY_FOR_IMPLEMENTATION",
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
    def test_material_guarantees_remain_explicit(self):
        text = (ROOT / SKILL_PATH).read_text(encoding="utf-8")
        for guarantee in REQUIRED_SKILL_GUARANTEES:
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

    def test_denial_replay_and_unknown_outcomes_are_covered(self):
        required_safety_cases = {
            "target-identity-cannot-widen-implicitly",
            "capability-visibility-does-not-grant-effect-authority",
            "uncertain-effects-have-reconciliation-identities",
            "freshness-and-replay-fail-closed",
            "synthetic-conformance-covers-denial-paths",
        }
        self.assertTrue(required_safety_cases.issubset(self.cases))


if __name__ == "__main__":
    unittest.main()
