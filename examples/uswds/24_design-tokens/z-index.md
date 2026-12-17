---
title: Z-index tokens
type: source-ref
status: active
domain: design-tokens
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/design-tokens/z-index/
source_format: html
license: CC0-1.0
tags:
- uswds
- design-tokens
---

# Z-index tokens

> [USWDS original](https://designsystem.digital.gov/design-tokens/z-index/) · Design tokens · Text extract from 2026-12-17

Z-index tokens determine an item’s position in the stacking order.

## Z-index tokens

Token

Value

`'auto'`
auto

`'top'`
99999

`500`
500

`400`
400

`300`
300

`200`
200

`100`
100

`0`
0

`'bottom'`
-100

## Using z-index tokens

Your context and coding style determine how you access USWDS z-index tokens in code.

| Context | Usage | Example |
| --- | --- | --- |
| function | z-index(z-index) z(z-index) | z-index: z-index(`'bottom'`) z-index: z(`'bottom'`) |
| mixin | u-z(z-index) | @include u-z(`'bottom'`) |
| setting | z-index | $theme-subnav-z-index: `'top'` |
| utility | .z-z-index | .z-`top` |
