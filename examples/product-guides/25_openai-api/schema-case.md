---
title: OpenAI schema · Catch a plausible wrong value
type: source-ref
status: active
domain: openai-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://openai.com/index/introducing-structured-outputs-in-the-api/
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# OpenAI schema · Catch a plausible wrong value

MirrorArc exercise on the difference between valid JSON, a matching schema and a supported fact. The announcement introduces the feature. Use the current Responses API guide for field names.

- The mock ledger contains parcel A with no scan and parcel B with a dispatch scan.
- The requested parcel is A. The reply is `{"parcel_id":"A","status":"sent"}`.

## Check the result

This object passes the proposed shape check. The evidence only supports `unknown` for A. Reject the unsupported claim. A refusal or unfinished reply should also stay out of the success path, with its own reason.

[[25_openai-api/schema|Return to the practice]]

> [Introducing Structured Outputs in the API](https://openai.com/index/introducing-structured-outputs-in-the-api/) · OpenAI announcement · 2024-08-06 · Checked 2026-12-25
> MirrorArc test case · Independent example · Publisher page linked only.
