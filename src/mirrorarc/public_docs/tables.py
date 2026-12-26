# SPDX-License-Identifier: AGPL-3.0-or-later
"""Recognize Markdown pipe tables without rewriting their cells or line endings."""
from __future__ import annotations

from dataclasses import dataclass
import re

Span = tuple[int, int]
_DIVIDER = re.compile(r"\s*:?-+:?\s*")
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


@dataclass
class Table:
    heading: Span
    rows: list[Span]


def tables(text: str, start: int):
    """Find the heading and whole data rows. Only split the alignment rule on pipes."""
    fence = ""
    previous = ""
    table = None
    for line in text[start:].splitlines(keepends=True):
        offset = start
        start += len(line)
        if fence:
            value = line.strip()
            if value.startswith(fence) and not value.strip(fence[0]):
                fence = ""
            continue
        if match := _FENCE.match(line):
            fence = match[1]
        if fence or "|" not in line:
            if table:
                yield table
                table = None
            previous = ""
            continue
        if table:
            table.rows.append((offset, offset + len(line.rstrip("\r\n"))))
        elif previous and "-" in line:
            columns = line.strip().strip("|").split("|")
            if columns and all(_DIVIDER.fullmatch(col) for col in columns):
                table = Table((offset - len(previous), offset + len(line.rstrip("\r\n"))), [])
        previous = line
    if table:
        yield table
