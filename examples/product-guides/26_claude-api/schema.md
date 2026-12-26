---
title: Claude API · Request a JSON schema
type: source-ref
status: active
domain: claude-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://platform.claude.com/docs/en/build-with-claude/structured-outputs
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Claude API · Request a JSON schema

On a supported model, supply the reply schema through `output_config.format` with `type` set to `json_schema`. This is a contract for the model’s reply. Strict tool use addresses the separate problem of tool inputs.

## Define the output

Use a closed object with required `parcel_id` and `status` fields, `additionalProperties: false` and a small status enum that includes `unknown`. Confirm that the selected model supports the requested schema features.

## Verify the record

Check how the turn ended before parsing. After validation, compare the ID with the requested parcel and verify the status against the supplied evidence. Reject a well-formed result for another parcel.

[[26_claude-api/schema-case|Try the test case]]

> [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) · Claude Platform docs · JSON outputs · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
