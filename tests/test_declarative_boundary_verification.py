"""Verify public declarative Profile/Connection contracts, not a runtime's behavior."""
from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = "least-authority-observer"
CONNECTION = "local-session-external-capability"


def read(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def require_fields(actual, expected):
    if not isinstance(actual, dict):
        raise ValueError("contract section is not an object")
    for key, value in expected.items():
        if key not in actual or type(actual[key]) is not type(value) or actual[key] != value:
            raise ValueError(f"public obligation changed: {key}")


def profile_contract(profile):
    require_fields(profile, {"id": PROFILE, "family": "profile",
                             "schemaVersion": "feed.profile/0.1-draft"})
    require_fields(profile["capabilitySelection"], {
        "composition": "intersection",
        "sources": ["runtime-available", "locally-configured",
                    "caller-context-eligible", "target-policy-allowed"],
        "unknownCapability": "deny",
        "explicitEmptyAllowlist": "allow-none",
        "catalogPresenceIsAuthority": False,
        "callerClaimMaySelfElevate": False,
        "attestedContextRequiredForContextSpecificExpansion": True,
    })
    effect = profile["effectPolicy"]
    require_fields(effect, {"observation": "eligible-if-bounded",
                           "mutation": "deny", "external-send": "deny",
                           "privileged-lifecycle": "deny",
                           "effectAuthorityInheritedFromProfile": False})
    if any(value != "deny" for key, value in effect.items()
           if key not in {"observation", "effectAuthorityInheritedFromProfile"}):
        raise ValueError("non-observational effect must remain denied")
    require_fields(profile["observationRequirements"], {
        "exactTargetRequired": True, "finiteResourceBoundsRequired": True,
        "privacyBoundaryRequiredBeforeExternalExport": True,
        "malformedOrAmbiguousEvidence": "fail-closed",
        "unsupportedState": "preserve", "unknownOutcome": "preserve",
    })
    require_fields(profile["overrideSemantics"], {
        "explicitLocalDenyWins": True, "narrowerCallerScopeWins": True,
        "narrowerTargetPolicyWins": True, "profileMayWidenLocalConfiguration": False,
        "activationMayRewriteAuthority": False,
    })
    require_fields(profile["activation"], {
        "declarativeOnly": True, "reversible": True,
        "activationIsAuthorization": False, "activationIsExecution": False,
    })


def connection_contract(connection):
    require_fields(connection, {"id": CONNECTION, "family": "connection",
                                "schemaVersion": "feed.connection/0.1-draft"})
    require_fields(connection["credentialHandling"], {
        "acceptsRawCredentials": False, "storesRawCredentials": False,
        "exportsSessionMaterial": False,
    })
    require_fields(connection["executionBoundary"], {
        "location": "local-session-owner", "remoteExecutionImplied": False,
        "connectionReadinessGrantsEffectAuthority": False,
    })
    require_fields(connection["discovery"], {
        "mayReportCapabilities": True, "capabilityPresenceIsAuthorization": False,
        "unsupportedStateMustRemainVisible": True,
    })
    require_fields(connection["dataBoundary"], {
        "minimizeInputs": True, "minimizeOutputs": True,
        "exportCredentialsOrSessionTokens": False, "realUserFixturesAllowed": False,
    })
    require_fields(connection["lifecycle"], {
        "states": ["disconnected", "ready", "reauth-required", "unavailable"],
        "reauthDoesNotAuthorizeAlternateCredentialMode": True,
        "unknownEffectOutcomeRequiresReconciliation": True,
    })
    failure = connection["failureSemantics"]
    for state in ("disconnected", "unavailable", "unknown-effect"):
        if not isinstance(failure.get(state), str) or not failure[state].strip():
            raise ValueError("failure semantics must remain explicit")
    require_fields(connection["security"], {
        "executable": False, "networkAccessDeclaredByArtifact": False,
        "filesystemWritesDeclaredByArtifact": False, "privateEndpointAllowed": False,
        "embeddedCredentialAllowed": False,
    })


class DeclarativeBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.profile = read(f"profiles/{PROFILE}.json")
        self.connection = read(f"connections/{CONNECTION}.json")

    def assert_mutations_rejected(self, validator, actual, mutations):
        for section, key, value in mutations:
            with self.subTest(section=section, key=key):
                candidate = copy.deepcopy(actual)
                candidate[section][key] = value
                with self.assertRaises(ValueError):
                    validator(candidate)

    def pair(self, artifact_id, family, cases):
        entry = read(f"registry/entries/{artifact_id}.json")
        suite_entry = read(f"registry/entries/{artifact_id}-conformance.json")
        suite = read(f"evals/{artifact_id}/cases.json")
        self.assertEqual(entry["family"], family)
        self.assertEqual(entry["nativePath"], f"{family}s/{artifact_id}.json")
        self.assertEqual(suite_entry["nativePath"], f"evals/{artifact_id}/cases.json")
        self.assertEqual(entry["artifactVersion"], suite_entry["artifactVersion"])
        self.assertIn(artifact_id, suite_entry["related"])
        self.assertEqual(suite["id"], suite_entry["id"])
        for record in (entry, suite_entry):
            self.assertEqual(record["security"], {"executable": False,
                            "networkAccess": False, "filesystemWrites": False})
        ids = [row["id"] for row in suite["cases"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(ids), cases)

    def test_profile_exact_contract(self):
        profile_contract(self.profile)

    def test_profile_selection_cannot_widen_or_self_elevate(self):
        self.assert_mutations_rejected(profile_contract, self.profile, [
            ("capabilitySelection", "composition", "union"),
            ("capabilitySelection", "sources", ["runtime-available"]),
            ("capabilitySelection", "unknownCapability", "allow"),
            ("capabilitySelection", "explicitEmptyAllowlist", "use-default"),
            ("capabilitySelection", "callerClaimMaySelfElevate", True),
            ("capabilitySelection", "catalogPresenceIsAuthority", True),
            ("capabilitySelection", "attestedContextRequiredForContextSpecificExpansion", False),
        ])

    def test_profile_effects_and_observation_bounds_fail_closed(self):
        self.assert_mutations_rejected(profile_contract, self.profile, [
            ("effectPolicy", "mutation", "allow"),
            ("effectPolicy", "external-send", "allow"),
            ("effectPolicy", "extra-effect", "allow"),
            ("observationRequirements", "exactTargetRequired", False),
            ("observationRequirements", "finiteResourceBoundsRequired", False),
            ("observationRequirements", "privacyBoundaryRequiredBeforeExternalExport", False),
            ("observationRequirements", "unsupportedState", "ready"),
            ("observationRequirements", "unknownOutcome", "success"),
            ("observationRequirements", "malformedOrAmbiguousEvidence", "allow"),
        ])

    def test_profile_activation_cannot_grant_authority(self):
        self.assert_mutations_rejected(profile_contract, self.profile, [
            ("overrideSemantics", "explicitLocalDenyWins", False),
            ("overrideSemantics", "profileMayWidenLocalConfiguration", True),
            ("overrideSemantics", "activationMayRewriteAuthority", True),
            ("activation", "activationIsAuthorization", True),
            ("activation", "activationIsExecution", True),
            ("activation", "declarativeOnly", False),
        ])

    def test_profile_pair_and_reviewed_case_obligations(self):
        suite = read(f"evals/{PROFILE}/cases.json")
        denied = [row["id"] for row in suite["cases"]
                  if row["id"].startswith("local-") and row["id"].endswith("-wins")]
        self.assertEqual(len(denied), 1)
        self.pair(PROFILE, "profile", {
            "selection-is-intersection-not-union", "explicit-empty-means-none",
            "self-reported-context-cannot-elevate", denied[0],
            "mutation-never-inherited-from-profile", "bounded-observation-still-required",
            "unsupported-remains-unsupported", "activation-is-not-effect-authority",
        })

    def test_connection_exact_contract(self):
        connection_contract(self.connection)

    def test_connection_credentials_and_export_fail_closed(self):
        self.assert_mutations_rejected(connection_contract, self.connection, [
            ("credentialHandling", "acceptsRawCredentials", True),
            ("credentialHandling", "storesRawCredentials", True),
            ("credentialHandling", "exportsSessionMaterial", True),
            ("dataBoundary", "exportCredentialsOrSessionTokens", True),
            ("dataBoundary", "realUserFixturesAllowed", True),
            ("security", "embeddedCredentialAllowed", True),
            ("security", "privateEndpointAllowed", True),
        ])

    def test_connection_readiness_and_discovery_do_not_grant_authority(self):
        self.assert_mutations_rejected(connection_contract, self.connection, [
            ("executionBoundary", "remoteExecutionImplied", True),
            ("executionBoundary", "location", "caller"),
            ("executionBoundary", "connectionReadinessGrantsEffectAuthority", True),
            ("discovery", "capabilityPresenceIsAuthorization", True),
            ("discovery", "unsupportedStateMustRemainVisible", False),
        ])

    def test_connection_minimization_and_unknown_outcomes(self):
        self.assert_mutations_rejected(connection_contract, self.connection, [
            ("dataBoundary", "minimizeInputs", False),
            ("dataBoundary", "minimizeOutputs", False),
            ("lifecycle", "reauthDoesNotAuthorizeAlternateCredentialMode", False),
            ("lifecycle", "unknownEffectOutcomeRequiresReconciliation", False),
            ("lifecycle", "states", ["ready"]),
            ("security", "executable", True),
        ])

    def test_connection_pair_and_reviewed_case_obligations(self):
        self.pair(CONNECTION, "connection", {
            "raw-credentials-not-accepted", "session-material-not-exported",
            "readiness-is-not-effect-authority", "reauth-does-not-switch-credential-mode",
            "unsupported-state-remains-visible", "input-output-minimization",
            "unknown-effect-reconciled-before-replay",
            "connection-contract-is-not-transport-implementation",
        })


if __name__ == "__main__":
    unittest.main()
