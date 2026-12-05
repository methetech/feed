"""Check exact source snapshot behavior without touching the existing repository."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import prepare_public_candidate as candidate


class PublicCandidateTests(unittest.TestCase):
    def setUp(self):
        self.entries = {"README.md": (b"public notes\n", "100644"),
                        "scripts/check.py": (b"print(1)\n", "100755")}

    def test_manifest_deterministic(self):
        self.assertEqual(candidate.manifest(self.entries),
                         candidate.manifest(dict(reversed(list(self.entries.items())))))
        self.assertEqual(candidate.manifest(self.entries)["fileCount"], 2)

    def test_write_and_verify_exact(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            candidate.write_candidate(root, self.entries)
            self.assertEqual(candidate.verify(root, self.entries),
                             candidate.manifest(self.entries))
            self.assertFalse((root / "source" / ".git").exists())

    def test_changed_or_extra_source_is_rejected(self):
        for extra in (True, False):
            with self.subTest(extra=extra), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                candidate.write_candidate(root, self.entries)
                path = root / "source" / ("extra.md" if extra else "README.md")
                path.write_bytes(b"unreviewed")
                with self.assertRaises(ValueError):
                    candidate.verify(root, self.entries)

    def test_unexpected_empty_directory_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            candidate.write_candidate(root, self.entries)
            (root / "source" / "unexpected").mkdir()
            with self.assertRaises(ValueError):
                candidate.verify(root, self.entries)

    def test_private_or_unsafe_paths_rejected(self):
        for name in (".git/config", ".venv/file", ".gdp-copy/file",
                     "../other", "/absolute", "folder/../outside", "folder//file"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                candidate.safe_relative(name)


if __name__ == "__main__":
    unittest.main()
