---
title: Range slider
type: source-ref
status: active
domain: components
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/range-slider/
source_format: html
license: CC0-1.0
tags:
- uswds
- components
---

# Range slider

> [USWDS original](https://designsystem.digital.gov/components/range-slider/) · Components · Text extract from 2026-12-17

A range slider allows users to choose an approximate number from a range.

Passed WCAG 2.1 AA

## Guidance

### When to use the range slider component

- **When the range is more important than precision.** For instance, it could be more important for a target price selector to communicate where the target price falls within a certain range than the precise dollar amount selected.
- **When a relative value is more important than an exact value.** For instance, a volume slider is typically more focussed on the relative loudness of the output rather than the specific decibel level.

### When to consider something else

- Use a regular text input if a user needs to enter a precise number.

### Usability guidance

- **Highlight the control when selected.** The slider control should change color to indicate it is active when a user selects it.
- **The control must be draggable.** Users should be able to drag the slider control or select somewhere along the slider itself to change the value.
- **Label the limits of the range.** When appropriate, label the ends of the slider with the limits of the range (for example: “0/100”, “small/large” or “less expensive/more expensive”).
- **Don’t be too granular.** In a range slider, the relative value is more important than the specific value, so set the step attribute so it’s not too granular. By setting the step to a value of 10-20% of the total range you prevent unnecessary precision and cognitive strain in your users. For example, set `step="10"` in a total range of 100.

### Accessibility guidance

Test the range slider component in your own project.

USWDS tested the range slider component for accessibility. You should test your implementation, too.

[[22_accessibility-tests/range-slider-accessibility-tests|Use range slider accessibility tests]]

- **Customize form controls accessibly.** If you customize this component, ensure that it continues to meet the [[21_components/form|accessibility requirements that apply to all form controls]].

### Using the range slider component

- Set the `min` and `max` attribute of the `input` element to correspond to the instructions or labels that accompany the slider.

#### Range slider initialization properties

| Property | Description | Default |
| --- | --- | --- |
| `data-text-unit` | Adds a unit to screen reader callouts. The unit will be read after the current value. For example, adding a value of “stars” enables a readout like “3.5 stars of 5.” | *Undefined by default* |
| `data-text-preposition` | Changes the preposition between current value and max value in screen reader readouts. For example, adding a value with the Spanish translation “de” enables a readout “like 20 de 100”. When adding a range slider to a non-English page, be sure to update the preposition as necessary. | of |

#### Range slider settings

*This component has no settings.*

#### Range slider variants

*This component has no variants.*

## Accessibility test status

The USWDS team did 12 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 12 | 12 | 0 | 0 | 0 |

Overview of recent accessibility test results:

- **Passed:** 12
- **Passed with exceptions:** 0
- **Conditional:** 0
- **Failed:** 0

Learn more on the [[22_accessibility-tests/range-slider-accessibility-tests|range slider accessibility tests page]].

## Package

- **Package usage:** `@forward "usa-range";`
- **Dependencies:** `uswds-fonts`,
  `usa-label`

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2026-08-18 | 3.14.0 | - Styles | No | **Fixed range slider elements overflowing their containers in environments with reset box-sizing.** Added box-sizing border-box to the shared %block-input-styles mixin so padding stays inside the declared width in host environments that reset box sizing to content-box. More information: uswds#6736 |
| 2026-08-18 | 3.14.0 | - Accessibility - Markup | No | **Added visible hint with operating instructions for sighted users.** A usa-hint element (“Move the slider to change the value”) is now linked via aria-describedby so both sighted users and screen reader users receive instructions. More information: uswds#6673 |
| 2026-08-18 | 3.14.0 | - Accessibility - Styles | No | **Improved border visibility for low-vision users.** Changed the track and thumb border to 2px thickness and darker More information: uswds#6659 |
| 2026-08-18 | 3.14.0 | - JavaScript | No | **Fixed initialization issues when dynamically adding range sliders to the page.** The component now uses a data-enhanced guard to prevent re-initialization errors. More information: uswds#6664 |
| 2023-11-09 | 3.7.0 | - Accessibility - Guidance - JavaScript - Markup | No | **Added optional data attributes to customize text for screen readers.** The `data-text-unit` attribute provides additional context to screen reader users, and `data-text-preposition` allows for proper preposition translations on non-English pages. More information: USWDS#5472 |
| 2023-11-09 | 3.7.0 | - Accessibility - Markup | No | **Removed redundant ARIA attributes to improve the screen reader experience.** To incorporate these changes, update your range component markup. More information: uswds#5413 |
| 2023-06-09 | 3.5.0 | - Accessibility - Styles | No | **Improved legibility in forced colors mode.** Adds a consistent border in forced colors mode. More information: uswds#5147 |
| 2022-04-28 | 3.0.0 | - Assets - JavaScript - Styles | Breaking | Breaking **Updated to Sass module syntax and new package structure.** More information: uswds#4656 |
| 2022-04-11 | 2.13.3 | - Accessibility - Styles | No | **Added support for forced colors mode.** All our components now support proper display when users have a forced colors mode set in their operating system. More information: uswds#4610 |
| 2021-08-18 | 2.12.1 | - Accessibility - Markup | No | **Added appropriate ARIA attributes to the `input` element.** More information: uswds#4270 |
