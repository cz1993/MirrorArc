---
title: Claude tools · Test partial failure
type: source-ref
status: active
domain: claude-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://www.anthropic.com/research/writing-tools-for-agents
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Claude tools · Test partial failure

MirrorArc exercise for tools that return small, useful results. Inspect both tool messages and the final answer to see whether the agent can recover from an invalid input.

- `t1` requests parcel A. It returns delayed.
- `t2` supplies an invalid identifier. Its failure arrives first.

## Check the result

Send both result blocks in the next user turn. Associate the error with `t2` and explain the expected identifier format. Associate delayed with `t1`. The final answer should report A’s status and ask for a corrected second ID. A second dispatch attempt with unchanged invalid input fails the test.

[[26_claude-api/tools|Return to the practice]]

> [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents) · Anthropic engineering article · 2025-09-11 · Checked 2026-12-25
> MirrorArc test case · Independent example · Publisher page linked only.
