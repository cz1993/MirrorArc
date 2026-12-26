---
title: OpenAI caching · Test a changing timestamp
type: source-ref
status: active
domain: openai-api
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://openai.com/index/api-prompt-caching/
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# OpenAI caching · Test a changing timestamp

MirrorArc experiment for a support manual sent with many questions. The launch post illustrates reuse across requests. Its original prices and model list are historical.

- Layout A begins with a changing timestamp, followed by the manual and a question.
- Layout B starts with the same manual on every request, then supplies the timestamp and question.

## Check the result

In an approved test, warm each layout and repeat with matched questions. Compare cached input tokens across several runs. B preserves a longer reusable prefix. Report the observed counts before making a cost claim. The exercise supplies no measured savings.

[[25_openai-api/caching|Return to the practice]]

> [Prompt Caching in the API](https://openai.com/index/api-prompt-caching/) · OpenAI announcement · 2024-10-01 · Checked 2026-12-25
> MirrorArc test case · Independent example · Publisher page linked only.
