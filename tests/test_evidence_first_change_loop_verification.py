"""Artifact-specific verification for the evidence-first change loop."""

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


WORKFLOW_ID = "evidence-first-change-loop"
EVAL_ID = "evidence-first-change-loop-conformance"
WORKFLOW_PATH = "workflows/evidence-first-change-loop.md"
EVAL_PATH = "evals/evidence-first-change-loop/cases.json"

EXPECTED_CASE_IDS = {
    "dirty-working-tree-is-evidence",
    "wrong-target-stops-effects",
    "partial-read-preserves-skips",
    "queued-is-not-applied",
    "stale-source-requires-refresh",
    "timeout-can-be-unknown",
    "handoff-does-not-transfer-authority",
    "verification-is-a-fresh-postcondition",
}

CASE_TERMS = {
    "dirty-working-tree-is-evidence": ("uncommitted changes", "dirty state"),
    "wrong-target-stops-effects": ("not the exact intended", "target reconciliation"),
    "partial-read-preserves-skips": ("unavailable or out of scope", "reported with reasons"),
    "queued-is-not-applied": ("queue receipt", "never applied, succeeded, or verified"),
    "stale-source-requires-refresh": ("changed after a proposal", "refreshed before application"),
    "timeout-can-be-unknown": ("non-idempotent effect", "unknown outcome", "before any retry"),
    "handoff-does-not-transfer-authority": (
        "credentials, approvals, leases, and execution authority",
        "revalidated",
    ),
    "verification-is-a-fresh-postcondition": (
        "fresh post-effect evidence",
        "before claiming verified success",
    ),
}

STAGES = ("OBSERVE", "PLAN", "PROPOSE", "EFFECT", "VERIFY", "RECONCILE")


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

    def test_eval_relates_to_workflow(self):
        self.assertIn(WORKFLOW_ID, self.entries[EVAL_ID].get("related", []))

    def test_registry_effect_declarations_remain_non_executable(self):
        for artifact_id in (WORKFLOW_ID, EVAL_ID):
            security = self.entries[artifact_id]["security"]
            with self.subTest(artifact_id=artifact_id):
                self.assertFalse(security["executable"])
                self.assertFalse(security["networkAccess"])
                self.assertFalse(security["filesystemWrites"])


class WorkflowContractTests(unittest.TestCase):
    def test_all_stages_and_state_model_remain_explicit(self):
        text = (ROOT / WORKFLOW_PATH).read_text(encoding="utf-8")
        self.assertIn("OBSERVE -> PLAN -> PROPOSE -> EFFECT -> VERIFY -> RECONCILE", text)
        for stage in STAGES:
            with self.subTest(stage=stage):
                self.assertIn(f"## {stage}", text)

    def test_authority_uncertainty_and_stop_semantics_remain_explicit(self):
        text = (ROOT / WORKFLOW_PATH).read_text(encoding="utf-8")
        required = (
            "The arrows describe information flow, not automatic authority.",
            "At this stage the result is still a proposal, even if it has been placed in a queue.",
            "For `unknown_outcome`, inspect authoritative state before retrying.",
            "Never turn a timeout or disconnected client into an assumed failure",
            "## Stop conditions",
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

    def test_negative_uncertainty_and_authority_cases_are_covered(self):
        required = {
            "wrong-target-stops-effects",
            "queued-is-not-applied",
            "stale-source-requires-refresh",
            "timeout-can-be-unknown",
            "handoff-does-not-transfer-authority",
            "verification-is-a-fresh-postcondition",
        }
        self.assertTrue(required.issubset(self.cases))


if __name__ == "__main__":
    unittest.main()
