"""Executable contract and negative cases for the public references-only Pack."""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_registry
import check_pack_integrity as pack_gate

PACK_ID = "bounded-capability-design"
CASES = {
    "references-only-composition-does-not-copy-members",
    "member-native-semantics-are-preserved",
    "member-license-and-provenance-survive-composition",
    "pack-cannot-widen-member-authority",
    "discovery-is-not-effect-authority",
    "all-members-and-use-order-resolve",
    "member-ineligibility-blocks-full-pack-release",
    "future-executable-members-require-transitive-review",
    "composition-remains-public-safe",
    "pack-remains-decomposable",
}


class BoundedPackTests(unittest.TestCase):
    def setUp(self):
        records, _ = build_registry.validate_registry()
        self.entries = {entry["id"]: entry for _, entry in records}
        self.packs = {
            entry["id"]: build_registry.load_json(ROOT / entry["nativePath"])
            for _, entry in records
            if entry["family"] == "pack"
        }
        self.pack = self.packs[PACK_ID]
        self.members = [row["id"] for row in self.pack["members"]]

    def check(self):
        return pack_gate.validate_graph(self.entries, self.packs)

    def rejects(self, message):
        with self.assertRaisesRegex(pack_gate.PackIntegrityError, message):
            self.check()

    def mark_release(self):
        self.entries[PACK_ID]["releaseEligible"] = True
        for member in self.members:
            self.entries[member]["releaseEligible"] = True

    def test_exact_artifact_and_eval_identity_and_cases(self):
        self.assertEqual(self.check(), len(self.packs))
        entry = self.entries[PACK_ID]
        fixture = self.entries[PACK_ID + "-conformance"]
        self.assertEqual(entry["artifactVersion"], fixture["artifactVersion"])
        self.assertIn(PACK_ID, fixture["related"])
        suite = build_registry.load_json(ROOT / fixture["nativePath"])
        self.assertEqual(suite["id"], fixture["id"])
        ids = [case["id"] for case in suite["cases"]]
        self.assertEqual(len(ids), len(CASES))
        self.assertEqual(set(ids), CASES)
        self.assertTrue(all((ROOT / self.entries[key]["nativePath"]).is_file()
                            for key in self.members))

    def test_references_only_rejects_embedded_member_or_metadata(self):
        self.pack["members"][0]["body"] = "unreviewed embedded content"
        self.rejects("ID and role only")

    def test_authority_semantics_and_license_flags_cannot_change(self):
        for key, value in (("mode", "copy"), ("preserveMemberSemantics", False),
                           ("preserveMemberLicenses", False),
                           ("expandMemberAuthority", True), ("expandMemberAuthority", 0)):
            with self.subTest(key=key, value=value):
                original = self.pack["composition"][key]
                self.pack["composition"][key] = value
                self.rejects("compose references only")
                self.pack["composition"][key] = original

    def test_pack_itself_cannot_acquire_execution(self):
        self.entries[PACK_ID]["security"]["executable"] = True
        self.rejects("cannot itself declare executable effects")

    def test_references_and_order_are_exact(self):
        original = self.pack["useOrder"]
        for invalid in (original[:-1], original + original[:1], original[:-1] + [{}]):
            with self.subTest(invalid=invalid):
                self.pack["useOrder"] = invalid
                self.rejects("useOrder")
        self.pack["useOrder"] = original
        self.pack["members"][0]["id"] = "unregistered-member"
        self.rejects("unresolved")

    def test_registry_relation_cannot_hide_a_member(self):
        self.entries[PACK_ID]["related"] = self.members[:-1]
        self.rejects("relation must match")

    def test_indirect_cycle_denied_before_release(self):
        other = "synthetic-nested-pack"
        self.entries[other] = copy.deepcopy(self.entries[PACK_ID])
        self.entries[other].update(id=other, title="Synthetic nested Pack", related=[PACK_ID])
        self.packs[other] = copy.deepcopy(self.pack)
        self.packs[other].update(id=other, title="Synthetic nested Pack",
                                 members=[{"id": PACK_ID, "role": "example"}],
                                 useOrder=[PACK_ID])
        self.pack["members"][0]["id"] = other
        self.pack["useOrder"][0] = other
        self.entries[PACK_ID]["related"] = list(self.pack["useOrder"])
        self.rejects("cyclic Pack")

    def test_release_requires_member_release(self):
        self.entries[PACK_ID]["releaseEligible"] = True
        self.entries[self.members[0]]["releaseEligible"] = False
        self.rejects("non-released member")

    def test_deprecated_and_unsupported_members_block_release(self):
        self.mark_release()
        member = self.entries[self.members[0]]
        original = member["maturity"]
        member["maturity"] = "deprecated"
        self.rejects("deprecated member")
        member["maturity"] = original
        member["compatibility"] = [{"status": "unsupported"}]
        self.rejects("unsupported compatibility")

    def test_transitive_effectful_member_needs_separate_review(self):
        self.mark_release()
        self.entries[self.members[-1]]["security"]["filesystemWrites"] = True
        self.rejects("transitive distribution review")

    def test_release_closure_passes_for_synthetic_eligible_members(self):
        self.mark_release()
        self.assertEqual(self.check(), len(self.packs))


if __name__ == "__main__":
    unittest.main()
