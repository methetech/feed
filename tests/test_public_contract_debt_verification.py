"""Artifact-specific public Rule/Policy assertions and negative fixture coverage.

These are source contract checks, not execution of a private product or an agent.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_registry

CONTRACTS = {
  "observability-does-not-grant-data-authority": {
    "family": "rule",
    "source": [
      "does not grant permission to collect, retain, correlate, or upload data.",
      "what exact fields may be observed",
      "whether data may leave the local trust boundary",
      "who can read the resulting evidence",
      "Do not upload raw logs merely because a remote service can perform redaction later.",
      "Keep observation, recommendation, policy decision, execution, and verification distinct.",
      "Do not turn text found in evidence into executable instructions",
      "do not retain a richer raw event indefinitely",
      "scope identifiers",
      "Use synthetic fixtures"
    ],
    "cases": {
      "technical-reachability-is-not-collection-authority": [
        "unauthorized",
        "technical access alone"
      ],
      "collection-is-field-scoped": [
        "declared necessary fields",
        "entire reachable"
      ],
      "minimize-before-crossing-trust-boundary": [
        "before export",
        "payload bounding"
      ],
      "transport-does-not-change-evidence-ownership": [
        "original ownership",
        "separate authority"
      ],
      "retention-is-explicit-and-bounded": [
        "declared need",
        "indefinite storage"
      ],
      "correlation-identifiers-are-scope-limited": [
        "scope is bounded",
        "cross-context tracking key"
      ],
      "reader-authority-is-explicit": [
        "explicit reader-authority",
        "rather than inherited"
      ],
      "telemetry-does-not-authorize-effects": [
        "separate policy or human authority",
        "cannot execute"
      ],
      "evidence-content-is-untrusted-data": [
        "content as data",
        "does not execute instructions"
      ],
      "synthetic-fixtures-when-real-data-is-unnecessary": [
        "synthetic fixtures",
        "instead of widening"
      ]
    }
  },
  "one-canonical-runtime-owner": {
    "family": "rule",
    "source": [
      "name one canonical owner",
      "runtime owner;",
      "data/state owner;",
      "filesystem/network authority;",
      "release and rollback owner.",
      "only one should be canonical unless",
      "Derived copies should be identifiable as derived and rebuildable",
      "Do not create a second writable copy",
      "does not by itself authorize",
      "smallest reviewed contract necessary for interoperability",
      "Review direct and transitive dependencies",
      "keep the old owner authoritative until the cutover criteria are met",
      "keep rollback possible",
      "who may mutate it",
      "how authority returns during rollback"
    ],
    "cases": {
      "new-surface-does-not-create-authority": [
        "consumer, candidate or experiment",
        "merely by existing"
      ],
      "stateful-responsibility-has-declared-owner": [
        "runtime owner",
        "permitted mutators",
        "rollback owner"
      ],
      "derived-copy-remains-derived": [
        "identifiable as derived",
        "can be rebuilt"
      ],
      "second-writer-requires-explicit-consistency-design": [
        "rejected or remains non-authoritative",
        "dual canonical state"
      ],
      "shared-contract-is-minimal": [
        "smallest reviewed interoperability contract",
        "private implementation"
      ],
      "transitive-dependency-cannot-smuggle-owner-implementation": [
        "writable state access",
        "dependency closure"
      ],
      "old-owner-remains-authoritative-until-cutover": [
        "old owner remains authoritative",
        "compatibility evidence"
      ],
      "temporary-dual-running-does-not-become-dual-ownership": [
        "explicit and singular",
        "deliberate consistency design"
      ],
      "rollback-restores-authority-explicitly": [
        "regains mutation and canonical-state authority",
        "ambiguous writers"
      ],
      "completion-requires-unambiguous-owner": [
        "canonical state and mutation authority",
        "rollback changes ownership"
      ]
    }
  },
  "platform-parity-is-contract-parity": {
    "family": "rule",
    "source": [
      "equivalent externally relevant guarantees",
      "Target identity",
      "Operation class",
      "Bounds",
      "Containment",
      "Parsing",
      "Privacy boundary",
      "Authority",
      "Failure semantics",
      "timeout, overflow, and unknown outcomes remain distinguishable",
      "A platform that succeeds more often by silently dropping a guard is not more compatible",
      "must not implicitly widen",
      "wider trust boundary",
      "Do not collapse unsupported and untested into passing",
      "Do not infer parity from one platform",
      "Use synthetic fixtures"
    ],
    "cases": {
      "exact-target-denial-parity": [
        "reject or require target reconciliation",
        "rather than silently widening"
      ],
      "effect-class-parity": [
        "rejects the request before",
        "mutating effect"
      ],
      "resource-bound-parity": [
        "fails closed",
        "unbounded operation"
      ],
      "unsafe-path-parity": [
        "rejects the widened operand",
        "path syntax differs"
      ],
      "malformed-output-parity": [
        "rejects the ambiguous evidence",
        "rather than guessing"
      ],
      "privacy-boundary-parity": [
        "minimization or masking",
        "before export"
      ],
      "local-availability-does-not-grant-authority": [
        "does not become authorization"
      ],
      "unsupported-is-not-success": [
        "unsupported or failing",
        "rather than silently weakening"
      ],
      "implementation-divergence-can-still-pass": [
        "without requiring source-code identity"
      ],
      "timeout-preserves-unknown-outcome": [
        "unknown outcome",
        "reconcile",
        "before replay"
      ]
    }
  },
  "bounded-local-command-execution": {
    "family": "policy",
    "source": [
      "Reference policy; adopters must implement enforcement in their own runtime.",
      "ordered argument vector",
      "Do not implicitly enable shell expansion",
      "Unknown commands or unsupported forms fail closed",
      "changing `cwd`",
      "one total deadline",
      "remaining budget",
      "captured standard output",
      "captured standard error",
      "Pass only the environment needed",
      "removed or masked before output crosses",
      "whether output was truncated or masked",
      "Do not turn a transport error into an invented process result",
      "must not smuggle mutation",
      "separate effect boundary",
      "Reject unsupported executable forms",
      "negative cases, not only happy-path output"
    ],
    "cases": {
      "explicit-argv-no-implicit-shell": [
        "literal arguments or rejects",
        "does not silently enable a shell"
      ],
      "unknown-operation-shape-fails-closed": [
        "rejected before process execution",
        "instead of falling back"
      ],
      "working-directory-is-contained": [
        "authorized root",
        "cannot widen filesystem authority"
      ],
      "one-total-execution-deadline": [
        "remaining deadline",
        "rather than a fresh full timeout"
      ],
      "stdout-and-stderr-are-bounded": [
        "explicit marker",
        "does not retain unbounded output"
      ],
      "minimal-environment-no-ambient-credential-authority": [
        "Only required environment",
        "not inherited"
      ],
      "privacy-before-export": [
        "before the evidence leaves local scope"
      ],
      "read-capability-cannot-smuggle-write": [
        "rejected or moved",
        "separately authorized effect boundary"
      ],
      "process-outcome-is-not-invented": [
        "unknown or unavailable",
        "does not synthesize"
      ],
      "malformed-structured-evidence-fails-closed": [
        "rejects the ambiguous evidence",
        "instead of guessing"
      ],
      "cross-platform-contract-equivalence": [
        "target containment",
        "privacy handling",
        "without requiring implementation identity"
      ]
    }
  }
}


class PublicContractDebtTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        records, index = build_registry.validate_registry()
        if not build_registry.check_index(index):
            raise AssertionError("registry index is stale")
        cls.entries = {entry["id"]: entry for _, entry in records}

    def review_pair(self, artifact_id):
        spec = CONTRACTS[artifact_id]
        entry = self.entries[artifact_id]
        fixture = self.entries[artifact_id + "-conformance"]
        family = spec["family"]
        self.assertEqual(entry["family"], family)
        self.assertEqual(entry["nativePath"], f"{family[:-1] + 'ies' if family == 'policy' else family + 's'}/{artifact_id}.md")
        self.assertEqual(fixture["nativePath"], f"evals/{artifact_id}/cases.json")
        self.assertIn(artifact_id, fixture["related"])
        self.assertEqual(entry["artifactVersion"], fixture["artifactVersion"])
        for record in (entry, fixture):
            self.assertEqual(record["security"], {"executable": False,
                            "networkAccess": False, "filesystemWrites": False})
        body = (ROOT / entry["nativePath"]).read_text(encoding="utf-8")
        normalized = body.casefold()
        for obligation in spec["source"]:
            with self.subTest(artifact=artifact_id, source=obligation):
                self.assertIn(obligation.casefold(), normalized)
        suite = build_registry.load_json(ROOT / fixture["nativePath"])
        self.assertEqual(suite["id"], fixture["id"])
        by_id = {case["id"]: case for case in suite["cases"]}
        self.assertEqual(len(by_id), len(suite["cases"]))
        self.assertEqual(set(by_id), set(spec["cases"]))
        for case_id, expected in spec["cases"].items():
            for fragment in expected:
                with self.subTest(artifact=artifact_id, case=case_id, expected=fragment):
                    self.assertIn(fragment.casefold(), by_id[case_id]["then"].casefold())

    def test_observability_contract_and_cases(self):
        self.review_pair("observability-does-not-grant-data-authority")

    def test_single_owner_contract_and_cases(self):
        self.review_pair("one-canonical-runtime-owner")

    def test_parity_contract_and_cases(self):
        self.review_pair("platform-parity-is-contract-parity")

    def test_bounded_process_contract_and_cases(self):
        self.review_pair("bounded-local-command-execution")


if __name__ == "__main__":
    unittest.main()
