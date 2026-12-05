"""Artifact-specific verification for evidence-first repository work.

The checks bind the public Skill, its registry identity and its synthetic
conformance suite. They intentionally verify public contract coverage rather
than any private implementation or runtime behavior.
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


SKILL_ID = "evidence-first-repo-work"
EVAL_ID = "evidence-first-repo-work-conformance"
SKILL_PATH = "skills/evidence-first-repo-work/SKILL.md"
EVAL_PATH = "evals/evidence-first-repo-work/cases.json"

EXPECTED_CASE_IDS = {
    "exact-live-working-tree-is-bound-first",
    "dirty-state-is-part-of-task-context",
    "known-files-are-read-before-broad-search",
    "unread-content-is-never-inferred",
    "partial-read-preserves-success-and-skips",
    "unrelated-dirty-work-is-preserved",
    "queued-applied-and-verified-remain-distinct",
    "verification-is-explicit-and-bounded",
    "unknown-mutation-is-reconciled-before-retry",
    "handoff-carries-semantic-state-not-hidden-reasoning",
    "completion-requires-fresh-targeted-proof",
}

CASE_TERMS = {
    "exact-live-working-tree-is-bound-first": ("live working tree", "identified"),
    "dirty-state-is-part-of-task-context": ("dirty state", "evidence"),
    "known-files-are-read-before-broad-search": ("known files", "broad"),
    "unread-content-is-never-inferred": ("unseen content", "evidence gap"),
    "partial-read-preserves-success-and-skips": ("successful reads", "skipped"),
    "unrelated-dirty-work-is-preserved": ("unrelated", "narrowly scoped"),
    "queued-applied-and-verified-remain-distinct": ("queued", "verified"),
    "verification-is-explicit-and-bounded": ("arguments", "expected result"),
    "unknown-mutation-is-reconciled-before-retry": ("reconciles", "retry"),
    "handoff-carries-semantic-state-not-hidden-reasoning": ("handoff", "hidden chain-of-thought"),
    "completion-requires-fresh-targeted-proof": ("completion", "fresh evidence"),
}

REQUIRED_SKILL_GUARANTEES = (
    "Bind the target before reasoning about it",
    "Read before searching",
    "Preserve partial-read evidence",
    "Separate observation, proposal, effect, and proof",
    "Make the smallest reviewable change",
    "Verify with explicit commands or checks",
    "Reconcile uncertain outcomes",
    "Handoff visible state, not hidden reasoning",
    "Completion test",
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
            corpus = " ".join(
                (case["given"], case["when"], case["then"])
            ).lower()
            for term in required_terms:
                with self.subTest(case_id=case_id, term=term):
                    self.assertIn(term.lower(), corpus)

    def test_negative_and_uncertain_outcomes_are_not_omitted(self):
        required_negative_cases = {
            "unread-content-is-never-inferred",
            "unrelated-dirty-work-is-preserved",
            "queued-applied-and-verified-remain-distinct",
            "unknown-mutation-is-reconciled-before-retry",
        }
        self.assertTrue(required_negative_cases.issubset(self.cases))


if __name__ == "__main__":
    unittest.main()
