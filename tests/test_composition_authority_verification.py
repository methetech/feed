"""Artifact-specific verification for authority-preserving composition."""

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


RULE_ID = "composition-does-not-invent-authority"
EVAL_ID = "composition-does-not-invent-authority-conformance"
RULE_PATH = "rules/composition-does-not-invent-authority.md"
EVAL_PATH = "evals/composition-does-not-invent-authority/cases.json"

EXPECTED_CASE_IDS = {
    "construction-has-no-external-effect",
    "plan-publication-is-not-execution",
    "healthy-dependencies-do-not-grant-effect-authority",
    "authority-bearing-fields-fail-closed",
    "invalid-scope-or-dependency-graph-is-rejected",
    "coordinator-does-not-inherit-subordinate-authority",
    "dispatch-success-is-not-completion-proof",
    "mismatched-proof-does-not-complete",
    "multi-stage-work-advances-bounded-stage",
    "unknown-effect-is-reconciled-before-replay",
    "release-authority-remains-separate",
}

CASE_TERMS = {
    "construction-has-no-external-effect": ("no external mutation", "hidden dispatch"),
    "plan-publication-is-not-execution": ("coordination evidence only", "execution authority"),
    "healthy-dependencies-do-not-grant-effect-authority": ("does not infer permission", "availability"),
    "authority-bearing-fields-fail-closed": ("rejected", "wider authority"),
    "invalid-scope-or-dependency-graph-is-rejected": ("validation fails", "authorized or dispatched"),
    "coordinator-does-not-inherit-subordinate-authority": ("does not automatically inherit", "approval authority"),
    "dispatch-success-is-not-completion-proof": ("fresh evidence", "declared success criteria"),
    "mismatched-proof-does-not-complete": ("remains incomplete", "fresh evidence"),
    "multi-stage-work-advances-bounded-stage": ("only that stage advances", "re-evaluated"),
    "unknown-effect-is-reconciled-before-replay": ("reconciled before replay", "not converted into failure"),
    "release-authority-remains-separate": ("technical readiness", "release approval"),
}

REQUIRED_SECTIONS = (
    "## Construction is not execution",
    "## Plans and queues describe work; they do not authorize it",
    "## Preserve owner boundaries",
    "## Reject authority-bearing input smuggling",
    "## Completion requires bound evidence",
    "## Advance bounded stages",
    "## Unknown outcomes stay unknown",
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
    def test_required_authority_boundary_sections_remain_explicit(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        for heading in REQUIRED_SECTIONS:
            with self.subTest(heading=heading):
                self.assertIn(heading, text)

    def test_construction_and_coordination_do_not_become_effect_authority(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Construction is not execution",
            "coordination evidence, not execution authority",
            "Downstream effect owners must still enforce their own target, policy, freshness, consent, and capability checks",
            "A higher-level coordinator may sequence those stages without inheriting all of their powers.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_completion_requires_fresh_bound_evidence_and_bounded_stage_advance(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "bound to the same operation and target",
            "fresh enough for the claim being made",
            "compatible with the declared success criteria",
            "advance the smallest safe stage and re-evaluate current state before the next one",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_unknown_outcomes_reconcile_before_replay(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "do not infer failure and replay automatically",
            "Reconcile durable receipts or authoritative target state first.",
            "Composition does not make a non-idempotent operation safe to repeat.",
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
