---
title: Codex · Turn a checklist into a skill
type: source-ref
status: active
domain: codex
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://learn.chatgpt.com/docs/build-skills
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Codex · Turn a checklist into a skill

Give one repeated job a narrow description. For a project skill, create `.agents/skills/release-check/SKILL.md` with `name` and `description` in its YAML header. Keep the steps short and link to longer examples from the body.

## Control invocation

For a review that must start deliberately, set `policy.allow_implicit_invocation` to `false` in the skill’s `agents/openai.yaml`. The explicit `$release-check` invocation remains available.

## Check the result

Describe the expected input and the evidence to return. A review of a draft should only produce findings. Publication would require a separate decision.

[[23_codex/skills-case|Try the test case]]

> [Build skills](https://learn.chatgpt.com/docs/build-skills) · OpenAI · Skill discovery and optional metadata · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
