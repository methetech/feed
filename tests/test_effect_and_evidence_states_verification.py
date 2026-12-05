"""Artifact-specific verification for the effect/evidence state policy."""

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


POLICY_ID = "effect-and-evidence-states"
EVAL_ID = "effect-and-evidence-states-conformance"
POLICY_PATH = "policies/effect-and-evidence-states.md"
EVAL_PATH = "evals/effect-and-evidence-states/cases.json"

EXPECTED_STATES = {
    "observed",
    "requested",
    "accepted",
    "queued",
    "running",
    "succeeded",
    "failed",
    "unknown",
    "verified",
    "stale",
}

EXPECTED_CASE_IDS = {
    "request-is-not-acceptance",
    "queue-receipt-is-not-execution-proof",
    "executor-success-is-not-independent-verification",
    "timeout-can-produce-unknown",
    "stale-evidence-cannot-verify-newer-state",
    "verification-binds-target-and-postcondition",
    "availability-is-not-authority",
    "presentation-does-not-create-permission",
    "superseded-success-needs-fresh-reconciliation",
    "failure-and-unknown-remain-distinct",
}

CASE_TERMS = {
    "request-is-not-acceptance": ("requested", "accepted"),
    "queue-receipt-is-not-execution-proof": ("queued", "not succeeded or verified"),
    "executor-success-is-not-independent-verification": ("verification pending", "not verified"),
    "timeout-can-produce-unknown": ("unknown", "before any mutating retry"),
    "stale-evidence-cannot-verify-newer-state": ("stale", "current verification"),
    "verification-binds-target-and-postcondition": ("same intended target", "intended postcondition"),
    "availability-is-not-authority": ("availability", "permission to execute"),
    "presentation-does-not-create-permission": ("presentation capability", "execution permission"),
    "superseded-success-needs-fresh-reconciliation": ("superseding", "fresh reconciliation"),
    "failure-and-unknown-remain-distinct": ("reported failed", "the second unknown"),
}

REQUIRED_POLICY_SECTIONS = (
    "Required states",
    "Queueing is not execution",
    "Executor success is not verification",
    "Timeout does not prove failure",
    "Freshness is part of evidence",
    "Availability is not authority",
    "Presentation does not create permission",
    "Recommended receipt shape",
    "UI guidance",
    "Conformance expectations",
)


def load_eval() -> dict:
    return json.loads((ROOT / EVAL_PATH).read_text(encoding="utf-8"))


class RegistryBindingTests(unittest.TestCase):
    def setUp(self):
        records, expected_index = build_registry.validate_registry()
        self.assertTrue(build_registry.check_index(expected_index))
        self.entries = {entry["id"]: entry for _path, entry in records}

    def test_policy_and_eval_bind_exact_native_paths(self):
        self.assertEqual(self.entries[POLICY_ID]["nativePath"], POLICY_PATH)
        self.assertEqual(self.entries[EVAL_ID]["nativePath"], EVAL_PATH)

    def test_eval_relates_to_policy(self):
        self.assertIn(POLICY_ID, self.entries[EVAL_ID].get("related", []))

    def test_policy_and_eval_versions_are_bound_together(self):
        self.assertEqual(
            self.entries[POLICY_ID]["artifactVersion"],
            self.entries[EVAL_ID]["artifactVersion"],
        )


class PolicyContractTests(unittest.TestCase):
    def test_required_sections_and_states_remain_explicit(self):
        text = (ROOT / POLICY_PATH).read_text(encoding="utf-8")
        for section in REQUIRED_POLICY_SECTIONS:
            with self.subTest(section=section):
                self.assertIn(section, text)
        for state in EXPECTED_STATES:
            with self.subTest(state=state):
                self.assertIn(f"`{state}`", text)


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

    def test_uncertainty_freshness_and_authority_denials_are_covered(self):
        required = {
            "timeout-can-produce-unknown",
            "stale-evidence-cannot-verify-newer-state",
            "availability-is-not-authority",
            "presentation-does-not-create-permission",
            "failure-and-unknown-remain-distinct",
        }
        self.assertTrue(required.issubset(self.cases))


if __name__ == "__main__":
    unittest.main()
