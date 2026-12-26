---
title: Claude Code · Make a review skill manual
type: source-ref
status: active
domain: claude-code
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://code.claude.com/docs/en/skills
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Claude Code · Make a review skill manual

Place a project checklist in `.claude/skills/release-check/SKILL.md`. Describe the input and output in the header and set `disable-model-invocation: true` for a user-started workflow. Run it deliberately with `/release-check`.

## Keep the steps inspectable

Ask for the draft, the approved change list and a table of unsupported claims. Reference a longer style guide in a separate file the skill can read when needed.

## Check the boundary

Try a related proofreading prompt without the slash command. The skill should remain idle. Starting a review grants no authority to send the draft or change a release.

[[24_claude-code/skills-case|Try the test case]]

> [Extend Claude with skills](https://code.claude.com/docs/en/skills) · Claude Code docs · Invocation control · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
