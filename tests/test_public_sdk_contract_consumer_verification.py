"""Artifact-specific verification for the public SDK contract-consumer rule."""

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


RULE_ID = "public-sdk-is-a-contract-consumer"
EVAL_ID = "public-sdk-is-a-contract-consumer-conformance"
RULE_PATH = "rules/public-sdk-is-a-contract-consumer.md"
EVAL_PATH = "evals/public-sdk-is-a-contract-consumer/cases.json"

EXPECTED_CASE_IDS = {
    "versioned-public-contract-is-required",
    "protected-implementation-is-not-a-client-dependency",
    "final-package-is-the-distribution-proof",
    "sdk-convenience-does-not-grant-effect-authority",
    "credential-mode-is-explicit",
    "unknown-outcomes-remain-unknown",
    "retry-behavior-follows-public-idempotency-contract",
    "compatibility-is-proved-against-exact-contract",
    "examples-and-fixtures-are-synthetic",
    "release-review-can-explain-the-boundary",
}

CASE_TERMS = {
    "versioned-public-contract-is-required": (
        "exact public contract or version",
        "does not invent behavior",
    ),
    "protected-implementation-is-not-a-client-dependency": (
        "outside both direct and transitive client dependencies",
        "reviewed public or shared contracts",
    ),
    "final-package-is-the-distribution-proof": (
        "final package is audited",
        "private schemas",
        "protected transitive dependencies",
    ),
    "sdk-convenience-does-not-grant-effect-authority": (
        "receiving system still evaluates the policy and consent",
        "never becomes server-side authority",
    ),
    "credential-mode-is-explicit": (
        "credential mode and trust boundary remain explicit",
        "does not silently authorize another",
    ),
    "unknown-outcomes-remain-unknown": (
        "preserves the public unknown or reconciliation state",
        "false definitive failure or success",
    ),
    "retry-behavior-follows-public-idempotency-contract": (
        "published contract makes that retry safe",
        "private heuristics or privileged fallback rules are not embedded",
    ),
    "compatibility-is-proved-against-exact-contract": (
        "exact public contract",
        "unsupported-version rejection",
        "promised reconciliation semantics",
    ),
    "examples-and-fixtures-are-synthetic": (
        "invented data",
        "do not contain real customer state",
    ),
    "release-review-can-explain-the-boundary": (
        "public contract/version",
        "without requiring private service internals",
    ),
}

REQUIRED_SECTIONS = (
    "## Start from a versioned public contract",
    "## Keep dependency direction outward",
    "## Authority stays outside the SDK",
    "## Credentials follow the integration contract",
    "## Preserve failure and uncertainty semantics",
    "## Compatibility requires evidence",
    "## Keep examples synthetic",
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
    def test_required_sdk_boundary_sections_remain_explicit(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        for heading in REQUIRED_SECTIONS:
            with self.subTest(heading=heading):
                self.assertIn(heading, text)

    def test_sdk_starts_from_exact_public_contract_and_does_not_invent_behavior(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "identify the exact public contract/version the SDK consumes",
            "It should not invent behavior that the public contract does not promise.",
            "fix the contract before growing the SDK",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_private_service_implementation_stays_out_of_client_dependencies_and_distribution(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Protected service implementation must not become a direct or transitive client dependency.",
            "Do not vendor a private monorepo",
            "generate client code from private schemas that reveal more than the intended public interface",
            "Review the final distributed package, not only source imports.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_sdk_convenience_does_not_import_server_or_resource_owner_authority(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Those conveniences do not grant server-side or resource-owner authority.",
            "The receiving system still evaluates the policy/consent required for the exact effect.",
            "Do not encode hidden policy tables, privileged fallback rules, managed credentials, or private routing/selection logic",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_credential_mode_and_trust_boundary_remain_explicit(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "user-supplied credentials, a managed-service flow, an already-authenticated local session",
            "should not silently move credentials or sessions across trust boundaries",
            "one failed access mode must not automatically authorize another mode",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_unknown_outcomes_and_retries_follow_public_contract_semantics(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Do not convert a timeout into a false definitive failure if the operation may still have happened.",
            "Provide the public reconciliation mechanism instead.",
            "retries that are safe under the public idempotency contract",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_compatibility_claims_require_exact_contract_evidence(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "test the SDK against that exact contract and record limitations",
            "unsupported-version rejection",
            "unknown-outcome reconciliation",
            "forbidden/private dependency checks",
            "final-package audit",
            "A type checker passing against one local implementation is not cross-version compatibility proof.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_examples_and_release_review_preserve_public_boundary(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Examples and fixtures should use invented identities, resources, revisions, credentials, and payloads.",
            "Do not turn real customer state, captured sessions, private endpoints, or production logs into SDK documentation.",
            "public contract/version, dependency allowlist, credential mode, authority boundary, failure/reconciliation semantics, compatibility evidence, and final distribution contents",
            "If using the SDK requires understanding or shipping private service internals, the boundary is not ready",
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
