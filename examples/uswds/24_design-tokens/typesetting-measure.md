---
title: Measure (line length) tokens
type: source-ref
status: active
domain: design-tokens
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/design-tokens/typesetting/measure/
source_format: html
license: CC0-1.0
tags:
- uswds
- design-tokens
---

# Measure (line length) tokens

> [USWDS original](https://designsystem.digital.gov/design-tokens/typesetting/measure/) · Design tokens · Text extract from 2026-12-17

USWDS has 6 measure tokens to control the reading length of lines in a block of text.

## Measure tokens

Measure is output in `ex` units, where `1ex` is equivalent to the height of an 'x' character in the desired font. The first section of each example below is 4 alphabets long.

| Token | Example | Value |
| --- | --- | --- |

| `1` | **a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz  You never see a frog so modest and straightforward as he was, for all he was so gifted. And when it come to fair and square jumping on a dead level, he could get over more ground at one straddle than any animal of his breed you ever see. Jumping on a dead level was his strong suit, you understand; and when it come to that, Smiley would ante up money on him as long as he had a red. Smiley was monstrous proud of his frog, and well he might be, for fellers that had traveled and been everywheres, all said he laid over any frog that ever they see. | 44ex |

| `2` | **a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz  You never see a frog so modest and straightforward as he was, for all he was so gifted. And when it come to fair and square jumping on a dead level, he could get over more ground at one straddle than any animal of his breed you ever see. Jumping on a dead level was his strong suit, you understand; and when it come to that, Smiley would ante up money on him as long as he had a red. Smiley was monstrous proud of his frog, and well he might be, for fellers that had traveled and been everywheres, all said he laid over any frog that ever they see. | 60ex |

| `3` | **a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz  You never see a frog so modest and straightforward as he was, for all he was so gifted. And when it come to fair and square jumping on a dead level, he could get over more ground at one straddle than any animal of his breed you ever see. Jumping on a dead level was his strong suit, you understand; and when it come to that, Smiley would ante up money on him as long as he had a red. Smiley was monstrous proud of his frog, and well he might be, for fellers that had traveled and been everywheres, all said he laid over any frog that ever they see. | 64ex |

| `4` | **a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz  You never see a frog so modest and straightforward as he was, for all he was so gifted. And when it come to fair and square jumping on a dead level, he could get over more ground at one straddle than any animal of his breed you ever see. Jumping on a dead level was his strong suit, you understand; and when it come to that, Smiley would ante up money on him as long as he had a red. Smiley was monstrous proud of his frog, and well he might be, for fellers that had traveled and been everywheres, all said he laid over any frog that ever they see. | 68ex |

| `5` | **a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz  You never see a frog so modest and straightforward as he was, for all he was so gifted. And when it come to fair and square jumping on a dead level, he could get over more ground at one straddle than any animal of his breed you ever see. Jumping on a dead level was his strong suit, you understand; and when it come to that, Smiley would ante up money on him as long as he had a red. Smiley was monstrous proud of his frog, and well he might be, for fellers that had traveled and been everywheres, all said he laid over any frog that ever they see. | 72ex |

| `6` | **a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz  You never see a frog so modest and straightforward as he was, for all he was so gifted. And when it come to fair and square jumping on a dead level, he could get over more ground at one straddle than any animal of his breed you ever see. Jumping on a dead level was his strong suit, you understand; and when it come to that, Smiley would ante up money on him as long as he had a red. Smiley was monstrous proud of his frog, and well he might be, for fellers that had traveled and been everywheres, all said he laid over any frog that ever they see. | 88ex |

| `'none'` | **a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz**a**bcdefghijklmnopqrstuvwxyz  You never see a frog so modest and straightforward as he was, for all he was so gifted. And when it come to fair and square jumping on a dead level, he could get over more ground at one straddle than any animal of his breed you ever see. Jumping on a dead level was his strong suit, you understand; and when it come to that, Smiley would ante up money on him as long as he had a red. Smiley was monstrous proud of his frog, and well he might be, for fellers that had traveled and been everywheres, all said he laid over any frog that ever they see. | none |

## Using measure tokens

Your context and coding style determine how you access USWDS measure tokens in code.

| Context | Usage | Example |
| --- | --- | --- |
| function | measure(measure) | max-width: measure(`3`) |
| mixin | u-measure(measure) | @include u-measure(`'none'`) |
| setting | measure | $theme-text-measure: `5` |
| utility | .measure-measure | .measure-`3` |

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-05-15 | N/A | - Guidance | No | **Updated the setting code example in “Using measure tokens” section.** More information: uswds-site#2379 |
