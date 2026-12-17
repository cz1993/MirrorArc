---
title: Font family tokens
type: source-ref
status: active
domain: design-tokens
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/design-tokens/typesetting/font-family/
source_format: html
license: CC0-1.0
tags:
- uswds
- design-tokens
---

# Font family tokens

> [USWDS original](https://designsystem.digital.gov/design-tokens/typesetting/font-family/) · Design tokens · Text extract from 2026-12-17

USWDS font family tokens allow designers and developers to set font family either by the type of font or the role the font plays in the design.

Please see the [Typesetting](https://designsystem.digital.gov/design-tokens/typesetting) section for more about font size normalization and how USWDS uses `size` and `family` tokens for typesetting.

## Available fonts

The following fonts have normalization metadata in USWDS, and are available to settings variables as tokens:

| Token | Value |
| --- | --- |

| `'georgia'` | "Georgia", "Cambria", "Times New Roman", "Times", serif |

| `'helvetica'` | "Helvetica Neue", "Helvetica", "Roboto", "Arial", sans-serif |

| `'merriweather'` | "Merriweather Web", "Georgia", "Cambria", "Times New Roman", "Times", serif |

| `'open-sans'` | "Open Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol" |

| `'public-sans'` | "Public Sans Web", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol" |

| `'roboto-mono'` | "Roboto Mono Web", "Roboto Mono Web", "Bitstream Vera Sans Mono", "Consolas", "Courier", monospace |

| `'source-sans-pro'` | "Source Sans Pro", "Helvetica Neue", "Helvetica", "Roboto", "Arial", sans-serif |

| `'system'` | -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol" |

| `'tahoma'` | "Tahoma", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol" |

| `'verdana'` | "Verdana", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol" |

## Type-based tokens

Type based tokens set the font family value based on the *type* of the requested font: **icon**, **language**, **monospaced**, **sans-serif**, **serif**, and **condensed** families.

| Token | Default | Settings variable |
| --- | --- | --- |

| `'cond'` | false | $theme-font-type-cond |

| `'icon'` | false | $theme-font-type-icon |

| `'lang'` | false | $theme-font-type-lang |

| `'mono'` | 'roboto-mono' | $theme-font-type-mono |

| `'sans'` | 'source-sans-pro' | $theme-font-type-sans |

| `'serif'` | 'merriweather' | $theme-font-type-serif |

## Role-based tokens

Role-based tokens set the font family value based on the *role* the face plays in the project: **heading**, **body**, **ui**, **code**, and **alternate**.

| Token | Default | Settings variable |
| --- | --- | --- |

| `'alt'` | 'serif' | $theme-font-role-alt |

| `'body'` | 'sans' | $theme-font-role-body |

| `'code'` | 'mono' | $theme-font-role-code |

| `'heading'` | 'serif' | $theme-font-role-heading |

| `'ui'` | 'sans' | $theme-font-role-ui |

## Customizing family tokens

Customize the values of type and role family tokens with available font tokens in your project’s [[26_guidance/settings|settings configuration]].

**First, use font tokens to define the [[26_guidance/settings|$theme-font-type-]] settings variables.** These settings define the value of the type family tokens. Set any unused types to `false`.

**Then use the type tokens you just set to define the [[26_guidance/settings|$theme-font-role-]] settings variables.** These settings define the value of the role family tokens. Set any unused types to `false`.

## Using family tokens

Your context and coding style determine how you access USWDS family tokens in code.

Context

Usage

Example

function

family(family)

font-family: family(`'body'`);

mixin
font-family

u-font-family(family)

@include u-font-family(`'sans'`)

mixin
font-family
font-size

u-font(family, [[24_design-tokens/typesetting-font-size|size]])

@include u-font(`'body'`, `'2xl'`)

setting

family

$theme-prose-font-family: `'body'`;

utility
font-family

.font-family-family

.font-family-`body`

utility
font-family
font-size

.font-family-[[24_design-tokens/typesetting-font-size|size]]

.font-`body`-`2xl`

## Adding fonts to USWDS

If you need to use a font that isn’t included in USWDS Available Fonts, you can add a new font to your USWDS project. There are two typical scenarios for this:

1. Adding a font from a hosting service
2. Adding a self-hosted font

### Adding a font from a hosting service

If you’re importing a font from an open source font web directory, the steps will generally look like this:

1. In your HTML files, add a reference to the JavaScript and/or CSS files provided by the font hosting service.
2. In your [[26_guidance/settings|settings configuration]], tell `$theme-typeface-tokens` to create a new typeface token. In the code example, we are creating a new typeface token for `Lato`:
3. Then tell `$theme-font-type-[font type]` to use the new typeface token in your theme. In this example, we are associating `Lato` with the `sans` font type.
4. It works! Now everything that uses the `sans` token will use the custom `Lato` font stack. The CSS will now include something like this:

### Adding a self-hosted font

If you want to add a font that will be hosted in your project, you’ll need to:

1. Copy font files into your fonts directory
2. Configure `$theme-font-[font type]-custom-src` to:
   1. Tell the system where to find your font files
   2. Specify which font weights you want the system to use
   3. Declare the file name for each font weight

   In the code example, we tell the Design System to look in the `lato` font directory to create `@font-face` rules for the following font files: `Lato-Regular.ttf`, `Lato-Bold.ttf`,`Lato-Italic.ttf`, and `Lato-BoldItalic.ttf`.
3. In your [[26_guidance/settings|settings configuration]], tell `$theme-typeface-tokens` to create a new typeface token. In the code example, we are creating a new typeface token for `Lato`:
4. Then tell `$theme-font-type-[font type]` to use the new typeface token in your theme. In this example, we are associating `Lato` with the `sans` font type.
5. It works! Now everything that uses the `sans` token will use the custom `Lato` font stack. The CSS will now include something like this:

**Note:** It is possible to add **custom font metadata** in your USWDS settings. See the inline documentation in _settings-typography.scss for more details.

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-05-15 | N/A | - Guidance | No | **Updated settings configuration code example.** More information: uswds-site#2379 |
| 2022-01-18 | N/A | - Guidance | No | **Added instructions for adding custom fonts to USWDS.** More information: uswds-site#1905 |
| 2021-03-17 | 2.11.0 | - Styles | No | **Added default font stacks.** More information: uswds#4084 |
