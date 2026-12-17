---
title: Input mask
type: source-ref
status: active
domain: components
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/input-mask/
source_format: html
license: CC0-1.0
tags:
- uswds
- components
---

# Input mask

> [USWDS original](https://designsystem.digital.gov/components/input-mask/) · Components · Text extract from 2026-12-17

An input mask is a string expression that constrains input to support valid input values.

Failed WCAG 2.1 AA

**Testing has revealed some issues with this component.** Learn more in the known issues section on this page.

## Guidance

### When to use the input mask component

- **Common input patterns.** In fields with a specific expected format like Social Security Number or ZIP code, an input mask allows you to constrain and shape the information being entered into that format, without impairing the user’s ability to copy/paste or correct mistyping.

### When to consider something else

- **When the input requires a free-form field.** When there isn’t a common input pattern to use, input masking is not appropriate.
- **When the pattern is too complicated to allow for a valid input mask.** A pattern like email, with many possible scenarios for input, is not a good candidate for masking. Allow the user to enter their email address (or other complicated data) and have your validation library confirm before form submission.

### Usability guidance

- **Wait to validate.** Only show error validation messages or stylings after a user has interacted with a particular field.

### Accessibility guidance

Test the input mask component in your own project.

USWDS tested the input mask component for accessibility. You should test your implementation, too.

[[22_accessibility-tests/input-mask-accessibility-tests|Use input mask accessibility tests]]

- **Include a label.** Make sure each form control includes a `label` with a `for` attribute related to the `id` of the `input` element it labels.
- **Use helpful hint text.** Make sure any hint text helps users understand what they need to input.
- **Customization.** As you customize, make sure you follow [accessibility guidelines for form templates](https://designsystem.digital.gov/components/form-templates/) and the [[21_components/form|accessibility guidelines for form controls]].

### Using the input mask component

The examples in the Preview section, above, are common input masks, but you can adapt the code to meet the needs of your project. In order to extend the functionality of the input mask, you must include a `placeholder` attribute as the visible input mask, using the underscore `_` to represent a character the user should enter. You may use punctuation literals like `[space]`, `-`, `/`, or `(` to help format your mask, but these literals will not be included in the final submitted value. You also need a related `pattern` attribute on the `input` element, its value expressed as a regular expression that describes the intended format of the input data. Additionally, if the expected input is numeric, make sure to add the `inputmode="numeric"` attribute and setting so the numeric keypad is displayed. For example, an `input` with an input mask of three groups of three numerals, separated with spaces might have the following properties:

### The input mask and alphanumeric characters

Input mask examples include an alphanumeric version which can be customized to meet your needs. To implement an alphanumeric input mask, you will need to add the attribute `data-charset` to the input tag. Similar to the `pattern` attribute, include a number sign `#` for each number and an `A` for each required letter. We recommend changing inputmode to `text` so the full keyboard is available to your user.

If your input mask calls for a pattern such as *1A2 B3C*, you would implement that by adding the following attributes and character formatting to your input element:

#### Input mask settings

*This component has no settings.*

#### Input mask variants

*This component has no variants.*

## Accessibility test status

The USWDS team did 9 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 9 | 6 | 2 | 0 | 1 |

Overview of recent accessibility test results:

- **Passed:** 6
- **Passed with exceptions:** 2
- **Conditional:** 0
- **Failed:** 1

Learn more on the [[22_accessibility-tests/input-mask-accessibility-tests|input mask accessibility tests page]].

## Known issues

All known issues for input mask are tracked in
GitHub
.
Notable usability issues are tracked below:

- **Recovering from an error is difficult due to lack of feedback.**
  More information on GitHub:
  uswds#5481

Help fix these issues or add details on GitHub. Don't have an account?
Please [join our community](https://designsystem.digital.gov/about/community/) to share feedback and contribute to USWDS.

## Package

- **Package usage:** `@forward "usa-input-mask";`

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-04-30 | N/A | - Guidance | No | **Rephrasing compliance tag to reflect industry standard: “failed,” rather than “does not pass.”** More information: uswds-site#3155 |
| 2025-03-14 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3146 |
| 2024-05-31 | 3.8.1 | - JavaScript | No | **Fixed a bug that caused input mask to break when it is not a direct child of a form.** Nested input masks will now initialize and work properly. More information: uswds#5518 |
| 2024-03-13 | N/A | - Guidance | No | **Added known issues section.** More information: uswds-site#2402 |
| 2023-08-23 | 3.6.0 | - Styles | No | **Fixed a bug that caused the hover state to adopt disabled styling.** More information: uswds#5378 |
| 2023-08-23 | 3.6.0 | - Accessibility - Styles | No | **Improved legibility in forced colors mode.** More information: uswds#5378 |
| 2023-06-09 | 3.5.0 | - Accessibility - Styles | No | **Improved consistency and visibility of disabled styles.** Form elements with the `disabled` or `aria-disabled` attribute now get consistent styling and have proper color contrast. More information: uswds#5063 |
| 2023-06-09 | 3.5.0 | - Accessibility - Styles | No | **Improved consistency of disabled styles in forced colors mode.** More information: uswds#5295 |
| 2022-11-14 | 3.3.0 | - Guidance - JavaScript - Markup - Styles | No | **Component released.** More information: uswds#4884 |
