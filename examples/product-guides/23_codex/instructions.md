---
title: Codex · Scope instructions with AGENTS.md
type: source-ref
status: active
domain: codex
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://learn.chatgpt.com/docs/agent-configuration/agents-md
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Codex · Scope instructions with AGENTS.md

Start Codex in the directory where the work belongs. At startup it reads personal guidance, then checks the project root through the working directory in order. A nearer instruction can override an earlier one.

## Where a rule belongs

Put the common test command in the root `AGENTS.md`. Put package exceptions inside the package. Within one directory, Codex prefers `AGENTS.override.md` to `AGENTS.md` and takes at most one file.

## Verify the scope

Start a fresh session in each directory and ask which files supplied the active test command. Check the paths it reports against the files on disk. A missing instruction may be outside the search path or beyond the document size limit.

[[23_codex/instructions-case|Try the test case]]

> [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · OpenAI · Instruction discovery and merge order · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
