"""Publication source paths reject private paths and unsupported modes."""
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_publication_readiness as publication


class PublicationPathTests(unittest.TestCase):
    def test_regular_source_and_unsupported_tracked_modes(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(publication, "ROOT", Path(tmp)):
            path = Path(tmp) / "README.md"
            path.write_text("sample", encoding="utf-8")
            self.assertEqual(publication._resolve_visible("README.md"), path.resolve())
            for mode in ("120000", "160000", "100600"):
                with self.subTest(mode=mode), self.assertRaises(publication.PublicationReadinessError):
                    publication._check_modes(["README.md"], {"README.md": mode})

    def test_nonportable_and_private_paths_are_rejected(self):
        for name in ("../outside.md", "/absolute.md", "folder//name.md",
                     "C:drive.md", ".git/config", ".venv/sample", ".gdp-review/source"):
            with self.subTest(name=name), self.assertRaises(publication.PublicationReadinessError):
                publication._resolve_visible(name)

    def test_link_and_windows_reparse_metadata_fail_closed_without_os_privileges(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(publication, "ROOT", Path(tmp)):
            parent = Path(tmp) / "ordinary"
            parent.mkdir()
            (parent / "example.md").write_text("sample", encoding="utf-8")
            real_lstat = Path.lstat
            variants = [SimpleNamespace(st_mode=stat.S_IFLNK, st_file_attributes=0),
                        SimpleNamespace(st_mode=stat.S_IFDIR, st_file_attributes=0x400)]
            for link_metadata in variants:
                with self.subTest(link_metadata=link_metadata):
                    def fake_lstat(path, *args, **kwargs):
                        if path == parent:
                            return link_metadata
                        return real_lstat(path, *args, **kwargs)
                    # Emulate the Windows attribute constant even on POSIX runners.
                    with mock.patch.object(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400, create=True), \
                            mock.patch.object(Path, "lstat", fake_lstat):
                        with self.assertRaises(publication.PublicationReadinessError):
                            publication._resolve_visible("ordinary/example.md")

    def test_ancestor_link_is_rejected_even_when_target_is_inside_root(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(publication, "ROOT", Path(tmp)):
            target = Path(tmp) / "target"
            target.mkdir()
            (target / "example.md").write_text("sample", encoding="utf-8")
            link = Path(tmp) / "linked"
            try:
                link.symlink_to(target, target_is_directory=True)
            except OSError:
                self.skipTest("platform does not permit test symlink creation")
            with self.assertRaises(publication.PublicationReadinessError):
                publication._resolve_visible("linked/example.md")


if __name__ == "__main__":
    unittest.main()
