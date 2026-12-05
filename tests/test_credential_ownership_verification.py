"""Artifact-specific verification for integration credential ownership boundaries."""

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


RULE_ID = "credential-ownership-is-part-of-integration-contract"
EVAL_ID = "credential-ownership-is-part-of-integration-contract-conformance"
RULE_PATH = "rules/credential-ownership-is-part-of-integration-contract.md"
EVAL_PATH = "evals/credential-ownership-is-part-of-integration-contract/cases.json"

EXPECTED_CASE_IDS = {
    "access-modes-remain-distinct",
    "fallback-cannot-silently-change-credential-owner",
    "managed-secrets-stay-behind-trusted-boundary",
    "local-session-material-is-not-cloud-credential",
    "inventory-presence-grants-no-credential-authority",
    "credential-reader-boundary-is-explicit",
    "data-crossing-follows-selected-mode",
    "revocation-is-mode-specific-and-observable",
    "authentication-does-not-imply-effect-authority",
    "connection-ready-requires-complete-responsibility-matrix",
}

CASE_TERMS = {
    "access-modes-remain-distinct": ("credential owner", "execution plane", "one connection flag"),
    "fallback-cannot-silently-change-credential-owner": ("does not switch", "destination mode"),
    "managed-secrets-stay-behind-trusted-boundary": ("managed secret is not bundled", "minimum local implementation"),
    "local-session-material-is-not-cloud-credential": ("remains inside its declared local boundary", "not uploaded, replayed or repurposed"),
    "inventory-presence-grants-no-credential-authority": ("does not grant credentials", "authorize an effect"),
    "credential-reader-boundary-is-explicit": ("which exact component may read or use it",),
    "data-crossing-follows-selected-mode": ("only the data crossing declared", "cannot silently widen the data path"),
    "revocation-is-mode-specific-and-observable": ("stops relying on the revoked authority", "new authorized mode selection"),
    "authentication-does-not-imply-effect-authority": ("authentication alone does not authorize the mutation",),
    "connection-ready-requires-complete-responsibility-matrix": ("missing elements keep the contract incomplete",),
}

REQUIRED_SECTIONS = (
    "## Classify the access mode first",
    "## Record the responsibility matrix",
    "## Never silently migrate credential authority",
    "## Keep managed secrets out of distributed clients",
    "## Local sessions remain local authority",
    "## Inventory is not authority",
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
    def test_required_credential_boundary_sections_remain_explicit(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        for heading in REQUIRED_SECTIONS:
            with self.subTest(heading=heading):
                self.assertIn(heading, text)

    def test_access_modes_are_explicit_and_non_interchangeable(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Do not treat user-supplied credentials, service-managed credentials, and an already-authenticated local session as interchangeable",
            "user-supplied / BYOK",
            "managed",
            "local session",
            "Each mode still needs its own explicit boundary.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_responsibility_matrix_names_credential_data_consent_and_authority_boundaries(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "where execution happens",
            "who owns the credential",
            "where the credential may be stored",
            "which component may read or use it",
            "how consent is established",
            "what user/content data crosses the boundary",
            "how revocation or disconnect works",
            "whether the mode requires network, filesystem, browser, or local-process authority",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_fallback_cannot_silently_migrate_credential_authority(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "A fallback must not silently change the credential owner or trust boundary.",
            "failure of a user-supplied credential should not automatically authorize a managed credential",
            "failure of a managed API path should not silently take over a user's local authenticated session",
            "A mode transition requires the consent and policy appropriate to the destination mode.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_managed_secrets_stay_on_trusted_side_of_distribution_boundary(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "keep them on the trusted side of the distribution boundary",
            "minimum local code needed for its declared responsibility",
            "Do not rely on repository privacy, import conventions, environment variables, or obfuscation",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_local_session_and_inventory_do_not_become_cloud_or_effect_authority(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "does not make that session a cloud credential",
            "Do not upload, replay, or repurpose local session material outside its declared boundary",
            "Catalog presence must not import private implementations, grant credentials, select a provider automatically, or authorize an effect.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_connection_ready_requires_complete_mode_specific_contract(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Before calling an integration connection-ready",
            "access mode, execution plane, credential owner, storage/reader boundary, consent path, data crossing, revocation behavior, and authority required for effects",
            "those modes need separate contracts",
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
