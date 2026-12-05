"""Artifact-specific verification for the model-context secret boundary policy."""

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


POLICY_ID = "model-context-secret-boundary"
EVAL_ID = "model-context-secret-boundary-conformance"
POLICY_PATH = "policies/model-context-secret-boundary.md"
EVAL_PATH = "evals/model-context-secret-boundary/cases.json"

EXPECTED_CASE_IDS = {
    "secret-in-system-prompt-is-not-protected",
    "private-skill-is-still-agent-visible",
    "capability-hides-protected-implementation",
    "least-context-beats-full-repository-read",
    "error-output-does-not-leak-secret-state",
    "handoff-preserves-reference-not-secret",
    "encrypted-transport-does-not-change-context-class",
    "agent-context-does-not-confer-effect-authority",
}

CASE_TERMS = {
    "secret-in-system-prompt-is-not-protected": (
        "improperly model-visible",
        "deterministic secret boundary",
    ),
    "private-skill-is-still-agent-visible": (
        "disclosure-capable",
        "removed from the model-visible skill",
    ),
    "capability-hides-protected-implementation": (
        "outside model context",
        "bounded public-safe output",
    ),
    "least-context-beats-full-repository-read": (
        "minimum necessary result",
        "instead of loading unrelated private source or configuration",
    ),
    "error-output-does-not-leak-secret-state": (
        "actionable bounded reason",
        "without disclosing the protected decision table or secret-bearing trace",
    ),
    "handoff-preserves-reference-not-secret": (
        "safe result or opaque reference",
        "does not copy the underlying secret",
    ),
    "encrypted-transport-does-not-change-context-class": (
        "remains model-visible",
        "not reclassified as agent-inaccessible",
    ),
    "agent-context-does-not-confer-effect-authority": (
        "deterministic authority boundary independently decides",
    ),
}

REQUIRED_SECTIONS = (
    "## Three information classes",
    "### Public",
    "### Agent-visible private",
    "### Agent-inaccessible secret",
    "## Capability instead of disclosure",
    "## Least-context principle",
    "## Do not leak secrets through explanations",
    "## Handoffs, memory, and logs are context surfaces",
    "## Agent compromise test",
    "## Negative conformance cases",
    "## Non-goals",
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

    def test_policy_and_eval_versions_match(self):
        self.assertEqual(
            self.entries[POLICY_ID]["artifactVersion"],
            self.entries[EVAL_ID]["artifactVersion"],
        )

    def test_eval_relates_to_policy(self):
        self.assertIn(POLICY_ID, self.entries[EVAL_ID].get("related", []))

    def test_registry_effect_declarations_remain_non_executable(self):
        for artifact_id in (POLICY_ID, EVAL_ID):
            security = self.entries[artifact_id]["security"]
            with self.subTest(artifact_id=artifact_id):
                self.assertFalse(security["executable"])
                self.assertFalse(security["networkAccess"])
                self.assertFalse(security["filesystemWrites"])


class PolicyContractTests(unittest.TestCase):
    def test_required_information_boundary_sections_remain_explicit(self):
        text = (ROOT / POLICY_PATH).read_text(encoding="utf-8")
        for heading in REQUIRED_SECTIONS:
            with self.subTest(heading=heading):
                self.assertIn(heading, text)

    def test_model_supplied_information_is_disclosure_capable(self):
        text = (ROOT / POLICY_PATH).read_text(encoding="utf-8")
        required = (
            "anything supplied to a model must be treated as disclosure-capable",
            "does not make content secret after the content is intentionally placed in model context",
            "Do not rely on model instructions such as “never reveal this” as the confidentiality control.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_true_secrets_remain_outside_model_context(self):
        text = (ROOT / POLICY_PATH).read_text(encoding="utf-8")
        required = (
            "This class must stay outside model context.",
            "credentials, signing material, private authorization rules, secret algorithms",
            "If a model needs to use the effect produced by a secret, expose a bounded capability rather than the secret itself.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_capability_boundary_returns_bounded_public_safe_results(self):
        text = (ROOT / POLICY_PATH).read_text(encoding="utf-8")
        required = (
            "the minimum structured inputs it is allowed to provide",
            "a bounded result or reason code",
            "public-safe failure information",
            "the model asks for an outcome; the protected system computes it without disclosing the protected machinery",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_least_context_applies_to_source_policy_incidents_and_configuration(self):
        text = (ROOT / POLICY_PATH).read_text(encoding="utf-8")
        required = (
            "Do not load an entire private repository, policy corpus, incident archive, or secret-bearing configuration",
            "narrow retrieval scoped to the current need",
            "bounded outputs that omit unrelated internal state",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_explanations_logs_and_handoffs_are_disclosure_surfaces(self):
        text = (ROOT / POLICY_PATH).read_text(encoding="utf-8")
        required = (
            "error messages, reason strings, traces, timing details, or debug payloads reveal protected state",
            "Audit logs available to models should follow the same rule.",
            "Treat continuation packets, summaries, memory stores, observability traces, exported conversations, tool journals, and support bundles as disclosure surfaces",
            "Preserve a stable opaque reference or re-query the protected capability",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_transport_encryption_and_model_visibility_do_not_create_secrecy_or_authority(self):
        text = (ROOT / POLICY_PATH).read_text(encoding="utf-8")
        required = (
            "treating encrypted transport as proof that model-visible plaintext remains confidential",
            "allowing possession of model-visible instructions to become authority for a protected effect",
            "information that must remain secret must not depend on the model keeping it secret",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_agent_compromise_review_moves_secret_or_authority_behind_boundary(self):
        text = (ROOT / POLICY_PATH).read_text(encoding="utf-8")
        required = (
            "assume the agent's complete readable context is exposed to an unintended party",
            "Could the exposed context authorize an effect by itself?",
            "move that information or authority behind a deterministic boundary",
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
