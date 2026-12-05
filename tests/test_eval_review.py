"""Conformance review evidence cannot invent case completion or runtime claims."""
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import eval_review


class EvalReviewTests(unittest.TestCase):
    def setUp(self):
        self.expected = eval_review.prepare("verification-plan")
        self.review = copy.deepcopy(self.expected)
        self.review.update(method="manual-contract-review", runtime="not-applicable",
                           runtimeVersion="not-applicable")
        for row in self.review["cases"]:
            row.update(result="pass", evidence="Synthetic test-only observation.")

    def test_current_worksheet_is_deterministic_and_blank(self):
        self.assertEqual(self.expected, eval_review.prepare("verification-plan"))
        self.assertEqual(len(self.expected["cases"]), 10)
        self.assertTrue(all(row["result"] == "not-run" for row in self.expected["cases"]))

    def test_skill_bundle_includes_license_and_excludes_presentation_docs(self):
        sheet = eval_review.prepare("git-diff-patcher")
        names = {record["path"] for record in sheet["candidate"]["nativeSources"]}
        self.assertIn("skills/git-diff-patcher/SKILL.md", names)
        self.assertIn("skills/git-diff-patcher/LICENSE", names)
        self.assertNotIn("skills/git-diff-patcher/README.md", names)
        self.assertNotIn("skills/git-diff-patcher/agents/openai.yaml", names)

    def test_blinded_packet_withholds_case_ids_and_expected_outcomes(self):
        packet = eval_review.prepare_blinded("reason-from-evidence")
        self.assertEqual(packet["format"], eval_review.BLIND_FORMAT)
        self.assertGreaterEqual(len(packet["cases"]), 6)
        for index, row in enumerate(packet["cases"], start=1):
            self.assertEqual(set(row), {"slot", "given", "when"})
            self.assertEqual(row["slot"], f"case-{index:02d}")
            self.assertNotIn("id", row)
            self.assertNotIn("then", row)

    def test_paired_worksheet_validates_and_rejects_invalid_envelopes(self):
        expected = eval_review.prepare_paired("reason-from-evidence")
        self.assertEqual(expected["format"], eval_review.PAIRED_FORMAT)
        review = copy.deepcopy(expected)
        review.update(
            evaluationLevel="L5-comparative-evaluation",
            runtime="example-cli",
            runtimeVersion="1.2.3",
            model="example-model",
            modelVersion="2026-12-01",
            blinded=True,
            trialCount=3,
        )
        for index, row in enumerate(review["cases"]):
            row.update(
                baselineResult="fail" if index == 0 else "pass",
                baselineEvidence="Synthetic baseline observation.",
                treatmentResult="pass" if index != 1 else "blocked",
                treatmentEvidence="Synthetic treatment observation.",
            )
        counts = eval_review.validate(review, expected)
        self.assertEqual(counts["baselineFail"], 1)
        self.assertEqual(counts["blocked"], 1)
        self.assertEqual(counts["pass"], len(review["cases"]) - 1)

        bad_level = copy.deepcopy(review)
        bad_level["evaluationLevel"] = "L1-structural"
        with self.assertRaises(eval_review.ReviewError):
            eval_review.validate(bad_level, expected)

        bad_version = copy.deepcopy(review)
        bad_version["modelVersion"] = "not-applicable"
        with self.assertRaises(eval_review.ReviewError):
            eval_review.validate(bad_version, expected)

        bad_trials = copy.deepcopy(review)
        bad_trials["trialCount"] = 0
        with self.assertRaises(eval_review.ReviewError):
            eval_review.validate(bad_trials, expected)

        bad_evidence = copy.deepcopy(review)
        bad_evidence["cases"][0]["baselineEvidence"] = "   "
        with self.assertRaises(eval_review.ReviewError):
            eval_review.validate(bad_evidence, expected)

    def test_valid_review_counts_are_observations(self):
        self.review["cases"][0]["result"] = "blocked"
        self.review["cases"][1]["result"] = "fail"
        self.assertEqual(eval_review.validate(self.review, self.expected),
                         {"pass": 8, "fail": 1, "blocked": 1})

    def test_missing_or_reordered_case_fails(self):
        for cases in (self.review["cases"][:-1], list(reversed(self.review["cases"]))):
            candidate = copy.deepcopy(self.review)
            candidate["cases"] = cases
            with self.assertRaises(eval_review.ReviewError):
                eval_review.validate(candidate, self.expected)

    def test_changed_candidate_or_obligation_fails(self):
        candidate = copy.deepcopy(self.review)
        candidate["candidate"]["artifactVersion"] = "different"
        with self.assertRaises(eval_review.ReviewError):
            eval_review.validate(candidate, self.expected)
        candidate = copy.deepcopy(self.review)
        candidate["cases"][0]["then"] = "weaker contract"
        with self.assertRaises(eval_review.ReviewError):
            eval_review.validate(candidate, self.expected)

    def test_unrun_case_or_empty_evidence_fails(self):
        for result, evidence in (("not-run", "not run"), ("pass", ""), ("pass", "  ")):
            candidate = copy.deepcopy(self.review)
            candidate["cases"][0].update(result=result, evidence=evidence)
            with self.assertRaises(eval_review.ReviewError):
                eval_review.validate(candidate, self.expected)

    def test_manual_review_is_not_runtime_evaluation(self):
        for method, runtime in (("runtime-evaluation", "not-applicable"),
                                ("manual-contract-review", "example-runtime")):
            candidate = copy.deepcopy(self.review)
            candidate.update(method=method, runtime=runtime)
            with self.assertRaises(eval_review.ReviewError):
                eval_review.validate(candidate, self.expected)

    def test_eval_or_unknown_target_fails(self):
        for artifact in ("verification-plan-conformance", "unregistered"):
            with self.assertRaises(eval_review.ReviewError):
                eval_review.prepare(artifact)


if __name__ == "__main__":
    unittest.main()
