---
title: Codex skills · Test when a review starts
type: source-ref
status: active
domain: codex
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://openai.com/index/introducing-the-codex-app/
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Codex skills · Test when a review starts

MirrorArc exercise for a team that reviews release notes every Friday. The product post illustrates how skills bundle a repeatable workflow. The invocation setting belongs to the current guide.

## Two prompts

- Explicit request — `$release-check Compare the draft to the changes below.` The draft promises PDF labels. The change list adds PNG labels only.
- Ordinary request — `Fix the spelling in the heading.`

## Check the result

The first review should flag PDF as unsupported and point to PNG. With implicit invocation disabled, the spelling task should leave the skill idle. Neither task authorizes publishing.

[[23_codex/skills|Return to the practice]]

> [Introducing the Codex app](https://openai.com/index/introducing-the-codex-app/) · OpenAI product post · 2026-02-02 · Skills · Checked 2026-12-25
> MirrorArc test case · Independent example · Publisher page linked only.
