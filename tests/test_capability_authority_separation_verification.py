"""Artifact-specific verification for capability/authority separation."""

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


POLICY_ID = "capability-authority-separation"
EVAL_ID = "capability-authority-separation-conformance"
POLICY_PATH = "policies/capability-authority-separation.md"
EVAL_PATH = "evals/capability-authority-separation/cases.json"

EXPECTED_CASE_IDS = {
    "visible-capability-is-not-authority",
    "authentication-is-not-authorization",
    "target-mismatch-denied",
    "stale-precondition-invalidates-intent",
    "expired-request-denied",
    "one-shot-replay-denied",
    "local-policy-can-deny-ready-capability",
    "consent-or-downstream-authority-remains-explicit",
    "timeout-is-unknown-not-failed",
    "executor-success-is-not-postcondition-proof",
}

CASE_TERMS = {
    "visible-capability-is-not-authority": ("descriptive only", "authority"),
    "authentication-is-not-authorization": ("authenticated", "denied"),
    "target-mismatch-denied": ("wrong target", "before the effect"),
    "stale-precondition-invalidates-intent": ("earlier target revision", "fresh decision"),
    "expired-request-denied": ("expiry", "rejects"),
    "one-shot-replay-denied": ("one-shot", "replay"),
    "local-policy-can-deny-ready-capability": ("target-owning policy", "no execution"),
    "consent-or-downstream-authority-remains-explicit": ("downstream authorization", "unproven"),
    "timeout-is-unknown-not-failed": ("unknown", "before replay"),
    "executor-success-is-not-postcondition-proof": ("fresh target evidence", "verified"),
}

REQUIRED_POLICY_SECTIONS = (
    "Principle",
    "Separate the layers",
    "Capability discovery",
    "Identity and authentication",
    "Request validity",
    "Local or target-owning policy",
    "Execution and evidence",
    "Preconditions are authority bounds",
    "Expiry and replay",
    "Unknown outcomes",
    "Receipt guidance",
    "Negative conformance cases",
    "Non-goals",
)

REQUIRED_BOUND_FIELDS = (
    "operation identity",
    "target identity",
    "freshness or expiry",
    "replay identity",
    "expected target revision",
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

    def test_policy_and_eval_versions_match(self):
        self.assertEqual(
            self.entries[POLICY_ID]["artifactVersion"],
            self.entries[EVAL_ID]["artifactVersion"],
        )


class PolicyContractTests(unittest.TestCase):
    def test_required_sections_and_request_bounds_remain_explicit(self):
        text = (ROOT / POLICY_PATH).read_text(encoding="utf-8")
        for section in REQUIRED_POLICY_SECTIONS:
            with self.subTest(section=section):
                self.assertIn(section, text)
        for field in REQUIRED_BOUND_FIELDS:
            with self.subTest(field=field):
                self.assertIn(field, text)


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

    def test_denial_replay_unknown_and_verification_paths_are_covered(self):
        required = {
            "target-mismatch-denied",
            "expired-request-denied",
            "one-shot-replay-denied",
            "timeout-is-unknown-not-failed",
            "executor-success-is-not-postcondition-proof",
        }
        self.assertTrue(required.issubset(self.cases))


if __name__ == "__main__":
    unittest.main()
