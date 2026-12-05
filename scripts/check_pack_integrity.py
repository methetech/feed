"""Validate references-only Packs without granting installation or effect authority."""
from __future__ import annotations

from pathlib import Path

import build_registry


class PackIntegrityError(ValueError):
    """A deterministic, public-safe Pack contract failure."""


NATIVE_FIELDS = {"schemaVersion", "id", "family", "title", "purpose",
                 "composition", "members", "useOrder", "constraints"}
COMPOSITION = {"mode": "references-only", "preserveMemberSemantics": True,
               "preserveMemberLicenses": True, "expandMemberAuthority": False}


def require(condition: bool, artifact_id: str, detail: str) -> None:
    if not condition:
        raise PackIntegrityError(f"{artifact_id}: {detail}")


def nonempty_text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_pack(pack, entry: dict, known_ids: set[str]) -> list[str]:
    artifact_id = entry["id"]
    require(isinstance(pack, dict) and set(pack) == NATIVE_FIELDS,
            artifact_id, "Pack must contain exactly the references-only contract fields")
    require(pack["schemaVersion"] == "feed.pack/0.1-draft"
            and pack["family"] == "pack" and pack["id"] == artifact_id,
            artifact_id, "Pack identity or schema version does not match")
    require(pack["title"] == entry["title"] and nonempty_text(pack["purpose"]),
            artifact_id, "Pack title or purpose is invalid")
    composition = pack["composition"]
    require(isinstance(composition, dict) and set(composition) == set(COMPOSITION)
            and all(type(composition[key]) is type(value) and composition[key] == value
                    for key, value in COMPOSITION.items()),
            artifact_id, "Pack must compose references only and preserve authority, semantics and licenses")
    constraints = pack["constraints"]
    require(isinstance(constraints, list) and bool(constraints)
            and all(nonempty_text(value) for value in constraints),
            artifact_id, "Pack constraints must be explicit non-empty text")
    require(all(entry["security"][key] is False
                for key in ("executable", "networkAccess", "filesystemWrites")),
            artifact_id, "references-only Pack cannot itself declare executable effects")

    members = pack["members"]
    require(isinstance(members, list) and bool(members), artifact_id,
            "Pack members must be a non-empty array")
    ids = []
    for member in members:
        require(isinstance(member, dict) and set(member) == {"id", "role"}
                and nonempty_text(member["id"]) and nonempty_text(member["role"]),
                artifact_id, "Pack member must be an ID and role only")
        member_id = member["id"]
        require(member_id != artifact_id and member_id in known_ids,
                artifact_id, "Pack member is self-referential or unresolved")
        ids.append(member_id)
    require(len(ids) == len(set(ids)), artifact_id, "Pack member IDs must be unique")
    order = pack["useOrder"]
    require(isinstance(order, list) and all(nonempty_text(value) for value in order)
            and len(order) == len(ids) and set(order) == set(ids),
            artifact_id, "useOrder must contain each declared member exactly once")
    require(set(entry.get("related", [])) == set(ids), artifact_id,
            "registry Pack relation must match declared member IDs")
    return ids


def validate_graph(entries: dict[str, dict], packs: dict[str, dict]) -> int:
    expected = {key for key, entry in entries.items() if entry["family"] == "pack"}
    if set(packs) != expected:
        raise PackIntegrityError("Pack inventory does not match registry")
    graph = {key: validate_pack(pack, entries[key], set(entries))
             for key, pack in sorted(packs.items())}

    # Follow nested Pack references before considering release state.
    # Reject cycles even when every node remains in draft.
    visiting: set[str] = set()
    done: set[str] = set()

    def visit(key: str) -> None:
        require(key not in visiting, key, "cyclic Pack composition")
        if key in done:
            return
        visiting.add(key)
        for member in graph[key]:
            if member in graph:
                visit(member)
        visiting.remove(key)
        done.add(key)

    for key in graph:
        visit(key)

    for key, members in graph.items():
        if not entries[key]["releaseEligible"]:
            continue
        for member_id in members:
            member = entries[member_id]
            require(member["releaseEligible"], key, "release Pack contains non-released member")
            require(member["maturity"] != "deprecated", key,
                    "release Pack contains deprecated member")
            statuses = {record["status"] for record in member.get("compatibility", [])}
            require(not statuses or statuses != {"unsupported"}, key,
                    "release Pack contains member with only unsupported compatibility")
            # Until an explicit transitive executable-effect review mechanism exists,
            # references-only release cannot certify effectful member distribution.
            require(not any(member["security"].values()), key,
                    "effectful Pack member requires separate transitive distribution review")
    return len(graph)


def validate_inventory(records: list[tuple[Path, dict]]) -> int:
    entries = {entry["id"]: entry for _, entry in records}
    packs = {}
    for key, entry in entries.items():
        if entry["family"] == "pack":
            path = build_registry.resolve_repo_path(entry["nativePath"], label=f"{key}.nativePath")
            packs[key] = build_registry.load_json(path)
    return validate_graph(entries, packs)
