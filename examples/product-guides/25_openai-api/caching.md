---
title: OpenAI API · Reuse a prompt prefix
type: source-ref
status: active
domain: openai-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://developers.openai.com/api/docs/guides/prompt-caching
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# OpenAI API · Reuse a prompt prefix

Keep a long, reusable manual and stable developer guidance at the beginning of `input`. Put the current parcel question and changing identifiers later. Cache reuse depends on the rendered prefix matching, including relevant settings.

## Measure reuse

On a supported model compare `usage.input_tokens_details.cached_tokens` across a first request and a repeat with a new question. Hold the model and relevant settings fixed. Record total input tokens and latency separately.

## Diagnose a miss

Check the model’s length and caching requirements, then compare the first changed token. A timestamp before the manual may defeat reuse. A shared prefix gives an opportunity for a hit, never a promise.

[[25_openai-api/caching-case|Try the test case]]

> [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) · OpenAI API docs · Prefix matching and response usage · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
