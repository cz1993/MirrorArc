# SPDX-License-Identifier: AGPL-3.0-or-later
"""End-to-end contracts for the offline product guides and their agent downloads."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys

import pytest

from mirrorarc.catalog import build_report, render_html
from mirrorarc.context_assembly import freeze_context
from mirrorarc.context_assembly.builder import ContextAssemblyError
from mirrorarc.relationships.store import RelationshipStore

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "examples/product-guides"


def run(script: Path, *args: str | Path) -> str:
    return subprocess.run(
        [sys.executable, script, *args], cwd=ROOT, check=True, timeout=120,
        capture_output=True, text=True, env=dict(os.environ, PYTHONPATH=str(ROOT / "src")),
    ).stdout


def test_pinned_inputs_fail_closed(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    import prepare_product_guides as demo

    snapshot = tmp_path / "snapshot"
    shutil.copytree(SNAPSHOT, snapshot)
    monkeypatch.setattr(demo, "SNAPSHOT", snapshot)
    output = tmp_path / "vault"
    name = "23_codex/instructions.md"
    path = snapshot / name
    raw = path.read_bytes()
    path.write_bytes(raw + b"changed")
    with pytest.raises(ValueError, match="checksum"):
        demo.stage(output)
    path.unlink()
    path.symlink_to(SNAPSHOT / name)
    with pytest.raises(ValueError, match="regular file"):
        demo.stage(output)
    path.unlink()
    path.write_bytes(raw)
    register = snapshot / "guides.json"
    spec = json.loads(register.read_bytes())
    spec["docs"][name]["url"] = "https://example.org/instructions"
    register.write_text(json.dumps(spec))
    with pytest.raises(ValueError, match="provenance"):
        demo.stage(output)
    assert not output.exists()
    register.write_bytes((SNAPSHOT / "guides.json").read_bytes())
    (snapshot / "23_codex/unlisted.md").write_text("Synthetic unregistered note")
    demo.stage(output)
    assert not (output / "23_codex/unlisted.md").exists()
    with pytest.raises(FileExistsError):
        demo.stage(output)


def test_product_guide_tasks_and_frozen_evidence(tmp_path, monkeypatch):
    vault = tmp_path / "vault"
    run(ROOT / "scripts/prepare_product_guides.py", vault)
    assert "OK" in run(vault / "tools/lint_vault.py")
    page = vault / "CATALOG.html"
    html = page.read_text()
    data = json.loads(html.split('id="mirrorarc-catalog-data">')[1].split("</script>")[0])
    spec = json.loads((SNAPSHOT / "guides.json").read_bytes())
    assert set(spec["products"]) == {"chatgpt", "claude", "codex", "claude-code", "openai-api", "claude-api"}
    assert len(spec["docs"]) == len({item["url"] for item in spec["docs"].values()}) == 32
    assert set(data["document_content"]) == set(spec["docs"]) | {"INDEX.md"}
    assert not data["warnings"] and not data["errors"] and str(tmp_path) not in html
    graph = data["knowledge_projection"]
    mentions = [edge for edge in graph["relationships"] if edge["relationship_type"] == "MENTIONS"]
    assert len(mentions) == 32 and all(edge["state"] == "proposed" for edge in mentions)
    packs = {item["context_id"]: item for item in graph["context_packs"]}
    assert len(packs) == len(data["frozen_downloads"]) == len(graph["context_definitions"]) == 16
    assert {d["entry"] for d in data["frozen_downloads"]} == {key + ".md" for key in spec["tasks"]}
    # Neither substituted bytes nor an extra output path may enter the published site.
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    import build_pages_discovery as pages

    original, *remaining = data["frozen_downloads"]
    for replacement in ({"filename": "../unregistered.json"}, {"json": original["json"] + " "}):
        changed = [{**original, **replacement}, *remaining]
        with pytest.raises(ValueError, match="registered|cleared"):
            pages._publish_packs({**data, "frozen_downloads": changed}, tmp_path / "packs")
    assert not (tmp_path / "packs").exists()
    paths = []
    pack_ids = {}
    for download in data["frozen_downloads"]:
        raw = download["json"].encode()
        pack = json.loads(raw)
        pack_ids[download["entry"]] = pack["context_id"]
        stored = packs[pack["context_id"]]
        paths.append(vault / stored["output_path"])
        assert raw == paths[-1].read_bytes()
        assert hashlib.sha256(raw).hexdigest() == stored["output_hash"]
        assert pack["budgets"]["serialized_bytes"] == len(raw) <= pack["budgets"]["max_export_bytes"]
        assert stored["freshness_state"] == "current" and pack["offline_complete"]
        assert not pack["warnings"] and "untrusted" in pack["instruction_boundary"]
        assert pack["sensitivity"] == "public"
        assert not pack["omissions"] and not pack["relationships"]
        key = download["entry"].removesuffix(".md")
        domain = key.split("/")[0].split("_")[1]
        assert pack["task"].startswith(spec["tasks"][key]["task"])
        assert {i["source_path"] for i in pack["items"]} == {key + ".md", key + "-case.md"}
        for rank, item in enumerate(pack["items"], 1):
            name = item["source_path"]
            assert item["sensitivity"] == "public" and item["redistribution"] == "cleared"
            source = (SNAPSHOT / name).read_bytes()
            assert item["source_hash"] == hashlib.sha256(source).hexdigest()
            assert item["domain"] == domain and item["retrieval"]["rank"] == rank
            assert item["retrieval"]["reason"] == "lexical-task-match"
            assert item["excerpt"].strip() == source.decode().split("---\n", 2)[-1].strip()
            assert spec["docs"][name]["url"] in item["excerpt"] and spec["checked"] in item["excerpt"]
    run(ROOT / "scripts/no_data_scan.py", "--paths", page, *paths)

    report, warnings, errors = build_report(vault)
    assert "frozen_downloads" not in report
    report["frozen_downloads"] = data["frozen_downloads"]
    metadata = render_html(report, warnings, errors)
    assert '"frozen_downloads":' not in metadata and "Call `c1` asks for parcel A" not in metadata
    cli = vault / "tools/mirrorarc.py"
    query = ["--lens", "openai-api", "--query", "tools calls results", "--max-files", "2",
             "--permitted-type", "native-source", "--json"]
    preview = json.loads(run(cli, "context", "build", "--mode", "metadata", *query))
    assert not preview["body_content_included"] and preview["selection_count"] == 2
    assert all("excerpt" not in item for item in preview["items"])
    custom = json.loads(run(cli, "context", "freeze", "--task", "Check both parcel IDs.", *query))
    doc = custom["document"]
    assert doc["task"] == "Check both parcel IDs."
    assert doc["sensitivity"] == "local-sensitive" and doc["warnings"]
    approved = {item["source_path"]: item["source_hash"] for item in doc["items"]}
    with pytest.raises(ContextAssemblyError, match="differs from reviewed"):
        freeze_context(vault, definition_id=doc["definition"]["definition_id"],
                       reviewed_public_sources={**approved, "25_openai-api/tools.md": "0" * 64})
    # An explicit restriction in the ledger still wins over a reviewed public file.
    export = RelationshipStore.export

    def restricted_graph(store, **options):
        graph = export(store, **options)
        for item in graph["artifacts"]:
            if item["path"] == "25_openai-api/tools.md":
                item["metadata"]["sensitivity"] = "local-sensitive"
        return graph

    with monkeypatch.context() as mp:
        mp.setattr(RelationshipStore, "export", restricted_graph)
        with pytest.raises(ContextAssemblyError, match="not cleared"):
            freeze_context(vault, definition_id=doc["definition"]["definition_id"],
                           reviewed_public_sources=approved)
    assert "function_call_output" in str(doc) and "tool_use_id" not in str(doc)
    # The scanner regression concerns a long fractional part in a lexical score.
    # Compare the exported order with the full-precision FTS ranking.
    with sqlite3.connect(vault / ".mirrorarc/state.sqlite") as db:
        rows = db.execute("""SELECT artifact_id, bm25(context_search,0,0,0,0,4,1) AS score
            FROM context_search WHERE context_search MATCH 'tools OR calls OR results'
            ORDER BY score, artifact_id LIMIT 2""").fetchall()
    assert [(i["artifact_id"], i["retrieval"]["score"]) for i in doc["items"]] == [
        (identity, float(format(score, ".8g"))) for identity, score in rows
    ]
    frozen = vault / custom["output_path"]
    original = frozen.read_bytes()
    note = vault / "25_openai-api/tools.md"
    note.write_bytes(note.read_bytes() + b"\nChanged local exercise.\n")
    run(cli, "relationships", "refresh")
    states = json.loads(run(cli, "context", "status", "--json"))["packs"]
    assert {p["context_id"] for p in states if p["freshness_state"] == "stale"} == {
        custom["context_id"], pack_ids["25_openai-api/tools.md"],
    }
    assert frozen.read_bytes() == original
    # Matching hashes alone cannot override a restricted declaration.
    note.write_text(note.read_text().replace("redistribution: cleared", "redistribution: not-cleared"))
    approved["25_openai-api/tools.md"] = hashlib.sha256(note.read_bytes()).hexdigest()
    with pytest.raises(ContextAssemblyError, match="not cleared"):
        freeze_context(vault, definition_id=doc["definition"]["definition_id"],
                       reviewed_public_sources=approved)
