---
title: Input prefix/suffix
type: source-ref
status: active
domain: components
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/input-prefix-suffix/
source_format: html
license: CC0-1.0
tags:
- uswds
- components
---

# Input prefix/suffix

> [USWDS original](https://designsystem.digital.gov/components/input-prefix-suffix/) · Components · Text extract from 2026-12-17

Use input prefixes and suffixes to show symbols or abbreviations that help users enter the right type of information in a form’s text input.

Passed WCAG 2.1 AA

## Guidance

### When to use the input prefix/suffix component

- **Highlight the type of information.** Prefixes and suffixes are useful when there’s a commonly understood symbol or abbreviation for the type of information the user needs to enter. Some common examples include units of measurement (like lbs or ft), symbols (like $ or %), or even icons (like showing an eye for password visibility).
- **Input cannot include units.** Use prefixes and suffixes if the input refers to a unit or currency amount (like a length or dollar amount), but the user’s input must include digits only, not units or a currency symbol.
- **Reduce mental load.** Adding a prefix or suffix can help the user more quickly understand what kind of information is requested.

### When to consider something else

- **Open-ended form fields.** If there aren’t specific parameters around the information the user needs to enter, a prefix or suffix may be incorrect. For example, don’t use a $ prefix for a form field asking “What’s a fair resolution?” if the user could enter either “$1,000” or “a full refund” as the answer.
- **Explanation requires additional words.** Don’t use prefixes or suffixes if a symbol or abbreviation is insufficient to convey the meaning. There shouldn’t be any confusion between what type of information a prefix or suffix represents. This is especially true when using icons that could have multiple meanings.

### Usability guidance

- **Follow best practices when using an icon.** If you include an [[21_components/icon|icon]] as a prefix or suffix, follow the design system’s icon guidance.
- **Use common abbreviations.** Only use commonly understood abbreviations when indicating a text prefix or suffix. Don’t use the full word.

### Accessibility guidance

Test the input prefix/suffix component in your own project.

USWDS tested the input prefix/suffix component for accessibility. You should test your implementation, too.

[[22_accessibility-tests/input-prefix-suffix-accessibility-tests|Use input prefix/suffix accessibility tests]]

- **Hide from screen readers.** Prefixes and suffixes are hidden from screen readers using `aria-hidden`.
- **Use descriptive labels.** Labels should clearly indicate what type of data to enter since prefixes and suffixes are hidden from screen readers. For example, if you’re requesting someone’s height in inches, you have “in.” appear in a suffix, but your form label should say “Height, in inches.”

### Using the input prefix/suffix component

- **Placement matters.** Place the `.usa-input-prefix` element *before* the `.usa-input` element, and place the `.usa-input-suffix` element *after* `.usa-input`. Both elements should be placed inside `.usa-input-group`.
- **Use text or icons.** Input prefixes and suffixes can accept either plain text or [[21_components/icon|icons]].
- **Use validation styles.** Place input validation classes on `usa-input-group`.

#### Input prefix/suffix settings

*This component has no settings.*

#### Input prefix/suffix variants

| Variant | Description |
| --- | --- |
| `.usa-input-group--error` | Displays an input group error state. |
| `.usa-input-group--success` | Displays an input group success state. |
| `.usa-input-group--[width]` | Displays an input group at a specific width. Accepts `2xs` (5ex), `xs` (9ex), `sm` or `small` (13ex), `md` or `medium` (20ex), `lg` (30ex), `xl` (40ex), and `2xl` (50ex). |

## Accessibility test status

The USWDS team did 12 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 12 | 11 | 0 | 1 | 0 |

Overview of recent accessibility test results:

- **Passed:** 11
- **Passed with exceptions:** 0
- **Conditional:** 1
- **Failed:** 0

Learn more on the [[22_accessibility-tests/input-prefix-suffix-accessibility-tests|input prefix/suffix accessibility tests page]].

## Package

- **Package usage:** `@forward "usa-input-prefix-suffix";`
- **Dependencies:** `usa-input`,
  `usa-icon`

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2026-08-18 | 3.14.0 | - Styles | No | **Fixed input prefix or suffix elements overflowing their containers in environments with reset box-sizing.** Added box-sizing border-box to the shared %block-input-styles mixin so padding stays inside the declared width in host environments that reset box sizing to content-box. More information: uswds#6736 |
| 2025-04-24 | N/A | - Guidance | No | **Added accessibility test results page.** More information: uswds-site#3156 |
| 2024-12-18 | 3.11.0 | - Styles | No | **Moved `.usa-input-group--[width]` classes into the `usa-input-prefix-suffix` package from `usa-form`.** These classes can now be used without the `usa-form` package and `.usa-form` parent element. More information: uswds#6232 |
| 2024-12-18 | 3.11.0 | - Markup | No | **Replaced deprecated `xlink:href` references with `href`.** More information: uswds#6165 |
| 2023-11-20 | N/A | - Guidance | No | **Added documentation for `usa-input-group--success` variant.** More information: uswds-site#2162 |
| 2023-06-09 | 3.5.0 | - Accessibility - Styles | No | **Improved consistency and visibility of disabled styles.** Form elements with the `disabled` or `aria-disabled` attribute now get consistent styling and have proper color contrast. More information: uswds#5063 |
| 2023-06-09 | 3.5.0 | - Accessibility - Styles | No | **Improved consistency of disabled styles in forced colors mode.** More information: uswds#5295 |
| 2022-04-28 | N/A | - Guidance | No | **Updated package name to `usa-input-prefix-suffix`.** More information: uswds-site#1538 |
| 2022-04-28 | 3.0.0 | - Assets - JavaScript - Styles | Breaking | Breaking **Updated to Sass module syntax and new package structure.** More information: uswds#4656 |
| 2022-04-13 | N/A | - Guidance | No | **Updated package name to `form-controls`.** More information: uswds-site#1497 |
| 2021-03-18 | N/A | - Guidance | No | **Clarified that the input cannot include units.** More information: uswds-site#1186 |
| 2021-03-17 | N/A | - Guidance | No | **Added input prefix or suffix documentation.** More information: uswds-site#1180 |
| 2021-03-17 | 2.11.0 | - Guidance - JavaScript - Markup - Styles | No | **Added input prefix or suffix component.** Use input prefixes and suffixes to show symbols or abbreviations that help users enter the right type of information in a form’s text input. More information: uswds#3999 |
