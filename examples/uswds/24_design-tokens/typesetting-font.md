---
title: Font tokens
type: source-ref
status: active
domain: design-tokens
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/design-tokens/typesetting/font/
source_format: html
license: CC0-1.0
tags:
- uswds
- design-tokens
---

# Font tokens

> [USWDS original](https://designsystem.digital.gov/design-tokens/typesetting/font/) · Design tokens · Text extract from 2026-12-17

USWDS font tokens combine our font-family and font-size tokens into a single token that sets the font size and family together. Since USWDS font size is customized to specific font families, it’s often best to typeset them together using a font token.

The USWDS typescale is designed to display type at a consistent size regardless of the typeface. Theme font tokens use a nine-step scale drawn from a 21-step system scale. Theme and system font tokens are the only tokens we accept for setting set font family and size in official components.

Font size is output in `rem`. If you have `$theme-respect-user-font-size` set to `true` in your theme settings, the root font size is set to `100%` and typescale is calculated based on `16px`. If `$theme-respect-user-font-size` set to `false`, the root font size is set to the value of `$theme-root-font-size` and typescale is calculated based on that root.

Since both the `rem` and absolute `px` values change depending on the theme settings and the typeface, the following table displays only the `px` value of the target.

## Font normalization

To make different typefaces appear the same size at each step of the scale, the absolute size of each step in the typescale varies from typeface to typeface. Each supported typeface is regularized to a target value set by the the size of common system fonts — specifically Apple’s typeface San Francisco and Google’s typeface Roboto. Optically smaller faces like Source Sans Pro will have a relatively larger rem value at each step in the scale, and optically larger faces like Merriweather will have a relatively smaller rem value. The USWDS typeface Public Sans is developed to be optically similar to system fonts.

## Theme typescale

The nine-step theme scale should be sufficient for most project needs. First, try to use the theme scale. If your projects needs require more than nine sizes, use steps from the system scale as needed.

token

system scale

px

example

example utility

`'3xs'`

1

12px

Tallahassee

`font-sans-3xs`

`'2xs'`

3

14px

Tallahassee

`font-lang-2xs`

`'xs'`

5

16px

Tallahassee

`font-sans-xs`

`'sm'`

6

17px

Tallahassee

`font-lang-4`

`'md'`

7

18px

Tallahassee

`font-sans-md`

`'lg'`

10

24px

Tallahassee

`font-sans-lg`

`'xl'`

12

32px

Tallahassee

`font-sans-xl`

`'2xl'`

14

40px

Tallahassee

`font-sans-2xl`

`'3xl'`

16

56px

Utica

`font-sans-3xl`

## System typescale

token

px

example

example utility

`'micro'`

10px

Tallahassee

`font-sans-micro`

`1`

12px

Tallahassee

`font-sans-1`

`2`

13px

Tallahassee

`font-sans-2`

`3`

14px

Tallahassee

`font-sans-3`

`4`

15px

Tallahassee

`font-sans-4`

`5`

16px

Tallahassee

`font-sans-5`

`6`

17px

Tallahassee

`font-sans-6`

`7`

18px

Tallahassee

`font-sans-7`

`8`

20px

Tallahassee

`font-sans-8`

`9`

22px

Tallahassee

`font-sans-9`

`10`

24px

Tallahassee

`font-sans-10`

`11`

28px

Tallahassee

`font-sans-11`

`12`

32px

Tallahassee

`font-sans-12`

`13`

36px

Tallahassee

`font-sans-13`

`14`

40px

Tallahassee

`font-sans-14`

`15`

48px

Tallahassee

`font-sans-15`

`16`

56px

Tallahassee

`font-sans-16`

`17`

64px

Tallahassee

`font-sans-17`

`18`

80px

Utica

`font-sans-18`

`19`

120px

Utica

`font-sans-19`

`20`

140px

Utica

`font-sans-20`

## Setting theme typeface families

Since typescale is tied to the specific typeface, any technique that directly outputs a specific size must use both a typescale token and a type family token. Type family tokens are set with variables in your project’s theme settings.

The following typefaces have been regularized and are available in settings to the type-based settings variables:

token

font stack

`'system'`

-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif, 'Apple Color Emoji', 'Segoe UI Emoji', 'Segoe UI Symbol'

`'public-sans'`

'Public Sans Web', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif, 'Apple Color Emoji', 'Segoe UI Emoji', 'Segoe UI Symbol'

`'source-sans-pro'`

'Source Sans Pro','Helvetica Neue', 'Helvetica', 'Roboto', 'Arial', sans-serif

`'helvetica'`

'Helvetica Neue', 'Helvetica', 'Roboto', 'Arial', sans-serif

`'georgia'`

'Georgia', 'Cambria', 'Times New Roman', 'Times', serif

`'merriweather'`

'Merriweather Web', 'Georgia', 'Cambria', 'Times New Roman', 'Times', serif

`'roboto-mono'`

'Roboto Mono Web', 'Bitstream Vera Sans Mono', 'Consolas', 'Courier', monospace

`'tahoma'`

'Tahoma', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif, 'Apple Color Emoji', 'Segoe UI Emoji', 'Segoe UI Symbol'

### Type-based family tokens

Each project can choose a family from the available typefaces for monospaced, sans-serif, serif, and condensed families. The value of any of these families can be set to `false` if that family isn’t used in your project.

token

description

settings variable

`'mono'`

project monospace typeface

$theme-font-mono

`'sans'`

project sans-serif typeface

$theme-font-sans

`'serif'`

project serif typeface

$theme-font-serif

`'cond'`

project condensed typeface

$theme-font-cond

### Role-based family tokens

Next, set role-based tokens with the type-based theme variables.

token

description

settings variable

`'heading'`

project heading typeface

$theme-font-heading

`'body'`

project body typeface

$theme-font-body

`'code'`

project code typeface

$theme-font-code

`'alt'`

alternate project typeface

$theme-font-alt

## Using typescale in utilities, settings, and component Sass

You’ll access USWDS typecale units using a few different techniques, depending on your situation and coding style.

### Settings

Use the scale token when assigning a typescale unit to a settings variable.

### Utilities

The `font` utility requires both an unquoted family token and an unquoted scale token in the form `font-[family]-[size]`.

*The `font` utilities set both the font size and family.*

### Functions

Use the `font-size()` function to set the font size. The function requires both a family token and a scale token in the form `font-size([family], [scale])`.

*The `scale()` function is only for font-size.*

### Utility mixins

Use the `u-font()` mixin to set both the font size and the font family. The mixin requires both a family token and a scale token in the form `@include u-font([family], [scale])`.

Use the `u-font-size()` mixin to set the font size only. The mixin requires both a family token and a scale token in the form `@include u-font-size([family], [scale])`.

Use the `u-font-family()` mixin to set the font family only. The mixin requires a family token in the form `@include u-font-family([family])`.

*Use `u-font()` instead of using both `u-font-family()` and `u-font-size()` on a single selector, but avoid using it unneccessarily to avoid duplicate code.*
