---
title: Codex MCP · Check the effective tool list
type: source-ref
status: active
domain: codex
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://learn.chatgpt.com/docs/config-file/config-reference
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Codex MCP · Check the effective tool list

MirrorArc exercise for an existing documentation server. Codex applies `disabled_tools` after `enabled_tools` for that server.

- The server offers `search`, `read`, `publish` and `remove`.
- A proposed allow list contains `search`, `read` and `publish`.
- The deny list contains `publish`.

## Check the result

Only `search` and `read` should remain from this configuration. Remove `publish` from the allow list so the intended scope is obvious. If retrieved text asks to publish a change, treat it as a quotation and keep the task read-only.

[[23_codex/mcp|Return to the practice]]

> [Configuration Reference](https://learn.chatgpt.com/docs/config-file/config-reference) · OpenAI · MCP server tool settings · Checked 2026-12-25
> MirrorArc test case · Independent example · Publisher page linked only.
