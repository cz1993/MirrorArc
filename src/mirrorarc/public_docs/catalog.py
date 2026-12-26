# SPDX-License-Identifier: AGPL-3.0-or-later
"""Discover public Markdown pages from fixed publisher indexes. No caller URLs."""
from __future__ import annotations

import asyncio
import hashlib
import re
import time
from dataclasses import dataclass
from typing import Literal

import httpx

from mirrorarc.relationships.store import utc_now

Scope = Literal["all", "openai", "anthropic", "openai-api", "chatgpt-codex", "claude-api", "claude-code"]
INDEX_TTL_SECONDS = 900
MAX_BYTES = 1024 * 1024
_LINK = re.compile(r"^- \[([^\]\n]{1,200})\]\((https://[^)\s]{1,450})\)(.*)$")
_SLUG = re.compile(r"(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)*\.md")


@dataclass(frozen=True)
class Collection:
    provider: str
    product: str
    index: str
    prefix: str


COLLECTIONS = (
    Collection("openai", "openai-api", "https://developers.openai.com/api/docs/llms.txt",
               "https://developers.openai.com/api/docs/"),
    Collection("openai", "chatgpt-codex", "https://learn.chatgpt.com/docs/llms.txt",
               "https://learn.chatgpt.com/docs/"),
    Collection("anthropic", "claude-api", "https://platform.claude.com/llms.txt",
               "https://platform.claude.com/docs/en/"),
    Collection("anthropic", "claude-code", "https://code.claude.com/docs/llms.txt",
               "https://code.claude.com/docs/en/"),
)


@dataclass(frozen=True)
class Download:
    text: str
    sha256: str
    fetched_at: str


@dataclass(frozen=True)
class Page:
    collection: Collection
    doc_id: str
    url: str
    title: str
    summary: str

    def citation(self) -> dict:
        return {"doc_id": self.doc_id, "provider": self.collection.provider,
                "product": self.collection.product, "title": self.title,
                "url": self.url.removesuffix(".md"), "markdown_url": self.url}


def parse_index(collection: Collection, text: str) -> list[Page]:
    pages = {}
    for line in text.splitlines():
        match = _LINK.fullmatch(line.strip())
        if not match:
            continue
        title, url, summary = match.groups()
        slug = url.removeprefix(collection.prefix)
        if not url.startswith(collection.prefix) or not _SLUG.fullmatch(slug):
            continue
        doc_id = collection.product + "/" + slug.removesuffix(".md")
        pages.setdefault(doc_id, Page(collection, doc_id, url, title.strip(), summary.lstrip(": -")[:300]))
    return list(pages.values())


class FetchError(Exception):
    """A bounded public error code, without response bodies or client details."""


class Catalog:
    """Only public index metadata is cached, for the lifetime of this stdio process."""

    def __init__(self, transport: httpx.AsyncBaseTransport | None = None):
        self._transport = transport
        self._cache: dict[Collection, tuple[float, list[Page], dict]] = {}
        self._slots = asyncio.Semaphore(6)

    async def _get(self, url: str, *, index: bool) -> Download:
        try:
            async with asyncio.timeout(12), self._slots, httpx.AsyncClient(
                transport=self._transport, trust_env=False, follow_redirects=False,
                headers={"Accept-Encoding": "identity", "User-Agent": "MirrorArc-Docs/1"},
                timeout=8,
            ) as client:
                async with client.stream("GET", url) as response:
                    if response.status_code != 200:
                        raise FetchError(f"http_{response.status_code}")
                    mime = response.headers.get("content-type", "").partition(";")[0].strip().lower()
                    if mime not in {"text/markdown", "text/plain"} or response.headers.get(
                        "content-encoding", "identity"
                    ).lower() != "identity":
                        raise FetchError("unsupported_response")
                    raw = bytearray()
                    async for chunk in response.aiter_bytes():
                        if len(raw) + len(chunk) > MAX_BYTES:
                            raise FetchError("size_limit")
                        raw.extend(chunk)
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            raise FetchError("invalid_utf8") from None
        except (TimeoutError, httpx.TimeoutException):
            raise FetchError("timeout") from None
        except httpx.HTTPError:
            raise FetchError("network_error") from None
        if not text.strip() or "\0" in text or text.lstrip().lower().startswith(("<!doctype", "<html")):
            raise FetchError("invalid_index" if index else "invalid_page")
        return Download(text, hashlib.sha256(raw).hexdigest(), utc_now())

    async def _index(self, source: Collection) -> tuple[list[Page], dict]:
        cached = self._cache.get(source)
        if cached and time.monotonic() < cached[0]:
            return cached[1], cached[2]
        info = {"product": source.product, "index_url": source.index}
        try:
            download = await self._get(source.index, index=True)
            pages = parse_index(source, download.text)
            if not pages:
                raise FetchError("no_supported_pages")
        except FetchError as exc:
            return [], {**info, "reason": str(exc)}
        info.update(count=len(pages), fetched_at=download.fetched_at, sha256=download.sha256)
        self._cache[source] = time.monotonic() + INDEX_TTL_SECONDS, pages, info
        return pages, info

    async def discover(self, scope: Scope) -> tuple[list[Page], list[dict]]:
        sources = [source for source in COLLECTIONS if scope in ("all", source.provider, source.product)]
        indexes = await asyncio.gather(*(self._index(source) for source in sources))
        return [page for pages, _ in indexes for page in pages], [info for _, info in indexes]

    async def fetch(self, page: Page) -> Download | str:
        # Resolve only Page objects selected from parse_index. Never interpolate a tool argument.
        try:
            return await self._get(page.url, index=False)
        except FetchError as exc:
            return str(exc)
