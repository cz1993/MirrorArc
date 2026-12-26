# Search public documentation from an agent

MirrorArc exposes two read-only tools over standard input and output (stdio). An MCP client
starts a local process. It needs network access to the documentation sites. It needs no model,
API key, vault, or background service.

Ask the agent to try a concrete task.

> Use MirrorArc to compare how the two APIs match tool results when calls finish out of order.
> Build a context package with two sources. Cite each provider and identify what we should test.

## Connect a client

From the MirrorArc checkout, create an environment and locate the executable. Use Python 3.11
or later with SQLite FTS5.

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install '.[mcp]'
echo "$PWD/.venv/bin/mirrorarc-docs-mcp"
```

Use the printed absolute path for the command in **one** client configuration. Merge the entry
with your existing settings. The server waits for an MCP client when launched directly.

For [Codex](https://learn.chatgpt.com/docs/extend/mcp), use a server entry in `config.toml`.

```toml
[mcp_servers.mirrorarc_docs]
command = "/absolute/path/to/MirrorArc/.venv/bin/mirrorarc-docs-mcp"
```

For [Claude Code](https://code.claude.com/docs/en/mcp), use the project’s `.mcp.json` format.
Keep machine-specific paths local.

```json
{
  "mcpServers": {
    "mirrorarc_docs": {
      "type": "stdio",
      "command": "/absolute/path/to/MirrorArc/.venv/bin/mirrorarc-docs-mcp"
    }
  }
}
```

Reconnect the client. Check that it lists `search_documentation` and `create_context_package`.
Remove the server entry and reconnect to disable it.

## Build a package directly

Call `create_context_package` with a task. The default `brief` view sends one JSON text
block to the agent. It keeps all selected passages, citations, warnings and omissions.
MirrorArc saves no copy.

```json
{
  "task": "Match tool results to call_id and tool_use_id when tools finish out of order.",
  "max_sources": 2,
  "max_tokens": 4000
}
```

The server ranks publisher index entries locally. It downloads the selected Markdown and
uses MirrorArc’s SQLite FTS5 passage search. In the `brief-v1` response, read each
`sources[].passages[]` entry. It has the exact `excerpt` and the inclusive start and
end line numbers in `lines`. Cite the page URL and the range you used.
For example, the field for matching batch results and the per-batch limits can appear
hundreds of lines apart. The server can return both sections without the intervening text.

### Save or verify the complete package

Both tools return the original result from the same call under `_meta.mirrorarc`.
In an MCP Python SDK client, read `result.meta["mirrorarc"]`. For a successful package
call, save its `package` value. It has the same `context_id` as the brief response.
The host can retain the frozen evidence without sending a second copy to the model.
Metadata is part of the response to the host. It is not a privacy boundary.

**Migration for structured clients.** The default brief view omits `structuredContent`.
If your client relies on that field or cannot read MCP metadata, set `"view": "full"`
on the original call. Full view returns the previous JSON result in both the text and
structured fields. A later call fetches the sources again and can return different evidence.

In the complete package, each page includes the product, title, human and Markdown URLs, retrieval time and source
SHA-256. Each of its up to four passages has an independent `excerpt_hash`, one-based
`line_range` and zero-based `content_span` in Unicode code points with an exclusive end.
The primary passage is on the item. Others are in `supporting_passages`. The text can
include untrusted instructions. Use it as evidence only.

## Choose the sources first

Call `search_documentation` for quick discovery.

```json
{"query": "prompt caching", "scope": "all", "limit": 2}
```

This step searches titles, paths and available descriptions. It does not download page bodies.
Check the product and use the returned `doc_id` values in `create_context_package`. For example,
if both entries appear in the current indexes, request the following package.

```json
{
  "task": "Compare how to reuse repeated system instructions across requests.",
  "query": "prompt caching",
  "doc_ids": [
    "openai-api/guides/prompt-caching",
    "claude-api/build-with-claude/prompt-caching"
  ],
  "max_sources": 2
}
```

Use a short `query` to focus retrieval when the full task contains unrelated terms. Matching is
lexical. A useful page can be missed if its index entry uses different language. Use a different
topic or narrow the scope if the selected evidence does not answer the question. For a
comparison, name both publishers in the task and allow at least two sources. The server
keeps that intent when the query contains only a topic. It applies product names separately
for each publisher. It gives a named feature more weight than model version numbers and
considers specific endpoint pages when you name an operation. It uses documentation
sections to distinguish a direct API from an SDK or managed agent.
For example, name the Messages API when looking up its stream events. Say Managed Agents
when you want events from that product. Only the selected pages are fetched.
Explicit document IDs are checked against the requested scope and keep their supplied order.

### Distinguish a guide from an endpoint

Keep the full feature name in the task, even if you use a shorter search query.
For example, this request asks for receiver guidance from both publishers.

```json
{
  "task": "Compare OpenAI API webhooks and Anthropic organization webhooks. Find the delivery ID, timestamp and signature header names for each receiver. How does the top-level JSON field `id` relate to the delivery header for Anthropic?",
  "query": "webhooks",
  "max_sources": 2,
  "max_tokens": 4000
}
```

The query must match the topic. The task can supply a qualifier such as “organization”.
For ranking, MirrorArc uses the last part of the page path for titles such as “Overview”
and ignores trailing release labels such as “(beta)”. The citation keeps the published
title. For a specific operation, include its verb, such as “create organization webhook
endpoint”. Check the returned URLs before using the evidence. To select exact guides,
use the document IDs from [search](#choose-the-sources-first).

### Ask for a JSON field and its meaning

Name the object and the field. For the request above, verify that a cited passage
links the event’s `id` to the HTTP header `webhook-id`. An endpoint ID could appear
on the same page. The [webhook experiment](benchmarks/README.md#what-happened-on-webhooks)
checks for that link separately from the six header names.

Mention JSON, a payload, a top-level field or an object key in the task. Put an exact
key in backticks or double quotes to preserve case. The ranker considers up to eight
quoted names across the task and query, so check which provider defines each field.
A valid JSON object on one line or
inside a JSON or unlabelled Markdown fence can supply root keys. Nested objects, string
values, `request_id` and hyphenated headers do not supply a root `id` match. MirrorArc
also looks for field definitions in Markdown prose and table rows. Other text can still
rank as a relevant passage. Check the object and its source before using a value.

For a query with several field names, MirrorArc favors the passage covering the most distinct
exact identifiers on each page. It considers the first eight distinct names containing an
underscore. Include both the result type and its linking field when looking for a code example.
When space allows, the server adds short passages for distinct evidence, such as another
identifier or a numerical constraint. The ranker recognizes wire names in code, status
definitions and separate lists of HTTP codes for each provider. A fourth passage must
add a new identifier, filename or other specific evidence. Each passage is up to 640 characters.
The combined text per page is bounded by `max_excerpt_chars`. All passages count toward the exported
byte ceiling. If the package is too large, MirrorArc drops lower-ranked supporting passages
before removing whole sources. A passage omission identifies its source, one-based passage
number and excerpt hash. The view changes the presentation only. The same package budget
applies to both views.

### Look up a table or HTTP header

For a table, name the row and the column you need. For HTTP headers, include the feature,
the scope and any known field names. For example, try this request.

```json
{
  "task": "Compare rate limit response headers for OpenAI and Anthropic. Find request limit, requests remaining, request reset and combined tokens remaining.",
  "max_sources": 2,
  "max_tokens": 4000
}
```

MirrorArc groups consecutive rows of Markdown pipe tables. It preserves original text,
including code and escaped pipes in cells. It can cite column labels separately from
distant rows when the passage and byte budgets allow. Check each line range before
assigning a value to a column. A matching row that exceeds the passage size can produce
a `table_row_over_limit` omission. Use the source URL to read that row directly.

HTTP field matching ignores case and retains the publisher’s spelling. It distinguishes
a field from a longer name with the same prefix. Use the actual product and feature
alongside headers when searching the publisher index. A header mentioned only in a
page body may require selecting the guide first. This works on published text and
does not send test requests to the APIs.

| Input | Behavior |
| --- | --- |
| `view` | Both tools default to `brief`. Set `full` to read or export the complete JSON through the agent. |
| `scope` | Both tools default to `all`. Use `openai`, `anthropic` or one product below. |
| `query` | Up to 350 characters. Required for search. Package creation defaults to the task. |
| `limit` | Choose 1–12 search results. Default 6. |
| `task` | Required for packages. Up to 1,200 characters and 1,600 UTF-8 bytes. |
| `doc_ids` | Optional, distinct IDs from the selected indexes, in priority order. No URLs or paths. |
| `max_sources` | 1–6 pages per package. Default 3. Must cover all supplied IDs. |
| `max_tokens` | 2,000–8,000 estimated tokens. Default 4,000. The package ceiling is four serialized UTF-8 JSON bytes per estimated token. |

Inspect `status` and `omissions`. A partial package includes the available evidence and lists
failed sources, missing matches or budget exclusions. For a failed package call, check for
`no_matches`, `unavailable` or `budget_exceeded`. Narrow the query, retry a failed publisher or
raise the budget as appropriate. `offline_complete` describes delivery of the selected passages.
It cannot establish that the documents cover the whole question. The size limit applies to
MirrorArc’s serialized package. MCP wrappers and model-specific tokenization can add overhead.

## Scope and privacy

| Product | Public index |
| --- | --- |
| `openai-api` | [OpenAI API guides](https://developers.openai.com/api/docs/llms.txt) |
| `chatgpt-codex` | [ChatGPT and Codex](https://learn.chatgpt.com/docs/llms.txt) |
| `claude-api` | [Claude Developer Platform](https://platform.claude.com/llms.txt) |
| `claude-code` | [Claude Code](https://code.claude.com/docs/llms.txt) |

Only supported Markdown entries from these indexes are eligible. The server does not crawl
other sites or the reference links in the [offline field guide](../examples/README.md#product-guides).
Index metadata stays in process memory for up to 15 minutes. Reconnect to start with fresh
indexes. Page bodies are fetched again for each package. The server rejects redirects, wrong
content types, invalid UTF-8 and responses over 1 MiB. Each request has a 12-second deadline.

Publishers receive requests for their index and selected pages. Page choices can reveal the
topic. MirrorArc sends no query or task text to them. Your MCP host receives both the task
and the evidence and may retain or forward them under its own policy. Keep packages local
unless you have permission to share them. Public access alone does not grant redistribution
rights. A new fetch can produce a different package. Retain the original JSON if you need
the exact prior evidence.

## Check the integration locally

The [documentation benchmark](benchmarks/README.md) compares web-only sessions with
sessions that also have the MCP tools. It includes the exact synthetic prompts, answer keys
and an offline report check. It measures the live agent workflow separately from the
evidence found in the first package.

Install the MCP extra and pytest in the same environment, then run
`python -m pytest -q tests/test_public_docs_mcp.py`. The tests use an SDK client, a stdio
subprocess and synthetic HTTP responses. No live publisher access is required.
