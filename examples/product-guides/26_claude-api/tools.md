---
title: Claude API · Answer each tool request
type: source-ref
status: active
domain: claude-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Claude API · Answer each tool request

For ordinary synchronous client tools, keep the full assistant content. Process each `tool_use` block after validating its arguments and checking access. Return results in the immediately following `user` message.

## Pair each result

Begin that message with one `tool_result` block per request. Set `tool_use_id` to the original block’s `id`. Put any extra text after the results. For a failed lookup set `is_error` to `true` and include a useful explanation.

## Bound the loop

Cap the number of turns and stop on an unexpected response. A failed tool result must remain distinguishable from a genuine empty result. Asynchronous tools have separate handling rules.

[[26_claude-api/tools-case|Try the test case]]

> [Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) · Claude Platform docs · Client tools and result blocks · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
