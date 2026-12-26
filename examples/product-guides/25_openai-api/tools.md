---
title: OpenAI API · Match function calls to results
type: source-ref
status: active
domain: openai-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://developers.openai.com/api/docs/guides/function-calling
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# OpenAI API · Match function calls to results

Define the tools the application can use. Give each function a clear purpose and an argument schema. For each `function_call` in the response output, parse the arguments and check that the requested lookup is allowed before dispatch.

## Return the result

When managing history yourself, carry the response output forward, including any required reasoning items. Send a `function_call_output` item for each call, using its `call_id` and the serialized result in `output`. Avoid pairing results by array position.

## Know when to stop

Allow for zero or several calls. Bound the number of rounds. Stop on failure, refusal or incomplete output and report unresolved lookups instead of inventing status.

[[25_openai-api/tools-case|Try the test case]]

> [Function calling](https://developers.openai.com/api/docs/guides/function-calling) · OpenAI API docs · Responses API tool calling flow · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
