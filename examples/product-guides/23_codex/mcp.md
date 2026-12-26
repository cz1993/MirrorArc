---
title: Codex · Limit an MCP server to manual lookup
type: source-ref
status: active
domain: codex
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://learn.chatgpt.com/docs/extend/mcp?surface=cli
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Codex · Limit an MCP server to manual lookup

Use a trusted server that exposes the manual you need. Check whether the connection belongs in personal `~/.codex/config.toml` or project `.codex/config.toml`. Codex reads project configuration for trusted projects.

## Limit the tools

Under the relevant `mcp_servers` entry, use `enabled_tools` to name the lookups the task needs. Check the actual server’s tool names first. Keep sign-in material out of shared files.

## Check the connection

Compare configured servers in `codex mcp list` with active servers in `/mcp`. A configured name alone does not prove that a documentation query will succeed. Check a known heading and URL before relying on the result.

[[23_codex/mcp-case|Try the test case]]

> [Model Context Protocol](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) · OpenAI · Codex CLI configuration · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
