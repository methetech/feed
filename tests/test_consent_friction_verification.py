"""Artifact-specific verification for consent/effect semantic separation."""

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


RULE_ID = "consent-friction-does-not-rewrite-effects"
EVAL_ID = "consent-friction-does-not-rewrite-effects-conformance"
RULE_PATH = "rules/consent-friction-does-not-rewrite-effects.md"
EVAL_PATH = "evals/consent-friction-does-not-rewrite-effects/cases.json"

EXPECTED_CASE_IDS = {
    "low-friction-does-not-relabel-write",
    "strict-mode-does-not-relabel-read",
    "replay-policy-is-stable-across-friction",
    "confirmation-does-not-make-replay-safe",
    "enabled-capability-is-not-target-authority",
    "stricter-policy-may-add-consent",
    "lower-friction-policy-may-remove-prompt-not-policy",
    "changed-precondition-invalidates-old-consent",
    "preview-and-runtime-effect-metadata-match",
    "unknown-outcome-remains-unknown",
    "same-operation-has-mode-invariant-behavioral-metadata",
}

CASE_TERMS = {
    "low-friction-does-not-relabel-write": ("remains classified as mutating", "does not relabel it read-only"),
    "strict-mode-does-not-relabel-read": ("remains observational", "separate consent policy"),
    "replay-policy-is-stable-across-friction": ("replay and idempotency semantics remain unchanged",),
    "confirmation-does-not-make-replay-safe": ("reconciles the earlier outcome before replay", "independently proves replay is safe"),
    "enabled-capability-is-not-target-authority": ("invocation remains denied", "do not create authority"),
    "stricter-policy-may-add-consent": ("confirmation gate is added", "without changing factual effect"),
    "lower-friction-policy-may-remove-prompt-not-policy": ("only the prompt requirement is reduced", "downstream authority remain enforced"),
    "changed-precondition-invalidates-old-consent": ("old consent is not reused", "same approval-friction tier"),
    "preview-and-runtime-effect-metadata-match": ("effect metadata agrees", "contract defect"),
    "unknown-outcome-remains-unknown": ("remains unknown until reconciled", "does not rewrite lifecycle evidence"),
    "same-operation-has-mode-invariant-behavioral-metadata": ("behavioral effect and replay fields are invariant", "consent requirements may differ"),
}

REQUIRED_SECTIONS = (
    "## Classify effects from behavior",
    "## Friction may narrow permission, never falsify metadata",
    "## Replay semantics are factual too",
    "## Availability is not approval",
    "## Bind consent to the reviewed effect",
    "## Preserve truthful previews and diagnostics",
    "## Review test",
    "## Non-goals",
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
    def test_required_consent_effect_boundary_sections_remain_explicit(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        for heading in REQUIRED_SECTIONS:
            with self.subTest(heading=heading):
                self.assertIn(heading, text)

    def test_effect_class_is_behavioral_and_mode_invariant(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Effect metadata describes behavior. Consent policy decides whether that behavior may proceed.",
            "Do not compute those properties from the currently selected approval mode.",
            "A low-friction mode cannot make a write become read-only.",
            "A strict mode cannot make a read become a write.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_friction_changes_permission_without_falsifying_effect_metadata(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Those choices must not be implemented by lying about the capability's effect classification.",
            "truthful metadata independent of how much UI friction is configured",
            "Target-owning policy, current preconditions, and any required downstream authority still apply",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_replay_safety_does_not_follow_confirmation_frequency(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "Prompt frequency does not determine whether an operation is safe to retry.",
            "must not convert a non-idempotent operation into an idempotent one",
            "enable blind replay after an unknown outcome",
            "asking for confirmation every time does not make an unsafe replay safe",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_reachability_does_not_manufacture_target_authority(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "None of those changes proves authority for a specific target and effect.",
            "Target-owning policy, current preconditions, and any required downstream authority still apply",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_consent_binding_and_effect_previews_fail_closed_on_material_drift(self):
        text = (ROOT / RULE_PATH).read_text(encoding="utf-8")
        required = (
            "bind it to the operation and state the user or policy actually reviewed",
            "do not reuse the old approval",
            "Their effect descriptions should match the runtime contract.",
            "treat the mismatch as a contract defect and fail closed",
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
