---
title: Claude Code · Put instructions near the work
type: source-ref
status: active
domain: claude-code
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://code.claude.com/docs/en/memory
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Claude Code · Put instructions near the work

Put shared build commands in `CLAUDE.md` at the repository root. For a rule that only matters inside `shipping/`, use `shipping/CLAUDE.md` or a path-scoped rule.

## When the rule loads

Claude Code loads instructions from the working directory and its ancestors at launch. It can load instructions below that directory when it works with files there. Starting at the root does not preload every module.

## Verify the scope

From the root, ask for the shared test command. Then ask Claude to inspect a shipping file and describe which extra rules apply. Keep required enforcement in automated checks, since written guidance alone cannot enforce a build rule.

[[24_claude-code/instructions-case|Try the test case]]

> [How Claude remembers your project](https://code.claude.com/docs/en/memory) · Claude Code docs · How CLAUDE.md files load · Checked 2026-12-25
> MirrorArc practice · Independent example · Publisher page linked only.
