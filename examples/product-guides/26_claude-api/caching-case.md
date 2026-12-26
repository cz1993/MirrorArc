---
title: Claude caching · Tell a write from a hit
type: source-ref
status: active
domain: claude-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://claude.com/resources/articles/prompt-caching
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Claude caching · Tell a write from a hit

MirrorArc exercise for repeated questions about a stable handbook. Use the current API guide for available caching options. The figures below are synthetic counters.

- Request A shows 8,000 tokens written, 0 read and 40 uncached.
- Request B shows 0 written, 8,000 read and 55 uncached.

## Check the result

Only B shows reuse. B processes 8,055 input tokens in total when the three categories are combined. The counters alone cannot establish latency or a particular price. If the manual changes, capture a new baseline.

[[26_claude-api/caching|Return to the practice]]

> [Prompt caching with Claude](https://claude.com/resources/articles/prompt-caching) · Anthropic product article · Repeated document questions · Checked 2026-12-25
> MirrorArc test case · Independent example · Publisher page linked only.
