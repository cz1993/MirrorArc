# SPDX-License-Identifier: AGPL-3.0-or-later
"""Contracts for the generated, self-contained workspace and public template."""
import base64
from html.parser import HTMLParser
import json
import re

from mirrorarc.catalog_explorer import render_catalog_explorer


class Controls(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
        self.external_assets = []
        self.search = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            identity = attributes["id"]
            assert identity not in self.ids
            self.ids[identity] = attributes
        if tag in {"script", "img", "link"} and ("src" in attributes or "href" in attributes):
            self.external_assets.append(attributes)
        if tag == "input" and attributes.get("type") == "search":
            self.search.append(attributes["id"])


def test_portable_catalog_has_single_search_and_offline_assets():
    html = render_catalog_explorer({}, [], [])
    controls = Controls()
    controls.feed(html)
    assert "Copyright (c) 2020 Phosphor Icons" in html
    assert "Permission is hereby granted, free of charge" in html
    assert "CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE." in html
    assert not controls.external_assets
    assert controls.search == ["global-search-input"]
    assert controls.ids["global-search-input"]["aria-keyshortcuts"] == "Control+K Meta+K"
    assert {"record-list", "help-dialog", "guide-button", "back", "filter-popover",
            "switch-graph", "graph-list", "graph-structure", "inspector-close",
            "reset-search", "download-json", "download-md"} <= controls.ids.keys()
    assert "aria-label=\"Pin inspector\"" not in html
    assert "data:image/jpeg;base64," in html and "__COVER__" not in html
    cover = re.search(r'data:image/jpeg;base64,([^"]+)"', html).group(1)
    assert base64.b64decode(cover, validate=True).startswith(b"\xff\xd8\xff")
    assert "img-src data:" in html and "default-src 'none'" in html
    assert "Metadata only" in html and "Paths + metadata only" in html
    assert "mirrorarc context freeze --help" in html


def test_titles_and_omitted_rows_remain_data_in_workspace():
    label = 'Example $profile </script><img src="bad" onerror="alert(1)">'
    report = {
        "profile": {"name": label},
        "curated_items": [{"title": label, "path": "one.md"}, {"title": "hidden", "path": "two.md"}],
    }
    html = render_catalog_explorer(report, [], [], max_items=1)
    assert label not in html and "&lt;/script&gt;&lt;img" in html
    payload = json.loads(re.search(r'id="mirrorarc-catalog-data">(.*?)</script>', html, re.S).group(1))
    assert payload["curated_items"] == report["curated_items"][:1]
    assert payload["hidden_counts"]["total"] == 1
    assert payload["document_content_included"] is False
    controls = Controls()
    controls.feed(html)
    assert not controls.external_assets
    assert "public-routes" not in controls.ids
