"""Public-catalog contract conformance tests.

These tests exercise pure projection and schema helpers. They never rewrite the
tracked staging registry or public catalog.
"""

from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import build_feed_catalog  # noqa: E402
import check_catalog_contract  # noqa: E402


def release_entry(**overrides):
    entry = {
        "id": "example-skill",
        "family": "skill",
        "title": "Example skill",
        "summary": "A public-safe example.",
        "artifactVersion": "1.0.0",
        "nativePath": "skills/example-skill/SKILL.md",
        "disclosureClass": "PUBLIC-PRACTICE",
        "maturity": "stable",
        "authors": ["Me the Tech"],
        "license": {"status": "approved", "identifier": "MIT"},
        "compatibility": [],
        "security": {
            "executable": False,
            "networkAccess": False,
            "filesystemWrites": False,
        },
        "verification": {
            "status": "passing",
            "evidence": ["evals/example-skill.json"],
        },
        "provenance": {
            "type": "original",
            "authoringBoundary": "Public clean-room artifact",
        },
        "releaseEligible": True,
        "related": ["released-rule", "draft-rule"],
    }
    entry.update(overrides)
    return entry


class ReleaseMetadataTests(unittest.TestCase):
    def test_approved_license_and_passing_evidence_are_accepted(self):
        build_feed_catalog._validate_release_metadata(release_entry())

    def test_unapproved_license_fails_closed(self):
        entry = release_entry(
            license={"status": "pending", "identifier": "MIT"}
        )
        with self.assertRaisesRegex(
            build_feed_catalog.CatalogError, "requires approved license"
        ):
            build_feed_catalog._validate_release_metadata(entry)

    def test_missing_public_license_identifier_fails_closed(self):
        entry = release_entry(
            license={"status": "approved", "identifier": ""}
        )
        with self.assertRaisesRegex(
            build_feed_catalog.CatalogError, "public license identifier"
        ):
            build_feed_catalog._validate_release_metadata(entry)

    def test_nonpassing_verification_fails_closed(self):
        entry = release_entry(
            verification={"status": "partial", "evidence": ["eval.json"]}
        )
        with self.assertRaisesRegex(
            build_feed_catalog.CatalogError, "requires passing verification"
        ):
            build_feed_catalog._validate_release_metadata(entry)

    def test_empty_evidence_fails_closed(self):
        entry = release_entry(
            verification={"status": "passing", "evidence": []}
        )
        with self.assertRaisesRegex(
            build_feed_catalog.CatalogError, "requires public-safe evidence"
        ):
            build_feed_catalog._validate_release_metadata(entry)


class ProjectionTests(unittest.TestCase):
    def test_projection_uses_canonical_url_and_omits_staging_fields(self):
        record = build_feed_catalog._project_entry(
            release_entry(), {"example-skill", "released-rule"}
        )

        self.assertEqual(
            record["url"], "https://feed.methe.tech/skills/example-skill"
        )
        self.assertNotIn("nativePath", record)
        self.assertNotIn("releaseEligible", record)
        self.assertEqual(record["related"], ["released-rule"])

    def test_projection_does_not_alias_mutable_nested_metadata(self):
        entry = release_entry()
        record = build_feed_catalog._project_entry(entry, {"example-skill"})
        original = copy.deepcopy(record)

        entry["authors"].append("Later mutation")
        entry["license"]["identifier"] = "Changed"
        entry["verification"]["evidence"].append("changed.json")

        self.assertEqual(record, original)

    def test_unknown_family_fails_closed(self):
        with self.assertRaisesRegex(
            build_feed_catalog.CatalogError, "unsupported public catalog family"
        ):
            build_feed_catalog._project_entry(
                release_entry(family="unknown"), {"example-skill"}
            )


class PackReleaseClosureTests(unittest.TestCase):
    def pack_entry(self):
        return release_entry(
            id="example-pack",
            family="pack",
            nativePath="packs/example-pack/pack.json",
        )

    def validate_with_members(self, members, release_ids):
        with mock.patch.object(
            build_feed_catalog.build_registry,
            "resolve_repo_path",
            return_value=Path("packs/example-pack/pack.json"),
        ), mock.patch.object(
            build_feed_catalog.build_registry,
            "load_json",
            return_value={"members": members},
        ):
            build_feed_catalog._validate_pack_release_closure(
                self.pack_entry(), release_ids
            )

    def test_pack_with_only_released_members_is_accepted(self):
        self.validate_with_members(
            [{"id": "released-skill"}, {"id": "released-rule"}],
            {"example-pack", "released-skill", "released-rule"},
        )

    def test_pack_with_unreleased_member_fails_closed(self):
        with self.assertRaisesRegex(
            build_feed_catalog.CatalogError,
            "release Pack references non-released members: draft-rule",
        ):
            self.validate_with_members(
                [{"id": "released-skill"}, {"id": "draft-rule"}],
                {"example-pack", "released-skill"},
            )

    def test_pack_with_invalid_member_id_fails_closed(self):
        with self.assertRaisesRegex(
            build_feed_catalog.CatalogError,
            "Pack member id is invalid",
        ):
            self.validate_with_members([{}], {"example-pack"})


class SchemaValidatorTests(unittest.TestCase):
    def setUp(self):
        self.schema = {
            "type": "object",
            "additionalProperties": False,
            "required": ["name", "count"],
            "properties": {
                "name": {"type": "string", "minLength": 1},
                "count": {"type": "integer", "minimum": 0},
            },
        }

    def validate(self, value):
        check_catalog_contract.validate_schema(
            value, self.schema, root_schema=self.schema
        )

    def test_valid_object_is_accepted(self):
        self.validate({"name": "feed", "count": 0})

    def test_additional_property_is_rejected(self):
        with self.assertRaisesRegex(
            check_catalog_contract.CatalogContractError,
            "unexpected property",
        ):
            self.validate({"name": "feed", "count": 0, "draft": True})

    def test_boolean_is_not_accepted_as_integer(self):
        with self.assertRaisesRegex(
            check_catalog_contract.CatalogContractError,
            "type does not match schema",
        ):
            self.validate({"name": "feed", "count": True})

    def test_missing_required_property_is_rejected(self):
        with self.assertRaisesRegex(
            check_catalog_contract.CatalogContractError,
            "missing required property",
        ):
            self.validate({"name": "feed"})


if __name__ == "__main__":
    unittest.main()
