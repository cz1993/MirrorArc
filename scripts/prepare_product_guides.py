#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Build a local product guide and its frozen task packs from pinned Markdown, offline."""
from __future__ import annotations

import argparse
from datetime import date
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

import yaml

from mirrorarc.catalog import build_report, html_document_content, render_html
from mirrorarc.context_assembly import build_context, freeze_context
from mirrorarc.relationships.deterministic import refresh
from prepare_uswds_demo import LINK, REPO, add_references, configure_workspace

SNAPSHOT = REPO / "examples" / "product-guides"


def read_pinned(path: Path, checksum: str) -> bytes:
    if path.parent.is_symlink() or path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a regular file: {path.name}")
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != checksum:
        raise ValueError(f"Guide checksum mismatch: {path.name}")
    return raw


def stage(vault: Path) -> dict:
    """Only registered, independently written notes may enter this content-enabled catalog."""
    register = SNAPSHOT / "guides.json"
    if SNAPSHOT.is_symlink() or register.is_symlink():
        raise ValueError("The guide register cannot use symlinks")
    spec = json.loads(register.read_text(encoding="utf-8"))
    checked = date.fromisoformat(spec["checked"]).isoformat()
    index = read_pinned(SNAPSHOT / "INDEX.md", spec["index_sha256"])
    targets = [link[1] for link in LINK.finditer(index.decode())]
    if not targets or sorted(targets) != sorted(spec["tasks"]):
        raise ValueError("The workspace guide must link to every registered task once")
    expected = {key + suffix for key in targets for suffix in (".md", "-case.md")}
    if len(expected) != 2 * len(targets) or expected != set(spec["docs"]):
        raise ValueError("Each task needs a distinct practice and test case")
    collections = {}
    lenses = {}
    notes = {}
    for key in targets:
        match = re.fullmatch(r"([0-9]{2}_([a-z0-9-]+))/[a-z0-9-]+", key)
        if not match:
            raise ValueError(f"Unexpected guide path: {key}")
        folder, domain = match.groups()
        product = spec["products"][domain]
        purpose = f"Use {product['name']} guidance and cite the linked sources."
        collections[folder] = purpose
        lenses[domain] = {
            "purpose": purpose, "audience": "product user",
            "source_query": {"domains": [domain]}, "relationship_types": ["MENTIONS"],
            "output_sections": ["scope", "evidence"], "max_tokens": 4000,
            "persistence": "ephemeral", "citation_required": True,
        }
        for suffix in (".md", "-case.md"):
            path = key + suffix
            record = spec["docs"][path]
            raw = read_pinned(SNAPSHOT / path, record["sha256"])
            prefix, header, body = raw.decode("utf-8").split("---\n", 2)
            if prefix or len(body.splitlines()) > 40:
                raise ValueError(f"Expected one complete Markdown retrieval span: {path}")
            meta = yaml.safe_load(header)
            url = record["url"]
            parts = urlsplit(url)
            if (not isinstance(meta, dict) or parts.scheme != "https" or parts.netloc not in product["hosts"]
                    or meta.get("source_url") != url or f"]({url})" not in body
                    or meta.get("domain") != domain or meta.get("type") != "source-ref"
                    or meta.get("authority") != "independent-example"
                    or meta.get("owner") != "MirrorArc" or meta.get("license") != "AGPL-3.0-or-later"
                    or meta.get("source_rights") != "reference-only" or meta.get("sensitivity") != "public"
                    or meta.get("redistribution") != "cleared" or f"Checked {checked}" not in body):
                raise ValueError(f"Guide provenance mismatch: {path}")
            notes[path] = raw
    vault.mkdir()
    configure_workspace(vault, spec["name"], collections, lenses=lenses)
    (vault / "INDEX.md").write_bytes(index)
    for path, raw in notes.items():
        (vault / path).write_bytes(raw)
    return spec


def freeze_tasks(vault: Path, spec: dict) -> list[dict]:
    """Require actual product-scoped search to resolve each declared pair in full."""
    downloads = []
    for key, recipe in spec["tasks"].items():
        domain = key.split("/", 1)[0].split("_", 1)[1]
        label = key.split("_", 1)[1].replace("/", "-")
        saved = build_context(
            vault, domain, name=label, query=recipe["query"], max_files=2,
            permitted_types=["native-source"],
        )
        paths = {key + ".md", key + "-case.md"}
        result = freeze_context(
            vault, definition_id=saved["definition"]["definition_id"],
            reviewed_public_sources={path: spec["docs"][path]["sha256"] for path in paths},
            task=recipe["task"] + " Cite the linked URLs. Distinguish the fictional case from "
            "product behavior. Flag missing evidence. Work offline and take no external actions.",
        )
        document = result["document"]
        if (not document["offline_complete"] or document["warnings"] or document["sensitivity"] != "public"
                or {item["source_path"] for item in document["items"]} != paths):
            raise ValueError(f"Expected the complete practice and case for {key}")
        for item in document["items"]:
            record = spec["docs"][item["source_path"]]
            if (item["sensitivity"] != "public" or item["redistribution"] != "cleared"
                    or item["source_hash"] != record["sha256"] or record["url"] not in item["excerpt"]
                    or spec["checked"] not in item["excerpt"]):
                raise ValueError(f"Missing or changed citation for {key}")
        payload = (vault / result["output_path"]).read_bytes()
        if hashlib.sha256(payload).hexdigest() != result["output_hash"]:
            raise ValueError(f"Frozen export mismatch for {key}")
        downloads.append({
            "entry": key + ".md", "product": spec["products"][domain]["name"],
            "filename": label + ".json", "json": payload.decode("utf-8"),
        })
    return downloads


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vault", type=Path, help="New local directory to create")
    vault = parser.parse_args().vault.absolute()
    spec = stage(vault)
    result = refresh(vault)
    if result["inventory_errors"]:
        raise ValueError(result["inventory_errors"])
    links = add_references(vault, sorted(spec["docs"]), method="example-cross-reference")
    packs = freeze_tasks(vault, spec)
    report, warnings, errors = build_report(vault)
    content = html_document_content(vault, report)
    checksums = {path: entry["sha256"] for path, entry in spec["docs"].items()}
    checksums["INDEX.md"] = spec["index_sha256"]
    if (warnings or errors or set(content) != set(checksums)
            or any(item["truncated"] or hashlib.sha256(item["text"].encode()).hexdigest() != checksums[path]
                   for path, item in content.items())):
        raise ValueError(f"Incomplete or changed guide catalog: {warnings + errors}")
    report.update(standalone=True, document_content=content, document_content_included=True,
                  frozen_downloads=packs)
    output = vault / "CATALOG.html"
    output.write_text(render_html(report, warnings, errors), encoding="utf-8")
    print(f"{len(spec['docs'])} records, {links} proposed references, {len(packs)} agent packs")
    print(output)


if __name__ == "__main__":
    main()
