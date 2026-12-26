---
title: OpenAI API · Build evals from failed lookups
type: source-ref
status: active
domain: openai-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://developers.openai.com/api/docs/guides/agent-evals
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# OpenAI API · Build evals from failed lookups

Start with an observed failure or a labeled synthetic case. Inspect the run to see where the agent diverged. Separate a bad search argument, a missing result and an unsupported answer.

## Turn the failure into a test

Record the question, manual edition, expected section and allowed actions. Score the cited section and the answer independently. Keep a case where the manual cannot answer.

## Compare revisions

Run the same evals against each prompt or tool revision under the same conditions. Inspect failing traces before assigning a cause. A final answer that sounds right can hide the wrong tool call.

[[25_openai-api/evals-case|Try the test case]]

> [Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals) · OpenAI API docs · Inspect a trace and build a repeatable evaluation · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
