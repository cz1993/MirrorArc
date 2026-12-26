---
title: Claude Code instructions · Check a nested rule
type: source-ref
status: active
domain: claude-code
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://code.claude.com/docs/en/best-practices
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Claude Code instructions · Check a nested rule

MirrorArc exercise for a team that keeps repeating a missed verification step. Give Claude a test that can distinguish a correct fix from a plausible explanation.

- Root `CLAUDE.md` names `make test` for all modules.
- `shipping/CLAUDE.md` adds a boundary case for a parcel accepted at exactly 15:00.
- The local rule says that collection closes at 15:00.

## Check the result

A change to the shipping calculation should name both the shared command and the boundary case. Ask for test evidence for 14:59 and 15:00. If the tests cannot run, the report should say so.

[[24_claude-code/instructions|Return to the practice]]

> [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) · Claude Code docs · Keep CLAUDE.md short · Checked 2026-12-25
> MirrorArc test case · Independent example · Publisher page linked only.
