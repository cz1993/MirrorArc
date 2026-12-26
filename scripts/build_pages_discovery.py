#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Build a crawlable discovery layer around the public Pages demo portal."""
from __future__ import annotations

import argparse
import base64
import hashlib
from dataclasses import dataclass
from datetime import date, datetime
from html import escape
import json
from pathlib import Path
import re
import shutil
from typing import Any
from urllib.parse import quote, urljoin

import yaml

import report_docs_mcp as benchmark


CATALOG_DATA_RE = re.compile(
    r'<script type="application/json" id="mirrorarc-catalog-data">(.*?)</script>',
    re.DOTALL,
)
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.DOTALL)
WIKI_LINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
MARKDOWN_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
CC0_URL = "https://creativecommons.org/publicdomain/zero/1.0/"
PROJECT_DESCRIPTION = (
    "MirrorArc keeps Office files, PDFs and GitHub repositories in sync with local Markdown mirrors. "
    "Follow the links between records and export cited context for an AI agent."
)
REPOSITORY_URL = "https://github.com/cz1993/MirrorArc"


@dataclass(frozen=True)
class Demo:
    label: str
    path: str
    description: str
    notice: str

    @property
    def root(self) -> str:
        return "../" if self.path else "./"


GUIDES = Demo(
    "OpenAI & Anthropic field guide", "",
    "Choose from 16 tasks for ChatGPT, Claude, Codex, Claude Code and both APIs. "
    "Check a practice against its test case and download the JSON context for your agent.",
    "MirrorArc wrote these exercises. The publisher pages are linked for reference only.",
)
USWDS = Demo(
    "U.S. Web Design System", "uswds/",
    "Explore 144 linked U.S. Web Design System pages in MirrorArc. Follow a design decision "
    "from a form pattern to a component, its accessibility tests and the original guidance.",
    "USWDS extracts are provided under CC0. MirrorArc wrote the guide. No government endorsement is implied.",
)


@dataclass(frozen=True)
class DiscoveryDocument:
    path: str
    title: str
    slug: str
    markdown: str
    body: str
    metadata: dict[str, Any]
    description: str
    truncated: bool


def _json_for_script(value: object) -> str:
    return (
        json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        .replace("&", "\\u0026")
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def _catalog_payload(catalog_html: str) -> dict[str, Any]:
    match = CATALOG_DATA_RE.search(catalog_html)
    if not match:
        raise ValueError("catalog HTML does not contain MirrorArc catalog data")
    payload = json.loads(match.group(1))
    if not isinstance(payload, dict):
        raise ValueError("catalog data must be a JSON object")
    return payload


def _frontmatter(markdown: str) -> tuple[dict[str, Any], str]:
    match = FRONTMATTER_RE.match(markdown.replace("\r\n", "\n").replace("\r", "\n"))
    if not match:
        return {}, markdown
    loaded = yaml.safe_load(match.group(1)) or {}
    metadata = loaded if isinstance(loaded, dict) else {}
    return metadata, markdown[match.end() :]


def _slugify(value: str) -> str:
    normalized = value.lower().replace("_", "-").replace("/", "-")
    normalized = re.sub(r"[^a-z0-9]+", "-", normalized).strip("-")
    return normalized or "document"


def _plain_text(markdown: str) -> str:
    _, body = _frontmatter(markdown)
    # Start summaries with the actual guidance, omitting the repeated attribution line.
    body = re.sub(r"^> \[USWDS original\].*$", "", body, flags=re.MULTILINE)
    body = re.sub(r"^\s*# [^\n]+", "", body, count=1)
    text = re.sub(r"```.*?```", " ", body, flags=re.DOTALL)
    text = WIKI_LINK_RE.sub(lambda match: match.group(2) or match.group(1), text)
    text = MARKDOWN_LINK_RE.sub(lambda match: match.group(1), text)
    text = re.sub(r"^\s{0,3}#{1,6}\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"[*_`>|~-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def _description(markdown: str) -> str:
    text = _plain_text(markdown)
    if len(text) <= 158:
        return text or SITE_DESCRIPTION
    shortened = text[:158].rsplit(" ", 1)[0].rstrip(" ,.;:")
    return f"{shortened}…"


def _date_text(value: object) -> str:
    if isinstance(value, (date, datetime)):
        return value.isoformat()[:10]
    text = str(value or "")
    return text[:10] if re.fullmatch(r"\d{4}-\d{2}-\d{2}.*", text) else ""


def _documents(payload: dict[str, Any], demo: Demo) -> list[DiscoveryDocument]:
    raw_content = payload.get("document_content", {})
    if not isinstance(raw_content, dict) or "INDEX.md" not in raw_content:
        raise ValueError("content-enabled catalog must include INDEX.md")

    used_slugs: set[str] = set()
    documents: list[DiscoveryDocument] = []
    for path in sorted(raw_content, key=lambda value: (value != "INDEX.md", value.lower())):
        content = raw_content[path]
        if not isinstance(content, dict) or not isinstance(content.get("text"), str):
            continue
        markdown = content["text"]
        metadata, body = _frontmatter(markdown)
        title = str(metadata.get("title") or Path(path).stem).strip()
        # Reserve /documents/index/ and all existing article URLs for the USWDS archive.
        slug_base = "field-guide" if demo == GUIDES and path == "INDEX.md" else _slugify(path.removesuffix(".md"))
        slug = slug_base
        counter = 2
        while slug in used_slugs:
            slug = f"{slug_base}-{counter}"
            counter += 1
        used_slugs.add(slug)
        documents.append(
            DiscoveryDocument(
                path=path,
                title=title,
                slug=slug,
                markdown=markdown,
                body=body,
                metadata=metadata,
                description=_description(markdown),
                truncated=bool(content.get("truncated", False)),
            )
        )
    return documents


def _aliases(documents: list[DiscoveryDocument]) -> dict[str, DiscoveryDocument]:
    aliases: dict[str, DiscoveryDocument] = {}
    for document in documents:
        values = {
            document.path,
            document.path.removesuffix(".md"),
            Path(document.path).stem,
            document.title,
        }
        for value in values:
            aliases.setdefault(value.strip().replace("\\", "/").lower(), document)
    return aliases


def _document_url(base_url: str, document: DiscoveryDocument) -> str:
    return urljoin(base_url, f"documents/{document.slug}/")


def _raw_document_url(base_url: str, document: DiscoveryDocument) -> str:
    return urljoin(base_url, f"documents/{document.slug}/index.md")


def _resolve_wiki(target: str, aliases: dict[str, DiscoveryDocument]) -> DiscoveryDocument | None:
    normalized = target.strip().replace("\\", "/").removesuffix(".md").lower()
    return aliases.get(normalized) or aliases.get(Path(normalized).stem)


def _safe_external_href(value: str) -> str:
    href = value.strip()
    return href if re.match(r"^https?://", href, flags=re.IGNORECASE) else ""


def _render_inline(value: str, aliases: dict[str, DiscoveryDocument], base_url: str) -> str:
    tokens: list[str] = []

    def token(markup: str) -> str:
        placeholder = f"MIRRORARCSTATIC{len(tokens)}END"
        tokens.append(markup)
        return placeholder

    work = re.sub(
        r"`([^`]+)`",
        lambda match: token(f"<code>{escape(match.group(1))}</code>"),
        value,
    )

    def wiki_markup(match: re.Match[str]) -> str:
        target = match.group(1).strip()
        label = (match.group(2) or target).strip()
        document = _resolve_wiki(target, aliases)
        if not document:
            return escape(label)
        return token(
            f'<a href="{escape(_document_url(base_url, document), quote=True)}">{escape(label)}</a>'
        )

    work = WIKI_LINK_RE.sub(wiki_markup, work)

    def markdown_link(match: re.Match[str]) -> str:
        label, href_value = match.group(1), match.group(2)
        href = _safe_external_href(href_value)
        if href:
            return token(f'<a href="{escape(href, quote=True)}">{escape(label)}</a>')
        document = _resolve_wiki(href_value, aliases)
        if document:
            return token(
                f'<a href="{escape(_document_url(base_url, document), quote=True)}">{escape(label)}</a>'
            )
        return f"{label} ({href_value})"

    work = MARKDOWN_LINK_RE.sub(markdown_link, work)
    rendered = escape(work)
    rendered = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", rendered)
    rendered = re.sub(r"__([^_]+)__", r"<strong>\1</strong>", rendered)
    rendered = re.sub(r"(^|\s)\*([^*]+)\*(?=\s|$|[.,;:!?])", r"\1<em>\2</em>", rendered)
    rendered = re.sub(
        r"MIRRORARCSTATIC(\d+)END",
        lambda match: tokens[int(match.group(1))] if int(match.group(1)) < len(tokens) else "",
        rendered,
    )
    return rendered


def _table_cells(row: str) -> list[str]:
    return [cell.strip() for cell in row.strip().strip("|").split("|")]


def render_markdown(markdown: str, aliases: dict[str, DiscoveryDocument], base_url: str) -> str:
    """Render the same safe Markdown subset used by the interactive explorer."""
    _, body = _frontmatter(markdown)
    lines = body.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    output: list[str] = []
    paragraph: list[str] = []
    list_type = ""
    in_code = False
    code_lines: list[str] = []

    def flush_paragraph() -> None:
        if paragraph:
            output.append(f"<p>{_render_inline(' '.join(paragraph), aliases, base_url)}</p>")
            paragraph.clear()

    def close_list() -> None:
        nonlocal list_type
        if list_type:
            output.append(f"</{list_type}>")
            list_type = ""

    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("```"):
            flush_paragraph()
            close_list()
            if in_code:
                output.append(f"<pre><code>{escape(chr(10).join(code_lines))}</code></pre>")
                code_lines.clear()
            in_code = not in_code
            index += 1
            continue
        if in_code:
            code_lines.append(line)
            index += 1
            continue
        if not line.strip():
            flush_paragraph()
            close_list()
            index += 1
            continue
        heading = re.match(r"^(#{1,4})\s+(.+)$", line)
        if heading:
            flush_paragraph()
            close_list()
            level = len(heading.group(1))
            output.append(f"<h{level}>{_render_inline(heading.group(2), aliases, base_url)}</h{level}>")
            index += 1
            continue
        if (
            "|" in line
            and index + 1 < len(lines)
            and re.match(r"^\s*\|?\s*:?-{3,}", lines[index + 1])
        ):
            flush_paragraph()
            close_list()
            header = _table_cells(line)
            index += 2
            rows: list[list[str]] = []
            while index < len(lines) and "|" in lines[index] and lines[index].strip():
                rows.append(_table_cells(lines[index]))
                index += 1
            output.append(
                "<table><thead><tr>"
                + "".join(f"<th>{_render_inline(cell, aliases, base_url)}</th>" for cell in header)
                + "</tr></thead><tbody>"
                + "".join(
                    "<tr>"
                    + "".join(f"<td>{_render_inline(cell, aliases, base_url)}</td>" for cell in row)
                    + "</tr>"
                    for row in rows
                )
                + "</tbody></table>"
            )
            continue
        bullet = re.match(r"^\s*[-*+]\s+(.+)$", line)
        ordered = re.match(r"^\s*\d+[.)]\s+(.+)$", line)
        if bullet or ordered:
            flush_paragraph()
            next_type = "ol" if ordered else "ul"
            if list_type and list_type != next_type:
                close_list()
            if not list_type:
                list_type = next_type
                output.append(f"<{list_type}>")
            match = ordered or bullet
            assert match is not None
            output.append(f"<li>{_render_inline(match.group(1), aliases, base_url)}</li>")
            index += 1
            continue
        if re.match(r"^>\s?", line):
            flush_paragraph()
            close_list()
            quote_lines = [re.sub(r"^>\s?", "", line).strip()]
            index += 1
            while index < len(lines) and lines[index].strip():
                next_line = lines[index]
                if re.match(r"^(#{1,4})\s+|^```|^\s*[-*+]\s+|^\s*\d+[.)]\s+", next_line):
                    break
                quote_lines.append(re.sub(r"^>\s?", "", next_line).strip())
                index += 1
            output.append(
                f"<blockquote>{_render_inline(' '.join(quote_lines), aliases, base_url)}</blockquote>"
            )
            continue
        if re.match(r"^\s*([-*_])(?:\s*\1){2,}\s*$", line):
            flush_paragraph()
            close_list()
            output.append("<hr>")
            index += 1
            continue
        paragraph.append(line.strip())
        index += 1

    if in_code and code_lines:
        output.append(f"<pre><code>{escape(chr(10).join(code_lines))}</code></pre>")
    flush_paragraph()
    close_list()
    return "".join(output)


def _without_leading_title(markdown: str, title: str) -> str:
    _, body = _frontmatter(markdown)
    lines = body.splitlines()
    for index, line in enumerate(lines):
        if not line.strip():
            continue
        heading = re.match(r"^#\s+(.+)$", line.strip())
        if heading and heading.group(1).strip().lower() == title.strip().lower():
            del lines[index]
        break
    return "\n".join(lines)


MARK = (Path(__file__).resolve().parents[1] / "src/mirrorarc/catalog_assets/mark.svg").read_text(encoding="utf-8")
# Use the same artwork in browser tabs. The full license remains in every page header.
_ICON = re.sub(r"<!--.*?-->", "", MARK, flags=re.S)
FAVICON = base64.b64encode(_ICON.encode("utf-8")).decode("ascii")
STATIC_CSS = """
:root{color-scheme:light;--canvas:#faf9f6;--panel:#fff;--ink:#20253f;--muted:#60657a;--line:#dce2e7;--navy:#1c2240;--teal:#36447a;--soft:#edf0fa;font-family:Inter,ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}

*{box-sizing:border-box}
body{margin:0;background:var(--canvas);color:var(--ink);font-size:16px;line-height:1.65}
a{color:var(--teal)}
header{background:var(--navy)}
.topbar{width:min(1120px,calc(100% - 32px));margin:auto;min-height:64px;display:flex;align-items:center;gap:20px}
.brand-mark{width:36px;height:36px}
.brand{display:flex;align-items:center;gap:10px;font-size:23px;letter-spacing:-.7px;font-weight:680;color:white;text-decoration:none}
.spacer{flex:1}
.topbar nav{display:flex;gap:8px 20px;flex-wrap:wrap}
.topbar nav a{color:white;font-size:14px;text-decoration:none;font-weight:550;padding:8px 0}
.topbar a:hover,.document-list a:hover{text-decoration:underline;text-underline-offset:4px}
.page{width:min(900px,calc(100% - 32px));margin:42px auto 72px}
.eyebrow{color:var(--teal);font-size:13px;font-weight:750;text-transform:uppercase;letter-spacing:.08em}
.lede{font-size:19px;color:var(--muted)}
h1,h2,h3,h4{color:var(--navy);line-height:1.2}
h1{font:500 clamp(34px,6vw,58px)/1.1 Georgia,serif;letter-spacing:-.043em;overflow-wrap:anywhere}
.page{overflow-wrap:anywhere}
.eyebrow{color:#a6391c}
a:focus-visible{outline:3px solid #e46239;outline-offset:4px}
h2{margin-top:2em;font-size:28px}
h3{margin-top:1.65em}
code,pre{font-family:"SFMono-Regular",Consolas,monospace}
code{background:#eef2f4;padding:.1em .35em;border-radius:4px}
pre{overflow:auto;padding:18px;border:1px solid var(--line);border-radius:8px;background:#f3f6f7}
blockquote{margin:24px 0;padding:14px 18px;border-left:4px solid var(--teal);background:var(--soft)}
table{display:block;max-width:100%;overflow:auto;border-collapse:collapse}
th,td{padding:9px 12px;border:1px solid var(--line);text-align:left}
.meta{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 28px}
.chip{padding:4px 9px;border:1px solid var(--line);border-radius:999px;background:var(--panel);color:var(--muted);font-size:13px}
.actions{display:flex;flex-wrap:wrap;gap:12px;margin:24px 0 36px}
.button{display:inline-flex;align-items:center;min-height:42px;padding:0 16px;border:1px solid var(--navy);border-radius:6px;background:var(--navy);color:#fff;text-decoration:none;font-weight:700}
.button.secondary{background:#fff;color:var(--navy);border-color:var(--line)}
.notice{margin:28px 0;padding:16px 18px;border:1px solid #d4d9e8;border-radius:8px;background:var(--soft)}
.document-list{list-style:none;padding:0}
.document-list li{margin:0;padding:18px 0;border-bottom:1px solid var(--line)}
.document-list a{font-size:18px;font-weight:720;text-decoration:none}
.document-list p{margin:5px 0;color:var(--muted)}
.project h1{margin:14px 0 18px;max-width:770px;text-wrap:balance}
.project .lede{max-width:760px;margin:0 0 22px}
.project h2{font-weight:680;letter-spacing:-.025em;margin:44px 0 10px}
.project .figure{display:block;background:#faf8f3;border:1px solid var(--line);border-radius:14px;margin:26px 0}
.project .figure:hover{border-color:var(--teal)}
.project .figure img{display:block;width:100%;border-radius:inherit}
.project .figure>span,.project .figure strong{display:none}
@media(max-width:700px){
.project .figure{padding:16px;text-decoration:none;font-variant-numeric:tabular-nums}
.project .figure img{display:none}
.project .figure>span{display:block;color:var(--muted);font-size:14px}
.project .figure strong{display:flex;gap:12px;justify-content:space-between;margin-top:10px}
.project .figure strong span{color:#08766b}
}
.project p{max-width:76ch}
.screenshot{display:block;width:100%;border:1px solid var(--line);border-radius:10px;margin:20px 0 32px}
footer{margin-top:60px;padding-top:22px;border-top:1px solid var(--line);color:var(--muted);font-size:14px}
@media(max-width:620px){.topbar{align-items:flex-start;flex-wrap:wrap;padding:14px 0}
.topbar{gap:8px}.topbar nav{width:100%;gap:6px 14px}.topbar nav a{font-size:13px}
.page{margin-top:28px}
h1{font-size:36px}
}
"""


def _meta_tags(base_url: str, *, title: str, description: str, canonical: str, page_type: str) -> str:
    preview = escape(urljoin(base_url, "assets/mirrorarc-share.jpg"), quote=True)
    alt = "MirrorArc · Source-linked context for people and AI agents"
    values = {
        "title": title,
        "description": description,
        "canonical": canonical,
        "type": page_type,
    }
    return "".join(
        [
            f'<meta name="description" content="{escape(values["description"], quote=True)}">\n',
            '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">\n',
            f'<link rel="canonical" href="{escape(values["canonical"], quote=True)}">\n',
            '<meta name="theme-color" content="#1c2240">\n',
            f'<meta property="og:type" content="{escape(values["type"], quote=True)}">\n',
            f'<meta property="og:site_name" content="MirrorArc">\n',
            f'<meta property="og:title" content="{escape(values["title"], quote=True)}">\n',
            f'<meta property="og:description" content="{escape(values["description"], quote=True)}">\n',
            f'<meta property="og:url" content="{escape(values["canonical"], quote=True)}">\n',
            f'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,{FAVICON}">\n',
            f'<meta property="og:image" content="{preview}">\n',
            '<meta property="og:image:width" content="1200">\n',
            '<meta property="og:image:height" content="630">\n',
            f'<meta property="og:image:alt" content="{alt}">\n',
            '<meta name="twitter:card" content="summary_large_image">\n',
            f'<meta name="twitter:image" content="{preview}">\n',
            f'<meta name="twitter:image:alt" content="{alt}">\n',
            f'<meta name="twitter:title" content="{escape(values["title"], quote=True)}">\n',
            f'<meta name="twitter:description" content="{escape(values["description"], quote=True)}">\n',
        ]
    )


def _static_document_page(
    document: DiscoveryDocument,
    aliases: dict[str, DiscoveryDocument],
    base_url: str,
    demo: Demo,
    pack: str | None,
) -> str:
    canonical = _document_url(base_url, document)
    title = f"{document.title} | MirrorArc"
    metadata = document.metadata
    structured = {
        "@context": "https://schema.org",
        "@type": "TechArticle",
        "headline": document.title,
        "description": document.description,
        "url": canonical,
        "isPartOf": {"@type": "WebSite", "name": "MirrorArc", "url": base_url},
        "author": {"@type": "Organization", "name": str(metadata.get("owner") or "MirrorArc Example")},
        "license": f"{REPOSITORY_URL}/blob/main/LICENSE",
    }
    if metadata.get("license") == "CC0-1.0":
        structured["license"] = CC0_URL
        structured["isBasedOn"] = metadata["source_url"]
    elif metadata.get("source_url"):
        structured["citation"] = metadata["source_url"]
    workspace = "../../" + demo.path
    updated = _date_text(metadata.get("updated"))
    created = _date_text(metadata.get("created"))
    if updated:
        structured["dateModified"] = updated
    if created:
        structured["datePublished"] = created

    chips = [
        str(metadata.get("domain") or "documentation"),
        str(metadata.get("type") or "note"),
        str(metadata.get("status") or "public example"),
    ]
    body = render_markdown(_without_leading_title(document.markdown, document.title), aliases, base_url)
    truncation = (
        '<div class="notice">This long record was truncated in the portable catalog. '
        "Use the repository source for the complete file.</div>"
        if document.truncated
        else ""
    )
    return "".join(
        [
            "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n",
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n',
            '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; style-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'">\n',
            _meta_tags(base_url, title=title, description=document.description, canonical=canonical, page_type="article"),
            f'<link rel="alternate" type="text/markdown" href="{escape(_raw_document_url(base_url, document), quote=True)}">\n',
            f"<title>{escape(title)}</title>\n",
            f'<script type="application/ld+json">{_json_for_script(structured)}</script>\n',
            f"<style>{STATIC_CSS}</style>\n</head>\n<body>\n",
            '<header><div class="topbar"><a class="brand" href="../../">' + MARK + 'MirrorArc</a><span class="spacer"></span><nav>',
            '<a href="../../project/">Project</a><a href="../../benchmarks/">Benchmark</a>',
            f'<a href="{workspace}documents/">Documentation</a><a href="{workspace}">Interactive portal</a>',
            f'<a href="{REPOSITORY_URL}">GitHub</a></nav></div></header>',
            '<main class="page"><p class="eyebrow">Public evidence document</p>',
            f"<h1>{escape(document.title)}</h1><p class=\"lede\">{escape(document.description)}</p>",
            '<div class="meta">',
            "".join(f'<span class="chip">{escape(chip)}</span>' for chip in chips),
            f'<span class="chip">{escape(document.path)}</span></div>',
            f'<div class="actions"><a class="button" href="{workspace}#open={quote(document.path)}">Open in workspace</a>',
            f'<a class="button secondary" download href="../../packs/{pack}">Download agent context</a>' if pack else "",
            f'<a class="button secondary" href="{workspace}#map={quote(document.path)}">Explore relationships</a>',
            f'<a class="button secondary" href="{escape(_raw_document_url(base_url, document), quote=True)}">Read Markdown</a></div>',
            '<article class="markdown-body">',
            body,
            truncation,
            "</article>",
            f'<footer>Independent MirrorArc demo. {escape(demo.notice)}</footer>',
            "</main>\n</body>\n</html>\n",
        ]
    )


def _documents_index_page(documents: list[DiscoveryDocument], base_url: str, demo: Demo) -> str:
    canonical = urljoin(base_url, demo.path + "documents/")
    description = demo.description
    title = f"MirrorArc | {demo.label} documentation index"
    root = "../../" if demo.path else "../"
    items = "".join(
        f'<li><a href="{escape(_document_url(base_url, document), quote=True)}">{escape(document.title)}</a>'
        f'<p>{escape(document.description)}</p><span class="chip">{escape(document.path)}</span></li>'
        for document in documents
    )
    structured = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": title,
        "description": description,
        "url": canonical,
        "hasPart": [
            {"@type": "TechArticle", "name": document.title, "url": _document_url(base_url, document)}
            for document in documents
        ],
    }
    return "".join(
        [
            "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n",
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n',
            '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; style-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'">\n',
            _meta_tags(
                base_url, title=title,
                description=description,
                canonical=canonical,
                page_type="website",
            ),
            f"<title>{escape(title)}</title>\n",
            f'<script type="application/ld+json">{_json_for_script(structured)}</script>\n',
            f"<style>{STATIC_CSS}</style>\n</head>\n<body>\n",
            '<header><div class="topbar"><a class="brand" href="../">' + MARK + 'MirrorArc</a><span class="spacer"></span><nav>',
            f'<a href="{root}project/">Project</a><a href="{root}benchmarks/">Benchmark</a><a href="../">Interactive portal</a>',
            '<a href="../../documents/">Product guides</a>' if demo == USWDS else '<a href="../uswds/documents/">USWDS</a>',
            f'<a href="{REPOSITORY_URL}">GitHub</a></nav></div></header>',
            f'<main class="page"><p class="eyebrow">{escape(demo.label)}</p>',
            '<h1>Documentation index</h1>',
            f'<p class="lede">{escape(description)}</p>',
            f'<p>{len(documents)} public Markdown records are available as semantic HTML and raw Markdown.</p>',
            f'<ul class="document-list">{items}</ul>',
            '<footer>Built from the provenance-documented public example only. Private MirrorArc vaults remain local.</footer>',
            "</main>\n</body>\n</html>\n",
        ]
    )


def _project_page(base_url: str, records: dict) -> str:
    _, sessions, count, calls = benchmark.latest_web_calls(records)
    summary = " · ".join(f"{agent} {a} → {b}" for agent, (a, b) in zip(benchmark.AGENTS.values(), calls))
    canonical = urljoin(base_url, "project/")
    title = "MirrorArc: Open-Source AI Documentation and Knowledge Graph Toolkit"
    structured = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": title,
                "description": PROJECT_DESCRIPTION,
                "url": canonical,
                "isPartOf": {"@type": "WebSite", "name": "MirrorArc", "url": base_url},
            },
            {
                "@type": "SoftwareSourceCode",
                "name": "MirrorArc",
                "description": PROJECT_DESCRIPTION,
                "url": canonical,
                "codeRepository": REPOSITORY_URL,
                "programmingLanguage": "Python",
                "runtimePlatform": "Python 3.11+",
                "license": f"{REPOSITORY_URL}/blob/main/LICENSE",
            },
        ],
    }
    return "".join(
        [
            '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n',
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n',
            '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src \'self\' data:; style-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'">\n',
            _meta_tags(
                base_url, title=title,
                description=PROJECT_DESCRIPTION,
                canonical=canonical,
                page_type="website",
            ),
            f"<title>{escape(title)}</title>\n",
            f'<script type="application/ld+json">{_json_for_script(structured)}</script>\n',
            f"<style>{STATIC_CSS}</style>\n</head>\n<body>\n",
            '<header><div class="topbar"><a class="brand" href="../">' + MARK + 'MirrorArc</a><span class="spacer"></span><nav>',
            '<a href="../">Guides</a><a href="../documents/">Docs</a><a href="../benchmarks/">Benchmark</a>',
            f'<a href="{REPOSITORY_URL}">GitHub</a></nav></div></header>',
            '<main class="page project"><p class="eyebrow">MirrorArc · Open source · Python 3.11+</p>',
            '<h1>Give your agent evidence it can cite.</h1>',
            f'<p class="lede">{escape(PROJECT_DESCRIPTION)}</p>',
            '<div class="actions"><a class="button" href="../">Try the field guide</a>',
            f'<a class="button secondary" href="{REPOSITORY_URL}/blob/main/docs/DOCS_MCP.md">Connect the MCP server</a></div>',
            '<h2>What changes when an agent uses MirrorArc?</h2>',
            f'<p>We ran {count} documentation tasks in {sessions} sessions. Both agents had web access. '
            'Compare native web calls with web tools alone and with MirrorArc enabled. '
            'The counts exclude requests MirrorArc made to publishers.</p>',
            '<a class="figure" href="../benchmarks/">'
            f'<img src="../benchmarks/summary.svg" alt="Native web calls · {summary}">'
            '<span>Native web calls, web only → with MCP</span>'
            + "".join(f'<strong>{agent}<span>{a} → {b}</span></strong>'
                      for agent, (a, b) in zip(benchmark.AGENTS.values(), calls)) + '</a>',
            '<p>Inspect accuracy, uncached tokens and time on <a href="../benchmarks/?set=new">new tasks</a> '
            'or <a href="../benchmarks/?compare=builds">compare the two MCP builds</a>.</p>',
            '<a class="button" href="../benchmarks/">Explore the MCP benchmark</a>',
            '<h2>From an original file to a cited answer</h2>',
            '<ol><li><strong>Preserve the original.</strong> Create a Markdown mirror for an Office file or PDF. '
            'Keep native Markdown in place.</li><li><strong>Trace the evidence.</strong> Follow links between '
            'records. Check the source, hash and review status before sharing.</li>'
            '<li><strong>Export for a task.</strong> Package the relevant passages and citations once. '
            'When a source changes, refresh the affected mirrors and check for stale evidence.</li></ol>',
            '<h2 id="guides">Try the OpenAI &amp; Anthropic field guide</h2>',
            '<p>Two parcel lookups finish in reverse order. Which result belongs to each request? '
            'Open a practice, follow its test case and give your agent the same evidence.</p>',
            '<div class="actions"><a class="button" href="../#open=25_openai-api/tools.md">Try the OpenAI API example</a>'
            '<a class="button secondary" href="../#open=26_claude-api/tools.md">Try the Claude API example</a></div>',
            '<a href="../"><img class="screenshot" src="../assets/mirrorarc-index-tutorial.jpg" alt="Browse 16 practices in the OpenAI and Anthropic field guide"></a>',
            '<h2>Check what your agent will read</h2>',
            '<p>Expand <strong>Review task</strong> and download the JSON. Each package contains one practice, '
            'its fictional test case and links to the publisher pages. MirrorArc wrote the examples.</p>',
            '<a href="../#open=25_openai-api/tools.md"><img loading="lazy" class="screenshot" src="../assets/mirrorarc-agent-context.jpg" alt="Review the parcel request and download the two records as JSON"></a>',
            '<p>Use the <a href="../#map=25_openai-api/tools.md">relationship map</a> to trace the practice to the test case. '
            'For a larger collection, follow a birth date question through 144 pages of the '
            '<a href="../uswds/">U.S. Web Design System demo</a>.</p>',
            '<a href="../#map=25_openai-api/tools.md"><img loading="lazy" class="screenshot" src="../assets/mirrorarc-relationship-map.jpg" alt="Follow links from the function calling practice to its test case"></a>',
            f'<p><a href="{REPOSITORY_URL}/blob/main/examples/README.md#product-guides">Build the guide locally</a> · '
            f'<a href="{REPOSITORY_URL}/blob/main/docs/DOCS_MCP.md">Use the documentation MCP</a> · '
            f'<a href="{REPOSITORY_URL}/blob/main/examples/DATA_PROVENANCE.md">Check sources and rights</a></p>',
            '<h2>Test the live documentation tools</h2>',
            '<p>Use the read-only MCP server to find related passages in OpenAI and Anthropic guides. '
            'Try the <a href="../benchmarks/?compare=builds&amp;task=webhooks">webhook comparison</a>. '
            'The agent needs the event’s JSON <code>id</code> and the HTTP <code>webhook-id</code> header. '
            'Check the fixed replay to see whether one passage explains the connection.</p>',
            '<h2>Get started</h2>',
            '<pre><code>uvx --from git+https://github.com/cz1993/MirrorArc.git mirrorarc init --profile data-product ~/my-data-product</code></pre>',
            f'<p>MirrorArc is licensed under <a href="{REPOSITORY_URL}/blob/main/LICENSE">AGPL-3.0</a>. Read the source, installation guide, templates, tests, and roadmap in the <a href="{REPOSITORY_URL}">public GitHub repository</a>.</p>',
            '<footer>MirrorArc is an independent open-source project maintained by cz1993.</footer>',
            '</main>\n</body>\n</html>\n',
        ]
    )


def _homepage(
    catalog_html: str,
    index_document: DiscoveryDocument,
    aliases: dict[str, DiscoveryDocument],
    base_url: str,
    demo: Demo,
    has_packs: bool,
) -> str:
    title = f"MirrorArc | {demo.label}"
    workspace_url = urljoin(base_url, demo.path)
    structured = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "name": "MirrorArc",
                "alternateName": title,
                "url": workspace_url,
                "description": demo.description,
                "sameAs": REPOSITORY_URL,
            },
            {
                "@type": "SoftwareApplication",
                "name": "MirrorArc",
                "url": workspace_url,
                "description": demo.description,
                "applicationCategory": "DeveloperApplication",
                "operatingSystem": "Cross-platform",
                "isAccessibleForFree": True,
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "codeRepository": REPOSITORY_URL,
                "license": f"{REPOSITORY_URL}/blob/main/LICENSE",
            },
        ],
    }
    metadata = "".join(
        [
            _meta_tags(base_url, title=title, description=demo.description, canonical=workspace_url, page_type="website"),
            f'<link rel="alternate" type="text/markdown" href="{escape(urljoin(workspace_url, "INDEX.md"), quote=True)}" title="MirrorArc public demo index">\n',
            f'<link rel="sitemap" type="application/xml" href="{escape(urljoin(base_url, "sitemap.xml"), quote=True)}">\n',
            f'<script type="application/ld+json">{_json_for_script(structured)}</script>\n',
        ]
    )
    html = catalog_html.replace(
        "<title>MirrorArc Catalog Explorer</title>",
        f"<title>{escape(title)}</title>",
        1,
    )
    viewport = '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    if viewport not in html:
        raise ValueError("catalog HTML is missing the expected viewport metadata")
    html = html.replace(viewport, viewport + metadata, 1)
    # Hosted navigation is deliberately absent from portable catalogs.
    current = ' aria-current="page"'
    cover = '<div class="cover" id="cover">'
    nav = (
        f'<nav class="demo-nav" aria-label="Demo"><a{current if demo == GUIDES else ""} href="{demo.root}"><span class="guide-label">Product </span>guides</a>'
        f'<a href="{demo.root}benchmarks/">Benchmark</a>'
        f'<a{current if demo == USWDS else ""} href="{demo.root}uswds/">USWDS</a>'
        f'<a data-project href="{demo.root}project/">About</a>'
        f'<a class="repository" href="{REPOSITORY_URL}">GitHub<span aria-hidden="true"> ↗</span></a></nav>'
    )
    html = html.replace(cover, nav + cover, 1)
    if has_packs:
        guide_button = re.search(r'<button [^>]*id="guide-button".*?</button>', html)
        if not guide_button or "25_openai-api/tools.md" not in aliases:
            raise ValueError("Missing the field guide entry point")
        html = html.replace(
            guide_button[0],
            '<p class="task-intro">Download a practice and its test case as one context package for your agent.</p>'
            '<div class="task-start"><button type="button" class="primary-button teal" id="try-example" '
            'data-start-task="25_openai-api/tools.md">Try a parcel lookup <span data-icon="right"></span></button>'
            + guide_button[0] + "</div>", 1,
        )

    body = render_markdown(
        _without_leading_title(index_document.markdown, index_document.title),
        aliases,
        base_url,
    )
    prerendered = "".join(
        [
            '<div class="document-view" id="document-view" data-prerendered="INDEX.md">',
            f'<article class="document-sheet"><p class="doc-eyebrow">{escape(demo.label)} · Workspace guide</p>',
            f"<h1>{escape(index_document.title)}</h1>",
            '<div class="doc-meta"><span class="status-pill">public example</span><span class="status-pill">crawlable HTML</span></div>',
            '<div class="doc-actions">',
            f'<a class="primary-button teal" href="{escape(urljoin(workspace_url, "documents/"), quote=True)}">Browse documentation</a>',
            f'<a class="secondary-button" href="{escape(urljoin(base_url, "project/"), quote=True)}">About MirrorArc</a>',
            f'<a class="secondary-button" href="{demo.root}benchmarks/">MCP benchmark</a>',
            f'<a class="secondary-button" href="{escape(urljoin(workspace_url, "INDEX.md"), quote=True)}">Read Markdown</a>',
            "</div><div class=\"markdown-body\">",
            body,
            "</div></article></div>",
        ]
    )
    placeholder = '<div class="document-view" id="document-view"></div>'
    if placeholder not in html:
        raise ValueError("catalog HTML is missing the expected document-view placeholder")
    routes = {doc.path: f"{demo.root}documents/{doc.slug}/" for doc in aliases.values()}
    previous = ' data-previous="./uswds/"' if has_packs else ""
    prerendered += f'<script{previous} id="public-routes" type="application/json">{_json_for_script(routes)}</script>'
    return html.replace(placeholder, prerendered, 1)


def _replay_summary(tasks: dict, records: dict) -> str:
    """Keep the controlled retrieval experiment separate from the live agent results."""
    def read(name):
        return json.loads((benchmark.FOLDER / name).read_bytes())

    rows = [{**row, "round": group["round"], "kind": group["task_set"], "build": group["build"]}
            for group in records["rounds"] for row in group["sessions"]]
    before, after = list(records["wheels"])[-2:]
    replay = read(benchmark.REPLAYS[before, after])
    evidence = read("fields-evidence.json")
    benchmark.replay_table(replay, tasks, rows, before, after)
    benchmark.field_table(evidence, rows, replay)

    def total(key):
        return [sum(r[key][i] for r in replay) for i in (0, 1)]

    def line(label, values, limit):
        return (f'<tr><th scope="row">{label}</th><td>{values[0]}/{limit}</td>'
                f'<td><strong>{values[1]}/{limit}</strong></td></tr>')

    hooks = [evidence[before], evidence["Replay"]]
    headers = [sum(r["openai"] + r["anthropic"] for r in group) for group in hooks]
    definitions = [sum(r["id_definition"] for r in group) for group in hooks]
    terms = sum(benchmark.possible(tasks[r["task_set"]]["tasks"][r["task"]]) for r in replay)
    return (
        '<section id="replay" aria-labelledby="replay-title"><div>'
        f'<p class="eyebrow">Fixed requests · {before} vs {after}</p>'
        '<h2 id="replay-title">Did the package explain the webhook ID?</h2>'
        '<p>All four earlier packages included the requested HTTP headers. The new packages '
        'also included the passage linking Anthropic’s event <code>id</code> to '
        '<code>webhook-id</code>. An ID elsewhere in an example earns no credit here.</p>'
        f'<p>We replayed all {len(replay)} requests with the same documents, queries and budgets. '
        f'Agent-facing text grew by {benchmark.delta(*total("text_bytes")).lstrip("+")} in bytes. '
        'No agents ran during replay.</p></div>'
        f'<table aria-label="Fixed request replay"><thead><tr><th>Evidence</th><th>{before}</th>'
        f'<th>{after}</th></tr></thead><tbody>'
        + line("ID linked to header", definitions, len(hooks[0]))
        + line("Webhook headers", headers, 6 * len(hooks[0]))
        + line("Reference pages", total("guides"), 2 * len(replay))
        + line("Target terms", total("terms"), terms)
        + '</tbody></table></section>'
    )


def _write_benchmark(output_dir: Path, base_url: str, tasks: dict, records: dict) -> None:
    """Publish only ticket titles and paired counters, never the local client archives."""
    previous, build = list(records["wheels"])[-2:]
    rows, prior = [], []
    for group in records["rounds"]:
        if group["build"] not in (previous, build):
            continue
        kind = group["task_set"]
        current = group["build"] == build
        for row in group["sessions"]:
            if not current and row["mode"] != "mcp":
                continue
            task = tasks[kind]["tasks"][row["task"]]
            destination = rows if current else prior
            destination.append({
                "agent": row["agent"], "mode": row["mode"], "round": group["round"],
                "title": task["title"], "fresh": benchmark.FIRST_BUILD[kind] == build,
                "checks": row["correct"], "calls": row["web_calls"], "prefix": row["prefix"],
                "tokens": benchmark.tokens(row), "ms": row["elapsed_ms"],
            })
    def identity(row):
        return row["agent"], row["round"], row["title"]

    matched = [r for r in rows if r["mode"] == "mcp" and not r["fresh"]]
    if (len({identity(r) for r in prior}) != len(prior)
            or sorted(map(identity, prior)) != sorted(map(identity, matched))):
        raise ValueError("MCP build comparison requires matching agents, tasks and rounds")
    folder = output_dir / "benchmarks"
    folder.mkdir(exist_ok=True)
    title = "Documentation MCP benchmark | MirrorArc"
    meta = _meta_tags(base_url, title=title, description="Compare Codex and Claude Code with and without MirrorArc.",
                      canonical=urljoin(base_url, "benchmarks/"), page_type="website")
    template = Path(__file__).with_name("benchmark.html").read_text(encoding="utf-8")
    script = template.split("<script>", 1)[1].split("</script>", 1)[0]
    digest = base64.b64encode(hashlib.sha256(script.encode("utf-8")).digest()).decode("ascii")
    html = (template.replace("__MARK__", MARK).replace("__STYLE__", STATIC_CSS)
            .replace("__SCRIPT_HASH__", digest)
            .replace("__META__", meta).replace("__TITLE__", title)
            .replace("__BUILD__", escape(build)).replace("__COUNT__", str(len(rows)))
            .replace("__PREVIOUS__", escape(previous)).replace("__PRIOR__", _json_for_script(prior))
            .replace("__WEBHOOK__", escape(tasks["integrations"]["tasks"]["webhooks"]["title"], quote=True))
            .replace("__REPLAY__", _replay_summary(tasks, records))
            .replace("__REPO__", REPOSITORY_URL).replace("__DATA__", _json_for_script(rows)))
    (folder / "index.html").write_text(html, encoding="utf-8")
    for name in ("overview.svg", "summary.svg"):
        shutil.copyfile(benchmark.FOLDER / name, folder / name)


def _write_assets(output_dir: Path) -> None:
    """Only publish the reviewed artwork and screenshots."""
    assets = output_dir / "assets"
    assets.mkdir(exist_ok=True)
    for name in ("index-tutorial", "relationship-map", "agent-context", "share"):
        source = benchmark.FOLDER.parent / "assets" / f"mirrorarc-{name}.jpg"
        if source.is_symlink() or not source.is_file():
            raise ValueError(f"Expected a regular image file: {source.name}")
        shutil.copyfile(source, assets / source.name)


def _publish_packs(payload: dict[str, Any], folder: Path) -> dict[str, str]:
    """Publish only registered, complete frozen examples, using the exact bytes shown in the UI."""
    register = Path(__file__).resolve().parents[1] / "examples/product-guides/guides.json"
    spec = json.loads(register.read_bytes())
    expected = {key + ".md": key.split("_", 1)[1].replace("/", "-") + ".json" for key in spec["tasks"]}
    packs = payload.get("frozen_downloads", [])
    if (len(packs) != len(expected) or {d["entry"]: d["filename"] for d in packs} != expected
            or len(set(expected.values())) != len(expected)):
        raise ValueError("Expected one registered context package per practice")
    hashes = {row["context_id"]: row["output_hash"]
              for row in payload["knowledge_projection"]["context_packs"] if row["freshness_state"] == "current"}
    result = {}
    files = {}
    for entry in packs:
        filename = entry["filename"]
        raw = entry["json"].encode("utf-8")
        pack = json.loads(raw)
        pair = {entry["entry"], entry["entry"].removesuffix(".md") + "-case.md"}
        if (not re.fullmatch(r"[a-z0-9-]+\.json", filename)
                or hashlib.sha256(raw).hexdigest() != hashes.get(pack["context_id"])
                or pack["sensitivity"] != "public" or pack["warnings"] or not pack["offline_complete"]
                or len(pack["items"]) != 2 or {item["source_path"] for item in pack["items"]} != pair):
            raise ValueError("Expected a current, cleared practice and test case")
        for item in pack["items"]:
            path = item["source_path"]
            if (item["sensitivity"] != "public" or item["redistribution"] != "cleared"
                    or item["source_hash"] != spec["docs"][path]["sha256"]):
                raise ValueError("Package contains an unreviewed source")
            result[path] = filename
        files[filename] = raw
    folder.mkdir(exist_ok=True)
    for filename, raw in files.items():
        (folder / filename).write_bytes(raw)
    return result


def _write_workspace(
    catalog_path: Path, output_dir: Path, base_url: str, demo: Demo,
    sitemap_records: list[tuple[str, str]], used_slugs: set[str],
) -> int:
    folder = output_dir / demo.path
    workspace_url = urljoin(base_url, demo.path)
    catalog_html = catalog_path.read_text(encoding="utf-8")
    payload = _catalog_payload(catalog_html)
    documents = _documents(payload, demo)
    aliases = _aliases(documents)
    index_document = documents[0]
    if any(doc.slug in used_slugs for doc in documents):
        raise ValueError("Duplicate article URL across public demos")
    used_slugs.update(doc.slug for doc in documents)
    if demo != GUIDES and payload.get("frozen_downloads"):
        raise ValueError("Only the reviewed field guide may include context downloads")
    downloads = {}
    if demo == GUIDES and "frozen_downloads" in payload:
        downloads = _publish_packs(payload, output_dir / "packs")
    (folder / "documents").mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(
        _homepage(catalog_html, index_document, aliases, base_url, demo, bool(downloads)),
        encoding="utf-8",
    )
    (folder / "INDEX.md").write_text(index_document.markdown, encoding="utf-8")
    (folder / "documents/index.html").write_text(_documents_index_page(documents, base_url, demo), encoding="utf-8")

    catalog_records: list[dict[str, Any]] = []
    sitemap_records.append((workspace_url, _date_text(index_document.metadata.get("updated"))))
    sitemap_records.append((urljoin(workspace_url, "documents/"), ""))
    for document in documents:
        filename = downloads.get(document.path)
        destination = output_dir / "documents" / document.slug
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "index.html").write_text(
            _static_document_page(document, aliases, base_url, demo, filename),
            encoding="utf-8",
        )
        (destination / "index.md").write_text(document.markdown, encoding="utf-8")
        url = _document_url(base_url, document)
        sitemap_records.append((url, _date_text(document.metadata.get("updated"))))
        catalog_records.append(
            {
                "path": document.path,
                "title": document.title,
                "type": str(document.metadata.get("type") or "note"),
                "status": str(document.metadata.get("status") or "public example"),
                "domain": str(document.metadata.get("domain") or "documentation"),
                "description": document.description,
                "html_url": url,
                "markdown_url": _raw_document_url(base_url, document),
                "truncated": document.truncated,
                "source_url": document.metadata.get("source_url", ""),
                "license": document.metadata.get("license", "AGPL-3.0"),
                **({"context_url": urljoin(base_url, f"packs/{filename}"),
                    "source_rights": document.metadata["source_rights"]} if filename else {}),
            }
        )

    llms_lines = [
        "# MirrorArc\n\n",
        f"> {demo.description}\n\n",
        f"{demo.notice} Links marked proposed await review.\n\n",
        "## Start here\n\n",
        f"- [Interactive portal]({workspace_url}): relationship map, document view, metadata, and context packs\n",
        f"- [MCP benchmark]({urljoin(base_url, 'benchmarks/')}): paired Codex and Claude Code measurements\n",
        f"- [Project overview]({urljoin(base_url, 'project/')}): purpose, differentiators, installation, and source repository\n",
        f"- [Beginner tutorial]({urljoin(workspace_url, 'INDEX.md')}): raw Markdown entry point\n",
        f"- [Crawlable documentation index]({urljoin(workspace_url, 'documents/')}): semantic HTML pages\n",
        f"- [Agent-readable catalog]({urljoin(workspace_url, 'catalog.json')}): document metadata and canonical URLs\n",
        f"- [Source repository]({REPOSITORY_URL}): code, templates, tests, and provenance\n\n",
        f"- [Product guides]({base_url}) · [USWDS]({urljoin(base_url, 'uswds/')})\n\n",
        "## Public documents\n\n",
    ]
    llms_lines.extend(
        f"- [{document.title}]({_raw_document_url(base_url, document)}): {document.description}\n"
        for document in documents
    )
    (folder / "llms.txt").write_text("".join(llms_lines), encoding="utf-8")
    (folder / "catalog.json").write_text(
        json.dumps(
            {
                "name": f"MirrorArc | {demo.label}",
                "description": demo.description,
                "homepage": workspace_url,
                "project_url": urljoin(base_url, "project/"),
                "benchmark_url": urljoin(base_url, "benchmarks/"),
                "repository": REPOSITORY_URL,
                "document_count": len(catalog_records),
                "documents": catalog_records,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return len(documents)


def build_discovery_site(
    catalog_path: Path,
    output_dir: Path,
    *,
    base_url: str,
    uswds_catalog: Path | None = None,
) -> dict[str, Any]:
    if not base_url.startswith("https://") or not base_url.endswith("/"):
        raise ValueError("base URL must be an absolute HTTPS URL ending in /")
    if output_dir.resolve() == Path("/"):
        raise ValueError("refusing to use / as the output directory")

    output_dir.mkdir(parents=True, exist_ok=True)
    sitemap_records = [(urljoin(base_url, page), "") for page in ("project/", "benchmarks/")]
    used_slugs: set[str] = set()
    count = _write_workspace(catalog_path, output_dir, base_url, GUIDES, sitemap_records, used_slugs)
    if uswds_catalog is not None:
        count += _write_workspace(uswds_catalog, output_dir, base_url, USWDS, sitemap_records, used_slugs)

    tasks, records = (json.loads((benchmark.FOLDER / name).read_bytes())
                      for name in ("tasks.json", "measurements.json"))
    benchmark.validate(tasks, records)
    project_dir = output_dir / "project"
    project_dir.mkdir(parents=True, exist_ok=True)
    (project_dir / "index.html").write_text(_project_page(base_url, records), encoding="utf-8")
    _write_benchmark(output_dir, base_url, tasks, records)
    _write_assets(output_dir)

    sitemap = [
        '<?xml version="1.0" encoding="UTF-8"?>\n',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n',
    ]
    for url, last_modified in sitemap_records:
        sitemap.append(f"  <url><loc>{escape(url)}</loc>")
        if last_modified:
            sitemap.append(f"<lastmod>{last_modified}</lastmod>")
        sitemap.append("</url>\n")
    sitemap.append("</urlset>\n")
    (output_dir / "sitemap.xml").write_text("".join(sitemap), encoding="utf-8")
    (output_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {urljoin(base_url, 'sitemap.xml')}\n",
        encoding="utf-8",
    )

    (output_dir / ".nojekyll").write_text("", encoding="utf-8")

    return {
        "documents": count,
        "sitemap_urls": len(sitemap_records),
        "homepage": base_url,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog_html", type=Path)
    parser.add_argument("output_directory", type=Path)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--uswds-catalog", type=Path)
    args = parser.parse_args(argv)
    result = build_discovery_site(
        args.catalog_html,
        args.output_directory,
        base_url=args.base_url,
        uswds_catalog=args.uswds_catalog,
    )
    print(
        "pages discovery: "
        f"{result['documents']} documents, {result['sitemap_urls']} sitemap URLs -> {args.output_directory}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
