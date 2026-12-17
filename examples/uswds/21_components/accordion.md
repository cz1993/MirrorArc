---
title: Accordion
type: source-ref
status: active
domain: components
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/accordion/
source_format: html
license: CC0-1.0
tags:
- uswds
- components
---

# Accordion

> [USWDS original](https://designsystem.digital.gov/components/accordion/) · Components · Text extract from 2026-12-17

An accordion is a list of headers that hide or reveal additional content when selected.

Passed WCAG 2.1 AA

## Guidance

### When to use the accordion component

- **If users will only need a few specific pieces of content within a page.**
- **If you have only a small space to display a lot of content.**

### When to consider something else

- **If users need to see most or all of the information on a page.** Use well-formatted text instead.
- **If there is not enough content to warrant condensing.** Accordions increase cognitive load and interaction cost because users have to make decisions about what headers to click on.

### Usability guidance

- **Make the entire header selectable.** Allow users to click anywhere in the header area to expand or collapse the content; a larger target is easier to manipulate.
- **Give interactive elements enough space.** Make sure interactive elements within the collapsible region are far enough from the headers that users don’t accidentally trigger a collapse. (The exact distance depends on the device.)

### Accessibility guidance

Test the accordion component in your own project.

USWDS tested the accordion component for accessibility. You should test your implementation, too.

[[22_accessibility-tests/accordion-accessibility-tests|Use accordion accessibility tests]]

- **Code header areas in the accordion as buttons.** Using a `<button type="button">` assures accordions are usable with both screen readers and keyboards.
- **Use meaningful expansion button labels.** Aim for informative labels like “Explore federal compliance checklists” rather than vague ones like “Click here.”
- **Use `aria-controls` to associate an accordion button with its related content.** Connect an accordion button control with its appropriate content region by referencing the controlled element’s `id` in the button’s `aria-controls` attribute.
- **Use unique ids.** Each button has a unique name, `aria-controls="[id]"`, that associates the control with the appropriate region by referencing the controlled element’s `id`.
- **Accordions use javascript to set the `hidden` values of their content areas.** Each content area will have its `hidden` attribute set by the component, depending on its corresponding button’s `aria-expanded` attribute. To ensure your content is accessible in the event that the JavaScript does not load or is disabled, you should not manually set `hidden` on any of your content areas.
- **You do not need to add text alternatives for the collapsed and expanded accordion states.** These states are set programmatically with JavaScript.

### Using the accordion component

- **Multiselectable accordion groups.** Add the `data-allow-multiple` attribute to any `usa-accordion` to create a multiselectable accordion group.
- **Default an accordion button to open.** Add the `aria-expanded="true"` attribute to any `usa-accordion__button` to have that section open by default at page load. When the accordion is initialized, the JavaScript will automatically add `aria-expanded="false"` attribute to all other accordion buttons.
- **Accordion icon position.** The expand/collapse icon defaults to the start side of the accordion. “Start” refers to the reading order of the language — this means for languages that are read left to right (English, Spanish, etc.), the expand/collapse icon will default to the left. For languages that are read right to left (Arabic, Hebrew, etc.), the expand/collapse icon will default to the right. Previous to USWDS 3.14.0, the icon defaulted to the end side.
- **Set icon position.** To change accordion icon placement everywhere an accordion appears, use the `$theme-accordion-icon-position` setting (`"start"` or `"end"`). To change icon placement for a single accordion, add `usa-accordion--icon-start` or `usa-accordion--icon-end` to the accordion root.

#### Accordion settings

| Variable | Description |
| --- | --- |
| `$theme-accordion-background-color` | Background color of the accordion content. |
| `$theme-accordion-border-width` | Border width of the bordered accordion. |
| `$theme-accordion-border-color` | Border color of the bordered accordion. |
| `$theme-accordion-button-background-color` | Background color of the accordion button. |
| `$theme-accordion-font-family` | Font family of the accordion. |
| `$theme-accordion-icon-position` | Logical side of the expand/collapse icon on accordion buttons. Allowed values are `"start"` (default) or `"end"`. The default changed from `"end"` in earlier versions. Per-accordion modifiers (`usa-accordion--icon-start`, `usa-accordion--icon-end`) override this setting. |

#### Accordion variants

| Variant | Description |
| --- | --- |
| `.usa-accordion--bordered` | Display a border around accordion content. |
| `.usa-accordion--icon-start` | Default. Force the expand/collapse icon to the start side. |
| `.usa-accordion--icon-end` | Force the expand/collapse icon to the end side. Use to match the previous default. |

## Accessibility test status

The USWDS team did 23 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 23 | 21 | 0 | 2 | 0 |

Overview of recent accessibility test results:

- **Passed:** 21
- **Passed with exceptions:** 0
- **Conditional:** 2
- **Failed:** 0

Learn more on the [[22_accessibility-tests/accordion-accessibility-tests|accordion accessibility tests page]].

## Package

- **Package usage:** `@forward "usa-accordion";`
- **Dependencies:** `uswds-fonts`,
  `usa-icon`

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2026-08-18 | 3.14.0 | - Accessibility - Guidance - Styles | No | **Updated default accordion icon placement for improved accessibility and usability.** The old icon alignment is available as opt-in by using the `$theme-accordion-icon-position` setting (`"start"` or `"end"`) or `usa-accordion--icon-start` or `usa-accordion--icon-end`. More information: uswds#6789 |
| 2024-01-17 | N/A | - Guidance | No | **Added WCAG compliance tag and accessibility test status section.** More information: uswds-site#2138 |
| 2023-11-20 | N/A | - Guidance | No | **Added `usa-icon` to the dependency list and removed `usa-list`.** More information: uswds-site#2149 |
| 2023-06-09 | 3.5.0 | - Styles - Settings | No | **Added two new settings to customize accordion background colors.** You can now customize accordion button and content background colors with `$theme-accordion-button-background-color` and `$theme-accordion-background-color`. More information: uswds#5269 |
| 2023-06-09 | 3.5.0 | - Accessibility - Styles | No | **Adjusted forced colors mode styles to ensure visibility and increase consistency.** Forced colors mode styles will now override the background color and display the button outline. The open/close icons now dynamically adjust to `ButtonText` colors. More information: uswds#5286 |
| 2022-08-05 | 3.1.0 | - JavaScript - Markup | Breaking | Breaking **Added `type="button"` to all non-form buttons to prevent default submit behaviors.** This allowed us to remove `preventDefault()` from the relevant component JavaScript. More information: uswds#4695 |
| 2022-08-01 | N/A | - Guidance | No | **Updated documentation to reference the correct multi-select attribute.** The attribute was updated from `aria-multiselectable="true"` to `data-allow-multiple`. More information: uswds-site#1718 |
| 2022-04-28 | 3.0.0 | - Assets - JavaScript - Styles | Breaking | Breaking **Updated to Sass module syntax and new package structure.** More information: uswds#4656 |
| 2021-03-17 | 2.11.1 | - Assets | No | **Restored missing white icons.** Restored `add--white` and `remove--white` icons. More information: uswds#4106 |
| 2021-03-02 | 2.10.2 | - Assets | No | **Introduced white `add`, `remove`, and `expand_more` icons.** More information: uswds#4061 |
