"""Test fail-closed independent scanner evidence parsing without real secrets."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_detect_secrets as scanner


def evidence(rows):
    return json.dumps({"version": scanner.EXPECTED_VERSION,
                       "plugins_used": [{"name": "ExampleDetector"}],
                       "results": rows}).encode()


class ScannerEvidenceTests(unittest.TestCase):
    def test_clean_exact_scan(self):
        self.assertEqual(scanner.parse_findings(evidence({}), {"sample.txt"}), [])

    def test_finding_outputs_only_identity(self):
        rows = {"sample.txt": [{"type": "Example Detector", "line_number": 3,
                                "ignored_detail": "not returned"}]}
        self.assertEqual(scanner.parse_findings(evidence(rows), {"sample.txt"}),
                         [("sample.txt", 3, "Example Detector")])

    def test_unknown_file_is_rejected(self):
        with self.assertRaises(scanner.ScanError):
            scanner.parse_findings(evidence({"other.txt": []}), {"sample.txt"})

    def test_incomplete_evidence_fails_closed(self):
        for raw in (b"{}", b"not json"):
            with self.assertRaises(scanner.ScanError):
                scanner.parse_findings(raw, {"sample.txt"})

    def test_malformed_finding_and_duplicate_normalized_path_fail_closed(self):
        for rows in ({"sample.txt": [None]}, {"sample.txt": [], "./sample.txt": []}):
            with self.subTest(rows=rows), self.assertRaises(scanner.ScanError):
                scanner.parse_findings(evidence(rows), {"sample.txt"})

    def test_duplicate_json_keys_fail_closed(self):
        raw = b'{"version":"1.5.0","plugins_used":[{"name":"Example"}],"results":{},"results":{}}'
        with self.assertRaises(scanner.ScanError):
            scanner.parse_findings(raw, {"sample.txt"})

    def test_binary_and_invalid_utf8_are_rejected(self):
        for data in (bytes([0]), bytes([255])):
            with self.assertRaises(scanner.ScanError):
                scanner.validated_text(data)


if __name__ == "__main__":
    unittest.main()
