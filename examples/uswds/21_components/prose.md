---
title: Prose
type: source-ref
status: active
domain: components
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/prose/
source_format: html
license: CC0-1.0
tags:
- uswds
- components
---

# Prose

> [USWDS original](https://designsystem.digital.gov/components/prose/) · Components · Text extract from 2026-12-17

Format a block of running text.

Passed WCAG 2.1 AA

## Guidance

### Accessibility guidance

Test the prose component in your own project.

USWDS tested the prose component for accessibility. You should test your implementation, too.

[[22_accessibility-tests/prose-accessibility-tests|Use prose accessibility tests]]

### Using the prose component

- `usa-prose` is meant for blocks of text where it’s more difficult to add custom classes to individual elements, like a blog post where the content is coming out of markdown or a CMS.
- Adding `usa-prose` to any container adds USWDS default heading and body text styling to the following **direct-child elements**:
  - `h1`-`h6`
  - `p`
  - `ul` and `ol`, *plus* child `li`
  - `table`, *plus* child `thead`, `th`, `td`, and `caption`
- Customize line-length by changing the value of `$theme-text-measure` and `$theme-lead-measure` in your [[26_guidance/settings|USWDS settings configuration]]. Each setting accepts a [[24_design-tokens/typesetting-measure|measure token]].
  - `$theme-text-measure`
  - `$theme-lead-measure`

#### Prose settings

*This component has no settings.*

#### Prose variants

*This component has no variants.*

## Accessibility test status

The USWDS team did 4 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 4 | 2 | 0 | 2 | 0 |

Overview of recent accessibility test results:

- **Passed:** 2
- **Passed with exceptions:** 0
- **Conditional:** 2
- **Failed:** 0

Learn more on the [[22_accessibility-tests/prose-accessibility-tests|prose accessibility tests page]].

## Package

- **Package usage:** `@forward "usa-prose";`
- **Dependencies:** `uswds-fonts`

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-05-15 | N/A | - Guidance | No | **Added WCAG compliance tag and accessibility test status section.** More information: uswds-site#2613 |
| 2023-06-09 | 3.5.0 | - Styles - Settings | No | **Added `$theme-heading-margin-top` and `$theme-paragraph-margin-top` system variables.** More information: uswds#5158 |
| 2023-06-09 | 3.5.0 | - Styles - Settings | Breaking | Breaking **Removed `usa-prose-` mixins and placeholders from Sass.** Users should instead use `typeset-` mixins in their place. This is a breaking change only if your project Sass uses `usa-prose-` mixins and placeholders. It does not affect the look of any `usa-prose`–styled element. More information: uswds#5158 |
| 2022-04-28 | 3.0.0 | - Assets - JavaScript - Styles | Breaking | Breaking **Updated to Sass module syntax and new package structure.** More information: uswds#4656 |
