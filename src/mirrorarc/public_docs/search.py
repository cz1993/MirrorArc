# SPDX-License-Identifier: AGPL-3.0-or-later
"""Local index discovery and exact passage selection over fetched UTF-8 Markdown."""
from __future__ import annotations

import json
import re
import sqlite3
from contextlib import closing
from dataclasses import dataclass

from mirrorarc.context_assembly.retrieval import rank_chunks
from .catalog import Download, Page
from .tables import Span, tables

_STOP = set("""
a an and are as at be best by can compare do docs documentation does for from get guide
help how i implement in into is it me my of on or our practices set should that the their
per this to up use using we what when where which will with would you your
""".split())
_BRANDS = {"openai", "anthropic", "claude", "codex", "api", "chatgpt"}
# API identifiers often appear only inside the page, never in the index.
_DISCOVERY = {
    "call_id": "function calling", "function_call_output": "function calling",
    "tool_use_id": "handle tool calls", "tool_result": "handle tool calls",
    "cache_control": "prompt caching", "prompt_cache_key": "prompt caching",
    "input_image": "image vision",
}


def words(text: str) -> list[str]:
    terms = [w for w in re.findall(r"[^\W_]+", text.lower()) if w not in _STOP]
    return list(dict.fromkeys(terms))[:32]


def _singular(word: str) -> str:
    if word.endswith(("ches", "shes", "xes", "sses", "tuses")):
        return word[:-2]
    if len(word) > 4 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
        return word[:-1]
    return word


def _index_words(text: str) -> set[str]:
    return {_singular(word) for word in words(text)}


# These qualifiers often describe a task across many different product guides.
# They matter more when the query names no specific feature.
_QUALIFIERS = set("request message result input output file size limit max maximum count default id mb".split())


def _phrase(text: str) -> str:
    """Preserve order, repetition and product words when matching a named feature."""
    return " " + " ".join(_singular(w) for w in re.findall(r"[^\W_]+", text.lower())) + " "


def _feature_name(title: str, slug: str) -> str:
    """Use the named topic for ranking only. Preserve the publisher's citation."""
    name = re.sub(r"\s+\((?:beta|preview|early access)\)$", "", title, flags=re.I)
    return slug if name.lower() == "overview" else name


def _section_score(path: str, intent: str, matched: set[str], named_feature: bool) -> float:
    """Distinguish manuals, top-level API references and specific operations."""
    parts = path.split("/")
    if len(parts) == 2 and parts[0] in {"guides", "build-with-claude", "api", "api-reference"}:
        return 7
    if parts[0] in {"api", "api-reference"} and not (
        matched & {"create", "retrieve", "list", "cancel", "delete", "update", "get"}
    ):
        return -6
    # A nested product's vocabulary often overlaps its parent's. Reward an
    # explicit qualifier, but keep a general manual eligible for comparison.
    if parts[0] in {"managed-agents", "agent-sdk", "manage-claude"}:
        if _phrase(parts[0]) in intent:
            # The section name alone does not identify its most useful page.
            return 12 if matched - _index_words(parts[0]) else 0
        if " message api " in intent:
            return -28
        # Administration is part of the same product. A complete topic
        # name can distinguish its manual from unrelated API operations.
        return 0 if parts[0] == "manage-claude" and named_feature else -7
    if len(parts) > 2 and parts[0] in {"guides", "build-with-claude"}:
        return 4 if _phrase(parts[1]) in intent else -5
    return 0


def rank_pages(pages: list[Page], query: str, limit: int, *, task: str = "") -> list[Page]:
    """Title and final slug outweigh path and description. Always break ties by ID."""
    filenames = set(re.findall(r"\b[\w.-]+\.md\b", query.lower()))
    # Include the base manual for variants such as PROJECT.local.md.
    filenames.update({name.split(".", 1)[0] + ".md" for name in filenames})
    raw = re.findall(r"\w+", query.lower())
    topics = {_DISCOVERY[t] for t in raw if t in _DISCOVERY}
    expanded = " ".join(_DISCOVERY.get(t, t) for t in raw)
    if "-" in query and "ratelimit" in raw:
        expanded += " rate limits"
    if re.search(r"\b(?:function calls?|tool (?:calls?|calling|results?|use))\b", query.lower()):
        expanded += " function calling"
    terms = _index_words(expanded)
    if not terms:
        return []
    # A short topic query can omit the brands named in a comparison task.
    intent = (query + " " + task).lower()
    prose = re.sub(r"\b\w+_\w+\b", " ", intent)
    phrasing = _phrase(prose)
    standalone = _index_words(prose)
    names = set(re.findall(r"\w+", intent))
    publishers = set()
    products: dict[str, set[str]] = {"openai": set(), "anthropic": set()}
    if names & {"openai", "codex", "chatgpt"}:
        publishers.add("openai")
    if "anthropic" in names or re.search(r"\bclaude\b(?!\.md)", intent):
        publishers.add("anthropic")
    if names & {"codex", "chatgpt"}:
        products["openai"].add("chatgpt-codex")
    if "claude code" in intent:
        products["anthropic"].add("claude-code")
        terms.discard("code")
    if re.search(r"\b(?:claude|anthropic|messages) api\b", intent):
        products["anthropic"].add("claude-api")
    if re.search(r"\b(?:openai|responses) api\b", intent):
        products["openai"].add("openai-api")
    if terms - _BRANDS:
        terms -= _BRANDS
    # Version components alone should not displace a named feature.
    qualifiers = _QUALIFIERS | {term for term in terms if term.isdigit()}
    if not terms - qualifiers:
        qualifiers = set()
    ranked = []
    for page in pages:
        if len(publishers) == 1 and page.collection.provider not in publishers:
            continue
        requested = products[page.collection.provider]
        if requested and page.collection.product not in requested:
            continue
        path = page.doc_id.split("/", 1)[1]
        slug = path.rsplit("/", 1)[-1]
        feature = _feature_name(page.title, slug)
        title = _index_words(feature)
        primary = title | _index_words(slug)
        secondary = (_index_words(page.summary) | _index_words(path)) - primary
        matched = terms & primary
        other = terms & secondary
        if not matched and not other:
            continue
        score = 8 * len(matched - qualifiers) + 2 * len(other - qualifiers)
        score += 2 * len(matched & qualifiers) + 0.5 * len(other & qualifiers)
        if matched:
            score += 5 * len(matched - qualifiers) / len(primary)
        # A short search may leave a feature's qualifier in the task. Require
        # a topic in the query itself before using the rest of the name.
        topic = title - _BRANDS - qualifiers
        named = bool(topic & terms) and title - _BRANDS <= terms | standalone
        if named:
            score += 6 + 8 * len(topic - terms)
        # A named feature is stronger than isolated matches from fields in
        # the same task. This also applies when both words are qualifiers.
        if matched and standalone & terms and matched.isdisjoint(standalone) and not topics:
            score *= 0.5
        phrase = _phrase(feature)
        if phrase.endswith(" tool ") and len(phrase.split()) >= 3 and phrase not in phrasing:
            phrase = phrase.removesuffix("tool ")
        if matched and len(phrase.split()) >= 2 and phrase in phrasing:
            score += 14
            if f" {page.collection.provider}" + phrase in phrasing:
                score += 10
        if matched:
            score += _section_score(path, phrasing, matched, named and len(topic) > 1)
            if len(path.split("/")) == 2 and path.startswith("api/") and " api " in phrasing:
                score += 5
        score = max(score, 0.5)
        # A user may name a manual by its stem and omit the Markdown extension.
        if any(name in raw and name + ".md" not in filenames
               for name in re.findall(r"\b([\w-]+)\.md\b", page.title.lower())):
            score += 10
        for filename in filenames:
            if filename in page.title.lower():
                score += 30
            elif filename in page.summary.lower():
                score += 15
        if page.title.lower() in topics:
            score += 12
        ranked.append((score, page))
    ranked.sort(key=lambda row: (-row[0], row[1].doc_id.count("/"), row[1].doc_id))
    if not ranked:
        return []
    # For comparisons, include the other publisher if it has a relevant page.
    if limit > 1 and (len(publishers) == 2 or "compare" in raw):
        for i, (score, page) in enumerate(ranked[1:], 1):
            if page.collection.provider != ranked[0][1].collection.provider and score >= ranked[0][0] * 0.3:
                ranked.insert(1, ranked.pop(i))
                break
    return [page for score, page in ranked[:limit] if score >= ranked[0][0] * 0.3]


def _prose(text: str, start: int, stop: int, limit: int):
    # Prefer intact paragraphs, list entries and code lines to arbitrary windows.
    # Do not let a run of tiny paragraphs create unbounded FTS rows.
    while start < stop:
        end = min(stop, start + limit)
        boundary = re.search(r"\r?\n\r?\n", text[start + 60:end])
        if boundary:
            end = start + 60 + boundary.start()
        elif end < stop:
            for delimiter in ("\n", " "):
                split = text.rfind(delimiter, start, end)
                if split > start:
                    end = split + 1
                    break
        body = text[start:end]
        if body.strip():
            left = start + len(body) - len(body.lstrip())
            right = start + len(body.rstrip())
            yield left, right, None
        start = end
        while start < stop and text[start] in "\r\n":
            start += 1


def _passages(text: str, limit: int, desired: set[str], explicit: set[str]):
    """Use original character offsets for prose and contiguous groups of intact rows."""
    def relevant(a, b):
        return ("header" in desired and b - a <= limit
                and bool(_header_signals(text[a:b].lower(), desired, explicit)))

    start = 0
    if text.startswith(("---\n", "---\r\n")):
        end = re.search(r"(?m)^---\r?$", text[4:])
        if end:
            start = 4 + end.end()
    for table in tables(text, start):
        if not table.rows:
            continue
        yield from _prose(text, start, table.heading[0], limit)
        first, last = table.rows[0]
        focused = relevant(first, last)
        for left, right in table.rows[1:]:
            match = relevant(left, right)
            if right - first > limit or match != focused:
                yield first, last, table.heading
                first = left
                focused = match
            last = right
        yield first, last, table.heading
        start = last
    yield from _prose(text, start, len(text), limit)


_ALIASES = {
    "maximum": "limit", "max": "limit", "limited": "limit", "cap": "limit",
    "ttl": "lifetime", "retention": "lifetime", "duration": "lifetime",
    "matching": "match", "reading": "read", "writing": "write", "hop": "depth",
    "cancelling": "cancel", "canceling": "cancel", "cancelled": "cancel",
    "canceled": "cancel", "cancellation": "cancel",
    "expiration": "expire", "expired": "expire", "expiring": "expire",
}
_QUANTITY = re.compile(r"(?<![\w.-])(?:\d[\d,]*|two|three|four|five|six|seven|eight|nine|ten)(?:\s+|[-‐])([a-z]+)\b")
_LIMIT = re.compile(r"\b(?:limit(?:s|ed)?|maximum|max|up to|at most|no more than)\b")
_BOUND = re.compile(r"\b(?:up to|at most|max(?:imum)?|limited to)\s+(?:either\s+)?\d")
_CONSTRAINTS = {"limit", "default", "lifetime", "size", "depth", "usage_fields"}


def _concepts(text: str) -> set[str]:
    terms = {_singular(w) for w in re.findall(r"[^\W_]+", text.lower()) if not w.isdigit()}
    return {_ALIASES.get(t, t) for t in terms - _STOP - _BRANDS}


_SYMBOL = re.compile(r"""[`"']([a-zA-Z][\w.-]{1,100})[`"']|\b([A-Z]+[a-z]+(?:[A-Z][a-z]+)+)\b""")
_CAMEL = re.compile(r"(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])")
_HTTP_CODE = re.compile(r"\b[1-5]\d{2}\b")
# Keep dotted and vendor-specific suffixes in the field. A period followed by
# whitespace ends a sentence. Quotes, backticks and pipes delimit Markdown cells.
_HEADER = re.compile(
    r"(?<![\w/#.+-])[a-z][a-z0-9_+]*(?:\.[a-z0-9_+]+)*"
    r"-[a-z0-9_+]+(?:[.-][a-z0-9_+]+)*(?![\w/+!-]|\.[\w+])"
)


def _header_signals(body: str, desired: set[str], explicit: set[str]) -> set[str]:
    """Prefer complete field names and distinguish scoped variants of the same header."""
    relevant = set()
    for match in _HEADER.finditer(body):
        name = match[0]
        # A hyphenated adjective is not necessarily a header definition.
        before = body[match.start() - 1:match.start()]
        after = body[match.end():match.end() + 10]
        if (not name.startswith("x-") and before not in ("`", '"', "'")
                and not after.startswith((":", " header")) and "|" not in body
                and not (name in explicit and name.count("-") > 1)):
            continue
        parts = _concepts(name.replace("ratelimit", "rate-limit")) - {"x"}
        if name in explicit or (len(parts) >= 2 and parts <= desired):
            relevant.add(name)
    return relevant


def _status_codes(intent: str, provider: str) -> set[str]:
    if not re.search(r"\b(http|status|errors?)\b", intent, re.I):
        return set()
    # Separate provider-specific lists in comparative tasks. Retain shared
    # numbers if no other publisher has a distinct list.
    parts = re.split(r"\b(openai|anthropic|claude)\b", intent.lower())
    scoped: dict[str, set[str]] = {}
    for name, text in zip(parts[1::2], parts[2::2]):
        name = "anthropic" if name == "claude" else name
        if codes := _HTTP_CODE.findall(text):
            scoped.setdefault(name, set()).update(codes)
    return scoped[provider] if len(scoped) == 2 else set(_HTTP_CODE.findall(intent))


def _property_names(intent: str) -> tuple[set[str], set[str]]:
    """A header suffix or a piece of a dotted path is not a standalone property."""
    # Keep a different provider's request for an event type, for example,
    # from suggesting an extra JSON property on this side of a comparison.
    clauses = re.split(r"\b(?:openai|anthropic|claude)\b|[;\n]", intent, flags=re.I)
    scope = " ".join(c for c in clauses if re.search(
        r"\b(?:top[- ]level|payload|json(?!\s+schema)|object (?:key|field)s?)\b", c, re.I))
    if not scope:
        return set(), set()
    quoted_names = re.findall(r'[`"]([A-Za-z]\w{0,99})[`"]', intent)
    plain_names = re.findall(r"(?<![\w.-])([a-z][a-z0-9]{0,99})(?![\w-]|\.\w)", scope.lower())
    quoted = set(list(dict.fromkeys(quoted_names))[:8])
    plain = set(list(dict.fromkeys(plain_names))[:32])
    # Preserve explicit casing. An unquoted ID in prose commonly means the key `id`.
    return quoted, plain - {key.lower() for key in quoted} - _STOP - _BRANDS


_JSON_TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"\s*:?|[{}\[\]]')


def _object_keys(text: str, wanted: set[str]):
    """Locate root keys before chunking. A long example may span multiple passages."""
    if not wanted:
        return
    fence = ""
    example = False
    block = offset = 0
    for line in text.splitlines(keepends=True):
        start = offset
        offset += len(line)
        stripped = line.strip()
        if fence:
            if not stripped.startswith(fence) or stripped.strip(fence[0]):
                continue
            fence = ""
            if not example:
                continue
            body, start = text[block:start], block
        elif marker := re.fullmatch(r"(`{3,}|~{3,})\s*(.*)", stripped):
            fence, language = marker.groups()
            example = language.lower() in {"", "json"}
            block = offset
            continue
        elif stripped.startswith("{") and stripped.endswith("}"):
            body = line
        else:
            continue
        try:
            obj = json.loads(body)
        except (ValueError, RecursionError):
            continue
        if not isinstance(obj, dict) or wanted.isdisjoint(obj):
            continue
        depth = 0
        for token in _JSON_TOKEN.finditer(body):
            if token[0] in "{[":
                depth += 1
            elif token[0] in "}]":
                depth -= 1
            elif depth == 1 and token[0].endswith(":"):
                name = json.loads(token[0][:-1])
                if name in wanted:
                    yield start + token.start(), start + token.end(), name


def _defined_properties(body: str, wanted: set[str], header_search: bool) -> set[str]:
    """Recognize Markdown field definitions, first-column labels and links to headers."""
    hits = set()
    suffixes = {h.rsplit("-", 1)[-1] for h in _HEADER.findall(body.lower())} if header_search else set()
    for name in wanted.intersection(re.findall(r"`([A-Za-z]\w*)`", body)):
        literal = re.escape(f"`{name}`")
        if (name in suffixes or re.search(r"(?m)^(?:\s*\|\s*)?" + literal + r"\s*\|", body)
                or re.search(literal + r"\s+(?:field|key|property|is|identifies|contains)\b", body)):
            hits.add(name)
    return hits


def _signals(text: str, desired: set[str], codes: set[str], phrasing: str) -> set[str]:
    """Recognize requested concepts written as wire names, types and code definitions."""
    signals = set()
    for quoted, name in _SYMBOL.findall(text):
        value = quoted or name
        if name and not codes:
            continue
        parts = _concepts(_CAMEL.sub(" ", value))
        # Infer multiword wire names from phrases, not arbitrary combinations
        # of common words scattered through the request.
        if parts and parts <= desired:
            variant = any(w in _ALIASES and w.endswith(("ed", "ing")) for w in re.findall(r"[a-z]+", value))
            phrase = _phrase(value)
            reversed_pair = len(parts) == 2 and _phrase(" ".join(reversed(phrase.split()))) in phrasing
            if variant or len(parts) >= 2 and (codes or phrase in phrasing or reversed_pair):
                signals.add(value.lower())
    # Treat HTTP codes as distinct facts. A version number in a model name
    # or a link is not a status definition.
    for code in codes.intersection(_HTTP_CODE.findall(text)):
        if re.search(r"(?:^\s*[-*]?\s*|\bHTTP\s+|\bfor\s+)`?" + code + r"\b", text, re.I | re.M):
            signals.add(code)
    return signals


@dataclass
class _Candidate:
    start: int
    end: int
    fields: set[str]
    names: set[str]
    terms: set[str]
    signals: set[str]
    weight: float

    def priority(self, covered: set[str], min_terms: int) -> tuple[int, float]:
        """Prefer missing identifiers, then novel facts over repeated examples."""
        new_fields = self.fields - covered
        new_names = self.names - covered
        new_signals = self.signals - covered
        new = self.terms - covered
        facts = new & _CONSTRAINTS
        if not (new_fields or new_names or new_signals or facts or len(new - _QUALIFIERS) >= min_terms):
            return (0, 0)
        score = self.weight + 4 * len(new) + 8 * len(facts) + 7 * bool(new_names)
        if "usage_fields" in facts:
            score += 12
        score += 9 * min(4, len(new_signals))
        return len(new_fields) + sum(s.isdigit() for s in new_signals), score


def best_passages(page: Page, source: Download, query: str, task: str, limit: int) -> tuple[list[Span], int]:
    """Choose short, disjoint spans. Keep field coverage and add only new evidence."""
    tokens = re.findall(r"\w+", query.lower())
    exact_only = all("_" in token for token in tokens)
    intent = query if query == task or exact_only else query + " " + task
    identifiers = (t for t in re.findall(r"\w+", intent.lower()) if "_" in t and t.strip("_"))
    fields = set(list(dict.fromkeys(identifiers))[:8])
    filenames = set(re.findall(r"\b[\w.-]+\.md\b", intent.lower()))
    # When comparing manuals, prefer filename families named by this product
    # or page title over passing references to a different manual.
    labels = _index_words(page.title + " " + page.collection.product)
    filenames = {f for f in filenames if _singular(f.split(".")[0]) in labels} or filenames
    terms = [w for w in words(intent) if w not in _BRANDS] or words(query)
    desired = _concepts(re.sub(r"\b(?:\w+_\w+|[\w.-]+\.md)\b", "", intent.lower())) - {"code"}
    codes = _status_codes(intent, page.collection.provider)
    # Do not let the parts of an explicit field suggest unrelated fields.
    requested = desired | {"code"} if codes else desired
    phrasing = _phrase(intent)
    topic = _concepts(page.title)
    header_search = "header" in desired or any(t.startswith("x-") for t in _HEADER.findall(query.lower()))
    explicit = {name for name in _HEADER.findall(intent.lower())
                if header_search or name.startswith("x-") or name == query.lower()}
    header_only = header_search and query.lower() in explicit
    table_search = bool(desired & {"table", "column", "row", "tier"} or header_search or explicit)
    named_keys, implied_keys = _property_names(intent) if not exact_only else (set(), set())
    properties = named_keys | implied_keys
    positions = _object_keys(source.text, properties)
    key = next(positions, None)
    property_hits: dict[int, set[str]] = {}
    headers: dict[int, Span] = {}
    skipped_rows = 0
    chunks = []
    size = min(640, limit)
    for start, end, caption in _passages(source.text, size, desired, explicit):
        body = source.text[start:end]
        if properties:
            hits = set()
            while key and key[0] < end:
                if start <= key[0] and key[1] <= end:
                    hits.add(key[2])
                key = next(positions, None)
            hits.update(_defined_properties(body, properties, header_search))
            if hits:
                property_hits[start] = hits
        if header_only and query.lower() not in _HEADER.findall(body.lower()) and start not in property_hits:
            continue
        if exact_only and fields.isdisjoint(re.findall(r"\w+", body.lower())):
            continue
        heading = " ".join(line.strip("# ") for line in body.splitlines() if line.startswith("#"))
        if caption:
            if end - start > size:
                # A row can supply a single lookup key (a route, for example)
                # while the requested attribute appears only in a column name.
                row_terms = (desired - topic) & _concepts(body)
                column_terms = desired & _concepts(source.text[caption[0]:min(caption[1], caption[0] + size)])
                if (not fields.isdisjoint(re.findall(r"\w+", body.lower())) or
                        not explicit.isdisjoint(_HEADER.findall(body.lower())) or
                        (table_search and row_terms and len(row_terms | column_terms) >= 2)):
                    skipped_rows += 1
                continue
            headers[start] = caption
            if table_search:
                heading = source.text[caption[0]:min(caption[1], caption[0] + size)]
        chunks.append((page.doc_id, source.sha256, start, end, heading, body))
    extra = {name for hits in property_hits.values() for name in hits} - set(terms)
    match = " OR ".join(f'"{word}"' for word in dict.fromkeys(terms + sorted(fields | extra)))
    with closing(sqlite3.connect(":memory:")) as conn:
        rows = rank_chunks(conn, chunks, match, source.sha256)

    candidates = []
    for rank, (_, start, end, _) in enumerate(rows):
        body = source.text[start:end].lower()
        found = fields.intersection(re.findall(r"\w+", body))
        inline = sum(bool(re.search(r"\x60(?:[\w.]+\.)?" + re.escape(f) + r"\x60", body)) for f in found)
        names = filenames.intersection(re.findall(r"\b[\w.-]+\.md\b", body))
        concepts = _concepts(body) & desired
        concepts.discard("limit")
        if "limit" in desired and _LIMIT.search(body):
            concepts.add("limit")
        quantities = {_singular(unit) for unit in _QUANTITY.findall(body)}
        if not quantities:
            concepts -= _CONSTRAINTS
        # Require an actual value next to a limit. Mentions of a JSON key such
        # as max_output_tokens or a product version are weak evidence.
        weight = len(concepts) + 10 * inline + 5 / (rank + 1)
        code_terms = re.findall(r"\x60([^\W_]+)\x60", body)
        weight += 6 * len(_concepts(" ".join(code_terms)) & desired)
        if quantities and concepts & _CONSTRAINTS:
            weight += 5 * len(quantities & desired)
            if "limit" in concepts and _BOUND.search(body):
                weight += 12
        if desired & {"usage", "field", "counter"}:
            keys = set(re.findall(r"\x60(?:[\w.]+\.)?(\w+_\w+)\x60", body))
            if len(keys) >= 2 and ("usage." in body or {"read", "write", "creation"} & _concepts(" ".join(keys))):
                concepts.add("usage_fields")
        if {"lifetime", "default"} <= concepts and quantities & {"second", "minute", "hour", "day"}:
            weight += 8 * min(2, len(quantities))
        signals = set()
        if codes or not desired & _CONSTRAINTS:
            signals = _signals(source.text[start:end], requested, codes, phrasing) - fields
            signals = {s for s in signals if not any(f.startswith(s + "_") for f in fields)}
        # A working example can include several keys but omit their possible
        # values. Keep a complementary definition of a requested field.
        if inline and len(set(code_terms)) >= 2 and {"status", "state", "value"} & desired:
            signals.update("values:" + f for f in found if f"`{f}`" in body)
        for w in re.findall(r"`([\w-]+)` (?:field|key|frontmatter|setting)\b", body):
            if _singular(w) in desired - _QUALIFIERS:
                signals.add("key:" + w)
        # Keep independent multiword bounds even after another limit has
        # been covered. Avoid promoting isolated numbers in pricing tables.
        if "limit" in concepts and _BOUND.search(body):
            for phrase in re.findall(r"\b\d[\d,]* ([a-z]+ [a-z]+)\b", body):
                if len(_concepts(phrase) & desired) == 2 and _phrase(phrase) in phrasing:
                    signals.add("bound:" + phrase)
        if codes and re.search(r"(?m)^\s*[-*]\s+\d+\s*[-:]\s*`", body):
            weight += 25
        if table_search and start in headers and concepts:
            weight += 5 * len(concepts - topic) + 6 * ("table" in desired)
        if start in headers and signals and desired & {"status", "state"}:
            weight += 8 * len(signals)
        if header_search or explicit:
            exact = explicit.intersection(_HEADER.findall(body))
            if not header_search:
                found.update(exact)
            if header_search:
                matches = _header_signals(body, desired, exact)
                found.update(matches & exact)
                if matches:
                    signals.update("header:" + name for name in matches)
                    weight += 12 + 6 * min(4, len(matches)) + 12 * (start in headers)
        if start in property_hits:
            signals.update("json:" + name for name in property_hits[start])
            weight += 12 + 16 * bool(named_keys & property_hits[start])
            # A definition linking the header to this property is stronger
            # evidence than an unrelated object's field table or a sample ID.
            if header_search and any(h.rsplit("-", 1)[-1] in property_hits[start] for h in _HEADER.findall(body)):
                weight += 24
        candidates.append(_Candidate(start, end, found, names, concepts, signals, weight))

    chosen = []
    covered = set(topic)
    remaining = limit
    while candidates and len(chosen) < 4:
        eligible = [c for c in candidates if c.end - c.start <= remaining]
        if not eligible:
            break
        # A field lookup usually needs one example. Extra prose must cover
        # several new terms unless it adds an identifier or a constraint.
        threshold = 3 if fields and not filenames else 2

        def priority(c: _Candidate):
            if header_search and any(key.startswith("header:") for key in covered):
                # Generic mentions of the same topic add little after a field
                # definition. Keep additional fields and independent signals.
                if not ((c.fields | c.names) - covered or
                        any(s.startswith(("header:", "json:")) or s.isdigit() for s in c.signals - covered)):
                    return (0, 0)
            if len(chosen) >= 3 and not (c.fields | c.signals | c.names) - covered:
                return (0, 0)
            return c.priority(covered, threshold if chosen else 0)

        best = max(eligible, key=priority)
        if priority(best) == (0, 0):
            break
        chosen.append((best.start, best.end))
        covered.update(best.fields | best.names | best.terms | best.signals)
        if table_search and best.start in headers:
            a, b = headers[best.start]
            if b - a <= size:
                covered.update(_concepts(source.text[a:b]) | {"table", "row", "column"})
        remaining -= best.end - best.start
        candidates.remove(best)
        if exact_only and fields <= covered:
            break
    # A column label is evidence too. Cite it separately when intervening
    # rows would break the passage ceiling. Never fabricate a combined span.
    for caption in dict.fromkeys(headers[a] for a, _ in chosen if table_search and a in headers):
        length = caption[1] - caption[0]
        if len(chosen) < 4 and length <= min(size, remaining):
            chosen.append(caption)
            remaining -= length
    return chosen, skipped_rows
