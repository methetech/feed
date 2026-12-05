"""Tests for the exact README/FAQ coverage and native-path contract."""
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_readme_integrity as guide


class ReadmeIntegrityTests(unittest.TestCase):
    def test_all_registered_artifacts_have_guides(self):
        count = len(list((ROOT / "registry" / "entries").glob("*.json")))
        self.assertGreater(count, 0)
        self.assertEqual(guide.validate_all(ROOT), count)

    def test_skill_and_flat_path_conventions(self):
        self.assertEqual(guide.guide_path({"family": "skill", "id": "demo",
                                         "nativePath": "skills/demo/SKILL.md"}),
                         Path("skills/demo/README.md"))
        self.assertEqual(guide.guide_path({"family": "eval", "id": "demo-conformance",
                                         "nativePath": "evals/demo/cases.json"}),
                         Path("evals/demo/demo-conformance.README.md"))

    def test_placeholder_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Demo\n\n## FAQ\n\nSoon.\n", encoding="utf-8")
            with self.assertRaises(guide.ReadmeError):
                guide.check_guide(root, Path("README.md"))

    def test_missing_native_link_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "LICENSE").write_text("MIT", encoding="utf-8")
            (root / "README.md").write_text(
                "# Demo\n\n## How to use\n\nRead the full document before using the example.\n"
                "\n## FAQ\n\n### A?\n\nThis is a sufficiently long answer.\n"
                "\n### B?\n\nThis is a sufficiently long answer.\n"
                "\n### C?\n\nRead the [MIT license](LICENSE) before use.\n", encoding="utf-8")
            with self.assertRaisesRegex(guide.ReadmeError, "missing native artifact link"):
                guide.check_guide(root, Path("README.md"), Path("native.md"))

    def test_verification_status_contradiction_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "LICENSE").write_text("MIT", encoding="utf-8")
            (root / "native.md").write_text("# Rule\n", encoding="utf-8")
            (root / "README.md").write_text(
                "# Demo\n\n**Best for:** Testing. **When not to use:** Never.\n"
                "\n## Trust summary\n\n- **Verification:** `passing`\n"
                "\n## How to use\n\nOpen [native.md](native.md) and review the [MIT license](LICENSE).\n"
                "\n## Known limitations\n\nAdvisory only.\n"
                "\n## FAQ\n\n### A?\n\nThis is a sufficiently long answer.\n"
                "\n### B?\n\nThis is a sufficiently long answer.\n"
                "\n### C?\n\nThis is a sufficiently long answer.\n",
                encoding="utf-8",
            )
            entry = {"family": "rule", "verification": {"status": "partial"}}
            with self.assertRaisesRegex(guide.ReadmeError, "claims passing verification"):
                guide.check_guide(root, Path("README.md"), Path("native.md"), entry=entry)

    def test_non_eval_guide_requires_trust_when_not_and_limitations(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "LICENSE").write_text("MIT", encoding="utf-8")
            (root / "native.md").write_text("# Rule\n", encoding="utf-8")
            (root / "README.md").write_text(
                "# Demo\n\n**Best for:** Testing.\n"
                "\n## How to use\n\nOpen [native.md](native.md) and review the [MIT license](LICENSE).\n"
                "\n## FAQ\n\n### A?\n\nThis is a sufficiently long answer.\n"
                "\n### B?\n\nThis is a sufficiently long answer.\n"
                "\n### C?\n\nThis is a sufficiently long answer.\n",
                encoding="utf-8",
            )
            entry = {"family": "rule", "verification": {"status": "passing"}}
            with self.assertRaisesRegex(guide.ReadmeError, "When not to use"):
                guide.check_guide(root, Path("README.md"), Path("native.md"), entry=entry)


if __name__ == "__main__":
    unittest.main()
