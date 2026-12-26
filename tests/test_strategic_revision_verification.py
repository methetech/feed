"""Executable L1/L2 contract, Pack, Profile, and clean-room hygiene tests
for the strategic revision artifacts (42 primary artifacts + 42 conformance suites).

These tests bind exact versions, required native clauses, negative fail-closed
cases, and clean-room disclosure hygiene. They do NOT substitute for host
runtime enforcement or blinded L3-L5 behavioral model evaluation.
"""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_registry
import check_pack_integrity as pack_gate

NEW_SKILLS = {
    "reason-from-evidence": [
        "When not to use:",
        "four truth planes",
        "source lineage",
        "search scope",
        "decision-flipping",
        "sycophancy",
    ],
    "scope-and-prioritize-work": [
        "When not to use:",
        "task archetype",
        "intent distance",
        "sunk-cost",
        "reversibility",
        "protected invariants",
    ],
    "resume-interrupted-work": [
        "When not to use:",
        "live canonical state",
        "six continuity essentials",
        "stale",
        "wake condition",
        "revalidate authority",
    ],
    "diagnose-and-verify-failures": [
        "When not to use:",
        "discriminating check",
        "common cause",
        "never mask symptoms",
        "full recovery",
        "affected behavior",
    ],
    "reduce-repetitive-agent-work": [
        "When not to use:",
        "irreducible judgment",
        "shadow verification",
        "keep authority unchanged",
        "retirement",
    ],
    "research-and-verify-sources": [
        "When not to use:",
        "highest-authority source",
        "three timestamps",
        "findability",
        "contradictions",
        "propagate corrections",
    ],
    "coordinate-independent-work": [
        "When not to use:",
        "coordination overhead",
        "disjoint write scopes",
        "toctou",
        "blinded first pass",
        "communication states",
    ],
    "evaluate-agent-guidance": [
        "When not to use:",
        "five verification levels",
        "blinded",
        "grader-dependent",
        "anti-goodhart",
        "code graders",
    ],
    "author-portable-agent-artifacts": [
        "When not to use:",
        "existing owners",
        "instruction economy",
        "progressive disclosure",
        "substrate neutrality",
        "conformance cases",
    ],
    "review-architecture-tradeoffs": [
        "When not to use:",
        "option 0",
        "six architectural axes",
        "pareto",
        "reopen conditions",
        "architecture decision record",
    ],
}

NEW_PROMPTS = {
    "frame-decision": [
        "decision statement",
        "hard constraints",
        "protected invariants",
        "reversibility",
        "doing nothing",
    ],
    "challenge-assumptions": [
        "evidence status",
        "failure condition",
        "blast radius",
        "cheapest falsification check",
        "read-only",
    ],
    "audit-claim": [
        "evidence inventory",
        "independence check",
        "freshness and scope",
        "negative-evidence",
        "supported_in_scope",
    ],
    "compare-alternatives": [
        "option 0",
        "distinct options",
        "eliminated options",
        "pareto",
        "reopen trigger",
    ],
    "define-acceptance-criteria": [
        "target scope",
        "negative and fail-closed",
        "protected invariants",
        "verification modality",
        "unresolved ambiguities",
    ],
    "record-experiment-outcome": [
        "hypothesis",
        "exact test conditions",
        "observed results",
        "negative findings",
        "dispose",
    ],
    "extract-reusable-lesson": [
        "root mechanism",
        "best responsible layer",
        "no persistent artifact needed",
        "privacy and generalization",
    ],
    "review-release-evidence": [
        "exact candidate identity",
        "evidence matrix",
        "staleness",
        "rollback readiness",
        "ready_for_owner_approval",
    ],
}

NEW_RULES = {
    "claims-require-evidence": [
        "proposed",
        "operationally observed",
        "absence requires search scope",
        "blocked is never passing",
        "completion test",
    ],
    "consensus-is-not-verification": [
        "shared lineage counts once",
        "self-review is not independent proof",
        "majority cannot override",
        "completion test",
    ],
    "activity-is-not-completion": [
        "decouple effort from outcome",
        "changed files",
        "micro-turns",
        "completion test",
    ],
    "constraints-survive-context-loss": [
        "explicit prohibitions",
        "protected invariants",
        "wake conditions",
        "non-transferable",
        "completion test",
    ],
    "repetition-requires-justification": [
        "no blind retries",
        "no redundant checks",
        "existing owners first",
        "deterministic script",
        "completion test",
    ],
    "reversible-decisions-favor-progress": [
        "reversibility and blast radius",
        "irreversible",
        "explicit owner authorization",
        "small reversible probe",
        "completion test",
    ],
    "preferences-do-not-rewrite-authority": [
        "precedence order",
        "no aesthetic vetoes",
        "untrusted content stays data",
        "completion test",
    ],
    "failed-attempts-inform-next-attempts": [
        "negative knowledge",
        "do not retry unchanged",
        "do not evade denials",
        "drop sunk costs",
        "completion test",
    ],
}

NEW_AGENTS = {
    "evidence-reviewer": [
        "no mutation, approval, or publication authority",
        "source lineage",
        "stage honesty",
        "supported_in_scope",
        "stop conditions",
    ],
    "counterexample-reviewer": [
        "no mutation, approval, or veto authority",
        "concrete failure triggers",
        "false redundancy",
        "performative dissent",
        "stop conditions",
    ],
    "continuity-reviewer": [
        "no mutation, execution, or sign-off authority",
        "dropped active constraints",
        "premature completion drift",
        "safe_to_resume",
        "blocked_on_missing_state",
    ],
    "evaluation-reviewer": [
        "no release, scoring-override, or deployment authority",
        "answer leakage",
        "grader dependence",
        "anti-goodhart",
        "unsupported_claim",
    ],
}

NEW_WORKFLOWS = {
    "bounded-task-recovery": [
        "inspect_live_state",
        "reconcile_summary",
        "restore_constraints",
        "revalidate_authority",
        "execute_next_slice",
        "checkpoint",
    ],
    "hypothesis-to-evidence": [
        "capture_symptom",
        "form_competing_hypotheses",
        "discriminating_check",
        "evaluate_evidence",
        "minimal_fix",
        "verify_full_recovery",
    ],
    "parallel-work-review": [
        "validate_independence",
        "partition_scopes",
        "execute_slices",
        "blinded_review",
        "integrate_and_verify",
    ],
    "paired-skill-evaluation": [
        "freeze_candidate",
        "prepare_blind_cases",
        "run_baseline",
        "run_treatment",
        "grade_and_compare",
        "decide",
    ],
    "source-to-delivery-check": [
        "bind_source_revision",
        "verify_build_artifact",
        "check_integrity_and_boundary",
        "verify_staged_preview",
        "verify_live_delivery",
    ],
}

NEW_POLICIES = {
    "artifact-install-boundary": [
        "reference policy",
        "pinned source provenance",
        "file-manifest & digest integrity",
        "target path containment",
        "no automatic authority expansion",
        "fail-closed behavior",
    ],
    "evaluation-output-isolation": [
        "reference policy",
        "isolated workspace & synthetic fixtures",
        "zero real credentials",
        "outbound network denial by default",
        "bounded output & artifact directory",
        "fail-closed behavior",
    ],
}

NEW_PACKS = (
    "decision-quality",
    "reliable-agent-work",
    "skill-authoring-and-evaluation",
    "task-continuity",
)

FORBIDDEN_PUBLIC_PRACTICE_BRAND_BLEED = (
    "gdp workflow navigator",
    "gdp change review",
    "not a gdp configuration file",
)


def validate_local_eval_profile(profile: dict) -> None:
    """Enforce declarative isolation invariants of profiles/local-evaluation.json."""
    if profile.get("schemaVersion") != "feed.profile/0.1-draft":
        raise ValueError("unexpected profile schemaVersion")
    ws = profile.get("workspaceIsolation") or {}
    if ws.get("workingTree") != "disposable-synthetic-copy" or ws.get("liveRepositoryMutationAllowed") is not False:
        raise ValueError("local-evaluation profile must forbid live repository mutation")
    dc = profile.get("dataAndCredentials") or {}
    if (
        dc.get("syntheticFixturesOnly") is not True
        or dc.get("realUserDataAllowed") is not False
        or dc.get("productionCredentialsAllowed") is not False
        or dc.get("secretExportAllowed") is not False
    ):
        raise ValueError("local-evaluation profile must restrict inputs to synthetic data without secrets")
    eb = profile.get("effectBounds") or {}
    if (
        eb.get("networkAccess") != "deny-by-default"
        or eb.get("filesystemWrites") != "isolated-eval-root-only"
        or eb.get("externalSideEffects") != "deny"
        or eb.get("finiteTimeAndByteBudgetsRequired") is not True
    ):
        raise ValueError("local-evaluation profile must keep network/effect bounds fail-closed")
    act = profile.get("activation") or {}
    if (
        act.get("declarativeOnly") is not True
        or act.get("reversible") is not True
        or act.get("activationIsAuthorization") is not False
        or act.get("activationIsEnforcement") is not False
    ):
        raise ValueError("local-evaluation activation must grant neither authority nor enforcement")


class StrategicRevisionVerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        records, expected = build_registry.validate_registry()
        if not build_registry.check_index(expected):
            raise AssertionError("registry/index.json is stale")
        cls.records = records
        cls.entries = {entry["id"]: entry for _, entry in records}

    def _assert_pair_binding(self, artifact_id: str, family: str, expected_status: str, phrases: list[str]):
        self.assertIn(artifact_id, self.entries)
        eval_id = f"{artifact_id}-conformance"
        self.assertIn(eval_id, self.entries)

        entry = self.entries[artifact_id]
        suite_entry = self.entries[eval_id]

        self.assertEqual(entry["family"], family)
        self.assertEqual(entry["artifactVersion"], "1.0.0")
        self.assertEqual(entry["maturity"], "stable")
        self.assertEqual(suite_entry["artifactVersion"], entry["artifactVersion"])
        self.assertEqual(entry["license"], {"status": "approved", "identifier": "MIT"})
        self.assertEqual(suite_entry["license"], {"status": "approved", "identifier": "MIT"})
        self.assertTrue(entry["releaseEligible"])
        self.assertTrue(suite_entry["releaseEligible"])
        self.assertEqual(
            entry["security"],
            {"executable": False, "networkAccess": False, "filesystemWrites": False},
        )
        self.assertEqual(entry["verification"]["status"], expected_status)
        self.assertTrue(any("[L1/L2" in ev for ev in entry["verification"]["evidence"]))
        self.assertEqual(suite_entry["verification"]["status"], "passing")
        self.assertIn(artifact_id, suite_entry.get("related", []))

        native_text = (ROOT / entry["nativePath"]).read_text(encoding="utf-8").casefold()
        for phrase in phrases:
            with self.subTest(artifact=artifact_id, clause=phrase):
                self.assertIn(phrase.casefold(), native_text)

        suite_doc = build_registry.load_json(ROOT / suite_entry["nativePath"])
        self.assertEqual(suite_doc["id"], eval_id)
        self.assertGreaterEqual(len(suite_doc["cases"]), 6)
        case_ids = [case["id"] for case in suite_doc["cases"]]
        self.assertEqual(len(case_ids), len(set(case_ids)))

    def test_all_10_new_skills_and_bundles(self):
        for skill_id, phrases in NEW_SKILLS.items():
            self._assert_pair_binding(skill_id, "skill", "passing", phrases)
            skill_dir = ROOT / "skills" / skill_id
            self.assertTrue((skill_dir / "LICENSE").is_file())
            self.assertTrue((skill_dir / "README.md").is_file())
            self.assertTrue((skill_dir / "agents" / "openai.yaml").is_file())
            skill_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("license: MIT", skill_text.split("---", 2)[1])

    def test_all_8_new_prompts(self):
        for prompt_id, phrases in NEW_PROMPTS.items():
            self._assert_pair_binding(prompt_id, "prompt", "passing", phrases)

    def test_all_8_new_rules(self):
        for rule_id, phrases in NEW_RULES.items():
            self._assert_pair_binding(rule_id, "rule", "passing", phrases)

    def test_all_4_new_agents(self):
        for agent_id, phrases in NEW_AGENTS.items():
            self._assert_pair_binding(agent_id, "agent", "passing", phrases)

    def test_all_5_new_workflows(self):
        for wf_id, phrases in NEW_WORKFLOWS.items():
            self._assert_pair_binding(wf_id, "workflow", "passing", phrases)

    def test_all_2_new_policies(self):
        for pol_id, phrases in NEW_POLICIES.items():
            self._assert_pair_binding(pol_id, "policy", "passing", phrases)

    def test_local_evaluation_profile_and_negative_mutations(self):
        self._assert_pair_binding("local-evaluation", "profile", "passing", ["disposable-synthetic-copy", "deny-by-default"])
        profile = build_registry.load_json(ROOT / "profiles" / "local-evaluation.json")
        validate_local_eval_profile(profile)

        mutations = [
            ("workspaceIsolation", "liveRepositoryMutationAllowed", True),
            ("dataAndCredentials", "realUserDataAllowed", True),
            ("dataAndCredentials", "productionCredentialsAllowed", True),
            ("dataAndCredentials", "secretExportAllowed", True),
            ("effectBounds", "networkAccess", "allow-all"),
            ("activation", "activationIsAuthorization", True),
            ("activation", "activationIsEnforcement", True),
        ]
        for section, key, bad_val in mutations:
            with self.subTest(section=section, key=key):
                mutated = copy.deepcopy(profile)
                mutated[section][key] = bad_val
                with self.assertRaises(ValueError):
                    validate_local_eval_profile(mutated)

    def test_all_4_new_packs_and_negative_mutations(self):
        all_packs = {
            entry["id"]: build_registry.load_json(ROOT / entry["nativePath"])
            for _, entry in self.records
            if entry["family"] == "pack"
        }
        self.assertEqual(pack_gate.validate_graph(self.entries, all_packs), 5)

        for pack_id in NEW_PACKS:
            self._assert_pair_binding(pack_id, "pack", "passing", ["references-only", "expandMemberAuthority"])
            # Reject authority expansion
            bad_packs = copy.deepcopy(all_packs)
            bad_packs[pack_id]["composition"]["expandMemberAuthority"] = True
            with self.assertRaises(pack_gate.PackIntegrityError):
                pack_gate.validate_graph(self.entries, bad_packs)

            # Reject premature Pack release if any referenced member becomes unreleased
            bad_entries = copy.deepcopy(self.entries)
            first_member_id = all_packs[pack_id]["members"][0]["id"]
            bad_entries[first_member_id]["releaseEligible"] = False
            with self.assertRaises(pack_gate.PackIntegrityError):
                pack_gate.validate_graph(bad_entries, all_packs)

    def test_public_practice_clean_room_and_no_brand_bleed(self):
        for _, entry in self.records:
            if entry["disclosureClass"] != "PUBLIC-PRACTICE":
                continue
            artifact_id = entry["id"]
            native_path = ROOT / entry["nativePath"]
            texts = [
                entry["title"],
                entry["summary"],
                native_path.read_text(encoding="utf-8"),
            ]
            guide = (
                native_path.parent / "README.md"
                if entry["family"] == "skill"
                else native_path.parent / f"{artifact_id}.README.md"
            )
            if guide.is_file():
                texts.append(guide.read_text(encoding="utf-8"))
            combined = "\n".join(texts).casefold()
            self.assertFalse(
                entry["title"].casefold().startswith("gdp "),
                f"{artifact_id}: PUBLIC-PRACTICE title must stay vendor-neutral",
            )
            for forbidden in FORBIDDEN_PUBLIC_PRACTICE_BRAND_BLEED:
                with self.subTest(artifact=artifact_id, forbidden=forbidden):
                    self.assertNotIn(forbidden, combined)


if __name__ == "__main__":
    unittest.main()
