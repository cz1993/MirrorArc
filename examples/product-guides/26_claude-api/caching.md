---
title: Claude API · Choose a cache breakpoint
type: source-ref
status: active
domain: claude-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Claude API · Choose a cache breakpoint

For repeated questions about one manual, place an explicit `cache_control` marker with `type` set to `ephemeral` on the last stable content block. Put each changing question after it. For growing conversations, the top-level option can move the breakpoint automatically.

## Read the usage counters

Compare `usage.cache_creation_input_tokens` for writes with `usage.cache_read_input_tokens` for reused input. Measure the remaining `usage.input_tokens` separately.

## Diagnose a miss

Check the model’s minimum cacheable length, the lifetime and the stable prefix. A short prompt can produce zero reads and writes without raising an error. Verify the caching options supported by your provider.

[[26_claude-api/caching-case|Try the test case]]

> [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · Claude Platform docs · Automatic caching and explicit breakpoints · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
