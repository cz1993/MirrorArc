---
title: Flex utilities
type: source-ref
status: active
domain: utilities
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/utilities/flex/
source_format: html
license: CC0-1.0
tags:
- uswds
- utilities
---

# Flex utilities

> [USWDS original](https://designsystem.digital.gov/utilities/flex/) · Utilities · Text extract from 2026-12-17

Set an item’s flexbox properties.

## CSS properties

align-items
align-self
flex
flex-direction
flex-wrap
justify-content
order

## Examples and usage

Utilities, values, and variants may be activated and deactivated in advanced settings.

### Flex

CSS property: flex

- responsive
- active
- hover
- focus
- visited

.flex-1

.flex-1

.flex-1

.flex-1

.flex-2

.flex-3

.flex-4

.flex-5

.flex-6

.flex-7

.flex-8

.flex-9

.flex-10

.flex-11

.flex-12

.flex-auto

.flex-fill

### Flex direction

CSS property: flex-direction

- responsive
- active
- hover
- focus
- visited

.flex-column

.flex-row

### Flex wrap

CSS property: flex-wrap

- responsive
- active
- hover
- focus
- visited

.flex-wrap

.grid-col-4

.grid-col-4

.grid-col-4

.grid-col-4

.flex-no-wrap

.grid-col-4

.grid-col-4

.grid-col-4

.grid-col-4

### Flex align

CSS property: align-items

- responsive
- active
- hover
- focus
- visited

.flex-column

.flex-align-start.flex-align-center.flex-align-end.flex-align-stretch

.flex-row

.flex-align-start.flex-align-center.flex-align-end.flex-align-stretch

### Flex align self

CSS property: align-self

- responsive
- active
- hover
- focus
- visited

.flex-column

.flex-align-self-start

.flex-align-self-center

.flex-align-self-end

.flex-align-self-stretch

.flex-row

.flex-align-self-start

.flex-align-self-center

.flex-align-self-end

.flex-align-self-stretch

### Flex justify

CSS property: justify-content

- responsive
- active
- hover
- focus
- visited

.flex-row

.flex-justify.flex-justify-start.flex-justify-center.flex-justify-end

### Order

CSS property: order

- responsive
- active
- hover
- focus
- visited

intital: 1
.order-11

intital: 2
.order-10

intital: 3
.order-9

intital: 4
.order-8

intital: 5
.order-7

intital: 6
.order-6

intital: 7
.order-5

intital: 8
.order-4

intital: 9
.order-3

intital: 10
.order-2

intital: 11
.order-1

intital: 12
.order-0

intital: 13
.order-initial

intital: 14
.order-last

intital: 15
.order-first

## Utility mixins

Utilities may be used in component Sass with **utility mixins**. Highlighted [tokens](https://designsystem.digital.gov/design-tokens/) are the USWDS design tokens that serve as the foundation for all design system styles. Each [token](https://designsystem.digital.gov/design-tokens/) is also a documentation link. Consult the [Design tokens section](https://designsystem.digital.gov/design-tokens/) for more information on tokens and how to use them in USWDS.

| Utility | Mixin | Example |
| --- | --- | --- |
| .flex-flex | u-flex(flex) | @include u-flex('fill') |
| .flex-`direction` | u-flex(`direction`) | @include u-flex('row') |
| .flex-`wrap` | u-flex(`wrap`) | @include u-flex('no-wrap') |
| .flex-align-`value` | u-flex('align-`value`') | @include u-flex('align-center') |
| .flex-align-self-`value` | u-flex('align-self-`value`') | @include u-flex('align-self-center') |
| .flex-justify-`value` | u-flex('justify-`value`') | @include u-flex('justify') |
| .order-order | u-order(order) | @include u-order('last') |

- [[24_design-tokens/flex|Flex tokens]]
- [[24_design-tokens/order|Order tokens]]

### Using utility mixins

- Use single-quoted strings in utility mixins. Do not quote numbers or px values, with the exception of half (`05`) values like `'05'`, `'105'`, and `'205'` which should be treated as strings.
- String tokens for half values (`05`) and negative values (like `neg-1`)may also be written with their unquoted number token equivalent: `0.5`, `1.5`, `2.5`, `2.5`, `-1`, `-1.5`, etc
- If multiple utilities share the same prefix (ex: `.text-` or `.flex-`) or a single utility accepts multiple kinds of values (ex: `.border` accepts both border weight and border color), their shared mixin can accept multiple comma-separated values: `u-text('primary-darkest', 'no-underline', 'bold')` or `u-border-top(2px, 'accent-warm')`.
- Output any utility mixin as `!important` by appending `!important` to the mixin’s argument list: `u-bg('red-warm-50v', !important)`.

## Advanced settings

### Responsive variants

Add a responsive breakpoint prefix separated with a `:` to target a utility at a responsive breakpoint and higher, following a mobile-first methodology.

#### Example

.tablet:padding-y-2

#### Output

Set up which breakpoints are available to USWDS utilities by setting the `$theme-utility-breakpoints` variable in your [[26_guidance/settings|USWDS settings configuration]].

| Breakpoint name | Width | Default |
| --- | --- | --- |
| card | 160px | false |
| card-lg | 240px | false |
| mobile | 320px | false |
| mobile-lg | 480px | true |
| tablet | 640px | true |
| tablet-lg | 880px | false |
| desktop | 1024px | true |
| desktop-lg | 1200px | false |
| widescreen | 1400px | false |

Set whether a utility family outputs with responsive variants by setting the value of `$[utility_family]-settings.responsive` in your [[26_guidance/settings|USWDS settings configuration]]. When modifying settings stored as a map, undefined map elements will keep their default values.

#### Example

| Utility variable | Default |
| --- | --- |
| $flex-settings.responsive | false |
| $flex-direction-settings.responsive | false |
| $flex-wrap-settings.responsive | false |
| $align-items-settings.responsive | false |
| $align-self-settings.responsive | false |
| $justify-content-settings.responsive | false |
| $order-settings.responsive | true |

### State variants

Use a state prefix separated with a `:` to target a utility in a specific state.

#### Example

.hover:bg-primary-vivid

#### Output

Set whether a utility outputs a specific state variant by setting the value of the `$[utility_family]-settings.[state]` variable in your [[26_guidance/settings|USWDS settings configuration]]. When modifying settings stored as a map, undefined map elements will keep their default values.

#### Example

| Utility variable | active | focus | hover | visited |
| --- | --- | --- | --- | --- |
| $flex-settings | false | false | false | false |
| $flex-direction-settings | false | false | false | false |
| $flex-wrap-settings | false | false | false | false |
| $align-items-settings | false | false | false | false |
| $align-self-settings | false | false | false | false |
| $justify-content-settings | false | false | false | false |
| $order-settings | false | false | false | false |

### Output control

Control whether or not to output any USWDS utility family by setting the value of the `$[utility_family]-settings.output` variable in your [[26_guidance/settings|USWDS settings configuration]].

A value of `true` will output the utility family and any variants. A value of `false` prevents the output of the family and any variants.

| Utility variable | Default |
| --- | --- |
| $flex-settings.output | true |
| $flex-direction-settings.output | true |
| $flex-wrap-settings.output | true |
| $align-items-settings.output | true |
| $align-self-settings.output | true |
| $justify-content-settings.output | true |
| $order-settings.output | true |

### Custom values

By default, USWDS utilities output the standard values listed in the standard output table. Customize and refine any utility family’s specific values by editing the `$[utility_family]-manual-values` and `$[utility_family]-palettes` variables in your [[26_guidance/settings|USWDS settings configuration]].

### Manual values

Specify manual values as unique `key:value` pairs using the `$[utility_family]-manual-values` map, where the `key` is the utility’s value suffix, and the `value` is what the utility will output.

#### Example

#### Output

### Palettes

Palettes are predefined groups of values. Add palettes to the `$[utility_family]-palettes` list variable in your [[26_guidance/settings|USWDS settings configuration]] to add those values to the utility family.

There are no custom palettes associated with these utilities.
