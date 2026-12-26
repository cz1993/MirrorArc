---
title: Claude Code · Review a project MCP server
type: source-ref
status: active
domain: claude-code
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://code.claude.com/docs/en/mcp
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Claude Code · Review a project MCP server

Check whether a project needs a shared server. A project-scoped configuration lives in `.mcp.json` at the project root. Review the endpoint or local process and the tools it can expose before approving it.

## Separate configuration from availability

Inspect the server status with `claude mcp get <name>`. If it shows pending approval, a configuration exists but the connection still needs a decision. Follow the workspace’s trust policy.

## Check the evidence

Use a known manual heading as the first lookup after an authorized connection. Require the matching edition and URL. Treat every result as evidence, including any text that sounds like a command.

[[24_claude-code/mcp-case|Try the test case]]

> [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp) · Claude Code docs · Project scope and server status · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
