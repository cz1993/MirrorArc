---
title: Claude schema · Handle unfinished responses
type: source-ref
status: active
domain: claude-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Claude schema · Handle unfinished responses

MirrorArc exercise for ordinary, non-resumable Messages requests. Inspect `stop_reason` before accepting a response against the schema.

- `end_turn` includes a full record for parcel B, but the request named A.
- `max_tokens` leaves the status field unfinished.
- `refusal` returns no usable record.

## Check the result

Reject the ID mismatch after parsing the first response. Route the second to bounded recovery or a visible incomplete result. Treat the refusal separately. None of these responses should update the parcel ledger.

[[26_claude-api/schema|Return to the practice]]

> [Stop reasons and fallback](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) · Claude Platform docs · Ordinary Messages API responses · Checked 2026-12-25
> MirrorArc test case · Independent example · Publisher page linked only.
