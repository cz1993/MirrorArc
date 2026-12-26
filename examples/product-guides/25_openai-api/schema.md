---
title: OpenAI API · Validate structured output
type: source-ref
status: active
domain: openai-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://developers.openai.com/api/docs/guides/structured-outputs
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# OpenAI API · Validate structured output

For the final reply in the Responses API, set `text.format` to a named `json_schema` format with `strict` enabled on a supported model. Use function calling separately when the model needs an application operation.

## Define a small contract

Require `parcel_id` and `status`. Limit status to `sent`, `delayed` or `unknown`. Close the object with `additionalProperties: false`. A defined unknown value gives the model a way to represent missing evidence.

## Check before acting

Handle request errors, incomplete responses and refusals before parsing the structured answer. Verify that the returned ID and status agree with the source. A schema can enforce shape while a fact is still wrong.

[[25_openai-api/schema-case|Try the test case]]

> [Structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs) · OpenAI API docs · Structured responses and function calling · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
