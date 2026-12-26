#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Rebuild the reviewed public USWDS snapshot offline, in a new temporary vault."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil

import yaml

from mirrorarc.mirrors import github_repos, office
from mirrorarc.relationships.deterministic import refresh
from mirrorarc.relationships.proposals import propose
from mirrorarc.relationships.store import RelationshipStore

REPO = Path(__file__).resolve().parents[1]
SNAPSHOT = REPO / "examples" / "uswds"
TEMPLATE = REPO / "template"
FOLDERS = (
    "21_components", "22_accessibility-tests", "23_patterns",
    "24_design-tokens", "25_utilities", "26_guidance",
)
LINK = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")


def read_source(snapshot: Path, path: str, record: dict[str, str]) -> bytes:
    relative = Path(path)
    if (len(relative.parts) != 2 or relative.parts[0] not in FOLDERS
            or not re.fullmatch(r"[a-z0-9-]+\.md", relative.name) or relative.as_posix() != path):
        raise ValueError(f"Unexpected USWDS path: {path}")
    source = snapshot / relative
    if source.parent.is_symlink() or source.is_symlink() or not source.is_file():
        raise ValueError(f"Expected a regular USWDS file: {path}")
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != record["markdown_sha256"]:
        raise ValueError(f"USWDS snapshot checksum mismatch: {path}")
    header = yaml.safe_load(raw.decode("utf-8").split("---\n", 2)[1])
    if (header.get("source_url") != record["url"]
            or not record["url"].startswith("https://designsystem.digital.gov/")
            or not re.fullmatch(r"[0-9a-f]{64}", record["html_sha256"])
            or header.get("license") != "CC0-1.0" or header.get("type") != "source-ref"
            or header.get("domain") != relative.parent.name.split("_", 1)[1]):
        raise ValueError(f"USWDS provenance mismatch: {path}")
    return raw


def configure_workspace(
    vault: Path, name: str, collections: dict[str, str], *, lenses: dict | None = None,
) -> None:
    """Stage a native Markdown example using MirrorArc's profile and tool shims."""
    profile = yaml.safe_load((TEMPLATE / "_meta/profile.yml").read_text(encoding="utf-8"))
    profile["name"] = name
    domains = yaml.safe_load((TEMPLATE / "_meta/domain-map.yml").read_text(encoding="utf-8"))
    for folder, purpose in collections.items():
        (vault / folder).mkdir()
        key = folder.split("_", 1)[1]
        definition = {"folder": folder, "purpose": purpose}
        profile["domains"][key] = definition
        profile["folder_plan"].append({"domain": key, "path": folder})
        profile["knowledge_lenses"]["orientation"]["source_query"]["domains"].append(key)
        domains["domains"][key] = {**definition, "examples": [], "aliases": []}
    if lenses:
        profile["knowledge_lenses"].update(lenses)
    (vault / "_meta").mkdir()
    for filename, spec in (("profile.yml", profile), ("domain-map.yml", domains)):
        (vault / "_meta" / filename).write_text(yaml.safe_dump(spec, sort_keys=False), encoding="utf-8")
    # This snapshot has native Markdown only. Declare both empty inventories explicitly.
    office.source_manifest_path(vault).write_text(
        office.manifest_text(office.empty_manifest()), encoding="utf-8"
    )
    github_repos.repo_manifest_path(vault).write_text(
        github_repos.manifest_text(github_repos.empty_repo_manifest()), encoding="utf-8"
    )
    (vault / "tools").mkdir()
    for name in ("mirrorarc.py", "lint_vault.py"):
        shutil.copyfile(TEMPLATE / "tools" / name, vault / "tools" / name)


def stage(vault: Path) -> list[str]:
    """Copy only the pinned article bytes, guide and required tool configuration."""
    vault.mkdir()
    for name in ("sources.json", "INDEX.md"):
        if (SNAPSHOT / name).is_symlink():
            raise ValueError(f"USWDS snapshot cannot use a symlink for {name}")
    records = json.loads((SNAPSHOT / "sources.json").read_text(encoding="utf-8"))["documents"]
    if len(records) != 144:
        raise ValueError("Expected the complete 144-page USWDS snapshot")
    configure_workspace(vault, "U.S. Web Design System", {
        folder: f"USWDS {folder.split('_', 1)[1].replace('-', ' ')} documentation."
        for folder in FOLDERS
    })
    shutil.copyfile(SNAPSHOT / "INDEX.md", vault / "INDEX.md")
    for path, record in records.items():
        (vault / path).write_bytes(read_source(SNAPSHOT, path, record))
    return sorted(records)


def add_references(
    vault: Path, paths: list[str], *, method: str = "published-cross-reference",
) -> int:
    """Record one exact citation per directed pair. Never promote a proposal."""
    artifacts = {
        a["path"]: a["artifact_id"]
        for a in RelationshipStore(vault).export()["artifacts"]
        if a["artifact_kind"] == "native-source"
    }
    if set(artifacts) != set(paths):
        raise ValueError("Registered sources differ from the snapshot")
    count = 0
    for path in paths:
        seen: set[str] = set()
        lines = (vault / path).read_text(encoding="utf-8").splitlines()
        for number, line in enumerate(lines, 1):
            for link in LINK.finditer(line):
                target = link[1] + ".md"
                if target not in artifacts or target == path:
                    raise ValueError(f"Invalid reference in {path} at line {number}: {target}")
                if target in seen:
                    continue
                seen.add(target)
                propose(
                    vault, source_artifact_id=artifacts[path], target_artifact_id=artifacts[target],
                    relationship_type="MENTIONS", evidence_artifact_id=artifacts[path],
                    selector_type="line", selector_value=str(number), excerpt=link[0],
                    method=method, method_version="1",
                )
                count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vault", type=Path, help="New local directory to create")
    root = parser.parse_args().vault.absolute()
    paths = stage(root)
    result = refresh(root)
    if result["inventory_errors"]:
        raise ValueError(result["inventory_errors"])
    count = add_references(root, paths)
    if count != 278:
        raise ValueError(f"Expected 278 USWDS references, found {count}")
    print(f"USWDS demo: {len(paths)} documents and {count} proposed references")


if __name__ == "__main__":
    main()
