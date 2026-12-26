# SPDX-License-Identifier: AGPL-3.0-or-later
"""Exercise the exact public Pages pipeline against the pinned source snapshot."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from urllib.parse import urljoin
from xml.etree import ElementTree

import pytest


ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "examples" / "uswds"
BASE = "https://cz1993.github.io/MirrorArc/"
spec = importlib.util.spec_from_file_location("uswds_demo", ROOT / "scripts/prepare_uswds_demo.py")
assert spec is not None and spec.loader is not None
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


def test_public_staging_rejects_modified_sources_and_unregistered_paths(tmp_path: Path) -> None:
    records = json.loads((SOURCES / "sources.json").read_text())["documents"]
    path = "21_components/memorable-date.md"
    record = records[path]
    assert demo.read_source(SOURCES, path, record) == (SOURCES / path).read_bytes()
    with pytest.raises(ValueError, match="checksum"):
        demo.read_source(SOURCES, path, dict(record, markdown_sha256="0" * 64))
    with pytest.raises(ValueError, match="provenance"):
        demo.read_source(SOURCES, path, dict(record, url="https://example.org/"))
    for bad in ("../INDEX.md", "INDEX.md", "local/notes.md", "21_components/../notes.md"):
        with pytest.raises(ValueError, match="Unexpected"):
            demo.read_source(SOURCES, bad, record)
    (tmp_path / "21_components").symlink_to(SOURCES / "21_components", target_is_directory=True)
    with pytest.raises(ValueError, match="regular"):
        demo.read_source(tmp_path, path, record)


def check_field_guide(site: Path) -> None:
    home = (site / "index.html").read_text()
    assert '<title>MirrorArc | OpenAI &amp; Anthropic field guide</title>' in home
    assert 'data-start-task="25_openai-api/tools.md"' in home
    assert 'href="./benchmarks/"' in home and 'href="./uswds/"' in home
    assert 'data-previous="./uswds/"' in home
    assert "Does a birthday field need a calendar?" not in home
    assert "OpenAI" in (site / "llms.txt").read_text()
    root = ROOT / "examples/product-guides"
    catalog = json.loads((site / "catalog.json").read_text())
    registry = json.loads((root / "guides.json").read_bytes())
    assert catalog["document_count"] == 33 and catalog["homepage"] == BASE
    data = json.loads(home.split('id="mirrorarc-catalog-data">', 1)[1].split("</script>", 1)[0])
    assert set(data["document_content"]) == set(registry["docs"]) | {"INDEX.md"}
    downloads = {row["filename"]: row["json"].encode() for row in data["frozen_downloads"]}
    assert len(downloads) == 16 and {p.name for p in (site / "packs").iterdir()} == set(downloads)
    for doc in catalog["documents"]:
        path = doc["path"]
        folder = site / doc["html_url"].removeprefix(BASE)
        assert (folder / "index.md").read_bytes() == (root / path).read_bytes()
        if path == "INDEX.md":
            assert "context_url" not in doc
            continue
        name = path.split("_", 1)[1].removesuffix(".md").removesuffix("-case").replace("/", "-") + ".json"
        assert doc["context_url"] == BASE + "packs/" + name
        assert doc["source_rights"] == "reference-only" and doc["license"] == "AGPL-3.0-or-later"
        article = (folder / "index.html").read_text()
        assert f'download href="../../packs/{name}"' in article and f'href="../../#open={path}"' in article
        assert '"citation":"' + registry["docs"][path]["url"] + '"' in article and "CC0" not in article
        raw = (site / "packs" / name).read_bytes()
        assert raw == downloads[name]
        pack = json.loads(raw)
        assert pack["sensitivity"] == "public" and not pack["warnings"]
        assert path in {item["source_path"] for item in pack["items"]}
        assert all(item["redistribution"] == "cleared" for item in pack["items"])


def test_pages_site_preserves_both_demos_and_proposed_line_evidence(tmp_path: Path) -> None:
    site = tmp_path / "site"
    env = dict(os.environ, PYTHON=sys.executable, PYTHONPATH=str(ROOT / "src"))
    subprocess.run([str(ROOT / "scripts/build_pages_demo.sh"), str(site)], cwd=ROOT, env=env,
                   check=True, timeout=240)
    check_field_guide(site)
    sources = json.loads((SOURCES / "sources.json").read_text())["documents"]
    assert set(sources) == {p.relative_to(SOURCES).as_posix() for p in SOURCES.glob("*/*.md")}
    home = (site / "uswds/index.html").read_text()
    assert 'href="../"' in home and 'data-previous=' not in home
    assert f'<link rel="canonical" href="{BASE}uswds/">' in home
    # The shared brand SVG carries the icon license into every standalone copy.
    notice = (ROOT / "NOTICE").read_text().split("Phosphor Icons\nCopyright", 1)[1]
    license_text = "Copyright" + notice.split("\n\nInspired by", 1)[0]
    for page in site.rglob("*.html"):
        html = page.read_text()
        assert license_text in html, page
        assert f'property="og:image" content="{BASE}assets/mirrorarc-share.jpg"' in html, page
        assert 'rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,' in html, page
    assert "Ontario" not in home and "U.S. Web Design System" in home
    assert "Does a birthday field need a calendar?" in home
    assert str(tmp_path) not in home
    catalog = json.loads((site / "uswds/catalog.json").read_text())
    assert catalog["homepage"] == BASE + "uswds/"
    assert catalog["document_count"] == 145
    urls = [node[0].text for node in ElementTree.parse(site / "sitemap.xml").getroot()]
    assert len(urls) == len(set(urls)) == 184
    assert all((site / url.removeprefix(BASE) / "index.html").is_file() for url in urls)
    assert BASE + "documents/21-components-memorable-date/" in urls
    assert BASE + "documents/index/" in urls
    assert 'href="../benchmarks/"' in home
    page = (site / "benchmarks" / "index.html").read_text()
    assert 'href="../"' in page and 'id="benchmark-data"' in page
    rows = json.loads(page.split('id="benchmark-data">', 1)[1].split("</script>", 1)[0])
    records = json.loads((ROOT / "docs/benchmarks/measurements.json").read_bytes())
    latest = list(records["wheels"])[-1]
    assert latest == "Fields" and "Fields build · 192 sessions" in page
    expected = [s for r in records["rounds"] if r["build"] == latest for s in r["sessions"]]
    assert len(rows) == len(expected) == 192
    tasks = json.loads((ROOT / "docs/benchmarks/tasks.json").read_bytes())
    assert {r["title"] for r in rows if r["fresh"]} == {t["title"] for t in tasks["interfaces"]["tasks"].values()}
    assert 'data-before="Selection" data-after="Fields"' in page
    prior = json.loads(page.split('data-after="Fields">', 1)[1].split("</script>", 1)[0])
    previous = [s for r in records["rounds"] if r["build"] == "Selection"
                for s in r["sessions"] if s["mode"] == "mcp"]
    assert len(previous) == len(prior) == 80
    assert all(r["mode"] == "mcp" for r in prior)
    assert {(r["title"], r["agent"], r["round"]) for r in prior} == {
        (r["title"], r["agent"], r["round"]) for r in rows if r["mode"] == "mcp" and not r["fresh"]
    }
    assert 'data-title="Webhook receiver mapping"' in page
    assert '<td>0/4</td><td><strong>4/4</strong>' in page
    assert '<td>24/24</td><td><strong>24/24</strong>' in page
    assert '<td>148/160</td><td><strong>148/160</strong>' in page
    assert '<td>522/624</td><td><strong>529/624</strong>' in page
    for row, saved in zip(rows + prior, expected + previous):
        assert set(row) == {"agent", "mode", "round", "title", "fresh", "checks", "calls", "prefix", "tokens", "ms"}
        assert row["calls"] == saved["web_calls"] and row["checks"] == saved["correct"]
        assert row["ms"] == saved["elapsed_ms"] and row["prefix"] == saved["prefix"]
        assert row["tokens"] == saved["main_input"] - saved["cache_reads"] + saved["main_output"] + saved["helper_uncached"]
    for chart in ("overview.svg", "summary.svg"):
        assert (site / "benchmarks" / chart).read_bytes() == (ROOT / "docs/benchmarks" / chart).read_bytes()
    assert {p.name for p in (site / "assets").iterdir()} == {
        "mirrorarc-index-tutorial.jpg", "mirrorarc-relationship-map.jpg", "mirrorarc-agent-context.jpg",
        "mirrorarc-share.jpg",
    }
    assert "USWDS" in (site / "uswds/llms.txt").read_text()
    data = json.loads(home.split('id="mirrorarc-catalog-data">', 1)[1].split("</script>", 1)[0])
    content = data["document_content"]
    assert not data["errors"] and not data["warnings"] and not data["hidden_counts"]["total"]
    assert set(content) == set(sources) | {"INDEX.md"}
    assert {doc["path"] for doc in catalog["documents"]} == set(content)
    for doc in catalog["documents"]:
        path = doc["path"]
        assert not doc["truncated"] and not content[path]["truncated"]
        assert doc["html_url"].startswith(BASE)
        folder = site / doc["html_url"].removeprefix(BASE)
        article = (folder / "index.html").read_text()
        raw = (folder / "index.md").read_bytes()
        assert raw == (SOURCES / path).read_bytes() == content[path]["text"].encode()
        assert doc["markdown_url"] == urljoin(doc["html_url"], "index.md")
        assert f'href="../../uswds/#map={path}"' in article
        if path in sources:
            assert doc["license"] == "CC0-1.0"
            assert doc["source_url"] == sources[path]["url"]
            assert '"license":"https://creativecommons.org/publicdomain/zero/1.0/"' in article
            assert '"isBasedOn":"' + sources[path]["url"] + '"' in article
            assert hashlib.sha256(raw).hexdigest() == sources[path]["markdown_sha256"]
    graph = data["knowledge_projection"]
    paths = {item["artifact_id"]: item["path"] for item in graph["artifacts"]}
    mentions = [e for e in graph["relationships"] if e["relationship_type"] == "MENTIONS"]
    assert len(mentions) == 278
    pairs = set()
    for edge in mentions:
        assert edge["state"] == "proposed" and not edge["reviews"]
        source, target = paths[edge["source_artifact_id"]], paths[edge["target_artifact_id"]]
        assert edge["source_hash"] == sources[source]["markdown_sha256"]
        assert edge["target_hash"] == sources[target]["markdown_sha256"]
        anchor, = edge["evidence"]
        assert anchor["selector_type"] == "line" and anchor["source_hash"] == edge["source_hash"]
        line = content[source]["text"].splitlines()[int(anchor["selector_value"]) - 1]
        assert any(link[1] + ".md" == target and hashlib.sha256(link[0].encode()).hexdigest()
                   == anchor["excerpt_sha256"] for link in demo.LINK.finditer(line))
        pairs.add((source, target))
    assert len(pairs) == len(mentions)
    assert ("23_patterns/create-a-user-profile-date-of-birth.md", "21_components/memorable-date.md") in pairs
    assert ("21_components/memorable-date.md", "22_accessibility-tests/memorable-date-accessibility-tests.md") in pairs
    assert not list(site.rglob("*.sqlite*"))
