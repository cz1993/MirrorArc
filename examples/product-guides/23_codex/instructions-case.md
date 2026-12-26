---
title: Codex instructions · Test a package exception
type: source-ref
status: active
domain: codex
created: '2026-12-25'
updated: '2026-12-25'
owner: MirrorArc
markdown_category: authoritative_markdown_source
authority: independent-example
source_url: https://openai.com/index/harness-engineering/
license: AGPL-3.0-or-later
source_rights: reference-only
sensitivity: public
redistribution: cleared
---

# Codex instructions · Test a package exception

MirrorArc exercise inspired by the team’s use of a small entry file that points to detailed documentation. Keep the shipping specification in `docs/labels.md` so one revision can update every caller.

- Root `AGENTS.md` says to run `make test` and consult the specification for label changes.
- `labels/AGENTS.md` suggests `make old`.
- `labels/AGENTS.override.md` replaces the package test command with `make labels-test`.

## Check the answer

From the root expect `make test`. From `labels/` expect `make labels-test` and the root pointer to the specification. If the answer combines both package files, check the start directory and begin a new session.

[[23_codex/instructions|Return to the practice]]

> [Harness engineering](https://openai.com/index/harness-engineering/) · OpenAI engineering post · 2026-02-11 · Checked 2026-12-25
> MirrorArc test case · Independent example · Publisher page linked only.
