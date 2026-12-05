"""Regression tests for the generated human-readable source inventory."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_artifact_inventory as inventory


def entry(identity, family="skill", status="partial", eligible=False):
    return {"id": identity, "family": family, "nativePath": f"{family}s/{identity}.md",
            "artifactVersion": "0.1.0-draft", "summary": "Synthetic example.", "license": {"status": "approved"},
            "verification": {"status": status}, "compatibility": [],
            "releaseEligible": eligible}


class InventoryTests(unittest.TestCase):
    def test_deterministic_order_and_exact_links(self):
        a = entry("alpha")
        b = entry("beta", "rule")
        out = inventory.render([a, b])
        self.assertEqual(out, inventory.render([b, a]))
        self.assertIn("[alpha](../skills/alpha.md)", out)
        self.assertIn("[metadata](../registry/entries/alpha.json)", out)
        self.assertIn("0.1.0-draft", out)
        self.assertLess(out.index("## Rule"), out.index("## Skill"))

    def test_verification_and_release_are_separate(self):
        out = inventory.render([entry("alpha", status="passing"),
                                entry("beta", status="partial")])
        self.assertIn("2 artifacts · 1 metadata-ready · 0 explicitly release-eligible", out)
        self.assertIn("passing | 0 | no", out)
        self.assertIn("partial | 0 | no", out)

    def test_sidecar_prose_cannot_inject_markdown_table_structure(self):
        a = entry("alpha")
        a["summary"] = "first | second\n[link](example)"
        self.assertIn(r"first \| second \[link\](example)", inventory.render([a]))

    def test_invalid_relative_path_fails(self):
        a = entry("alpha")
        a["nativePath"] = "../outside.md"
        with self.assertRaises(ValueError):
            inventory.render([a])

    def test_current_inventory_is_canonical(self):
        self.assertEqual(inventory.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
