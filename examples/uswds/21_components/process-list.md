---
title: Process list
type: source-ref
status: active
domain: components
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/process-list/
source_format: html
license: CC0-1.0
tags:
- uswds
- components
---

# Process list

> [USWDS original](https://designsystem.digital.gov/components/process-list/) · Components · Text extract from 2026-12-17

A process list displays the steps or stages of important instructions or processes.

Passed WCAG 2.1 AA

## Guidance

### When to use the process list component

- **Displaying high-level sequential steps.** Use process lists to create a clear hierarchy and help users easily differentiate between individual steps or stages in a process.

### When to consider something else

- **Multi-page forms or wizards.** Use the [[21_components/step-indicator|step indicator]] component to help users work through a form or process that spans several different pages.
- **When showing current status or progress.** Use the [[21_components/step-indicator|step indicator]] component to show the user the current step in a multi-step process.
- **In-page navigation.** Use the [[21_components/side-navigation|side navigation]] component to display the “sub-navigation” within a section or page of the website.
- **The steps are non-sequential.** Use [[21_components/list|unordered lists]], graphic lists (coming soon), or icon lists (coming soon) to display text that doesn’t have a clear, logical order to it.
- **The listed content is meant to improve readability of a complex sentence.** Use the [[21_components/list|ordered and unordered list]] components to break up sentences and paragraphs with lists. These lists are part of the general content of the page and don’t need the typographical hierarchy or visual impact of the process list.

### Usability guidance

- **Be thoughtful about the number of steps.** A process list should include between three and ten steps to prevent it from getting too unwieldy or confusing.
- **Use consistent headings.** Headings should be written with a parallel structure (e.g., all start with an action verb, etc.), including consistent end punctuation, and should be short enough to fit on one line, if possible.
- **Add other types of content as needed.** The body of each list item can be used to display additional rich text content including HTML, images, and other components like buttons, images, simple lists, links, and tables.

### Accessibility guidance

Test the process list component in your own project.

USWDS tested the process list component for accessibility. You should test your implementation, too.

[[22_accessibility-tests/process-list-accessibility-tests|Use process list accessibility tests]]

- **Use semantic heading levels.** Though our default code uses an `<h4>`, use the correct heading level with the class name `usa-process-list__heading` in your own implementation.

### Using the process list component

- **Use counters to reinforce step progression.** The counter pattern (step numbers in a circle) attracts more attention to the indicator bar, but more strongly communicates step-by-step progression. Use counters when you want to reinforce step progression. Omit them if testing proves that this reinforcement is unnecessary for your audience.
- **Omit labels with verbose content.** Aim for clear and crisp labels. Omit labels to save space or if the step names are too long to comfortably fit in the step indicator.
- **Use the centered variant with centered content and headings.** The centered variant is designed to complement centered content and headings. If you have left-aligned content and headings, use the default alignment.
- **Center the heading with utilities.** Use the `flex-justify-center` utility on `usa-step-indicator__header` to center the heading.
- **Centered counters need narrower gaps and a thinner segment.** If you use a centered variant with counters, you should use a narrower gap (2px is a good starting point) to increase the continuity between segments. A narrower counter gap (again, 2px is a good starting point) can also improve legibility. Centered counters can also benefit from a thinner segment, as the centered variant focusses emphasis on the counter instead of the segment.
- **Pending text should use gray.** Pending text should use the gray family that complements the background and the pending segment colors. Use warm grays with warm backgrounds and segments, and cool grays with cool backgrounds and segments.
- **Pending segments can use gray or complete family.** Pending segments can use gray, just as with pending text, but they can also use a light grade of the complete color family.
- **The current color can be a contrast color.** The current color can be in the same family as the complete color or it can be a contrast color that distinguishes itself from the complete color.
- **Thicker segments use wider counter gaps.** It can be distracting to use a thick segment with a narrow counter gap. Use a gap of at least 0.5 units on a 1 unit segment.
- **Avoid wide counter gaps.** Counter gaps cap improve legibility of the counters, but wide counter gaps hurt the overall continuity between the counters and the segments.

#### Process list settings

| Variable | Description |
| --- | --- |
| `$theme-process-list-counter-background-color` | Background color of the counter circle. |
| `$theme-process-list-counter-border-color` | Color of the border around the counter circle. |
| `$theme-process-list-counter-border-width` | Size of the border around the counter circle. |
| `$theme-process-list-counter-font-family` | Font family of the counter text. |
| `$theme-process-list-counter-font-size` | Font size of the counter text. |
| `$theme-process-list-counter-gap-color` | Color of gap between counter and connector. This should the the same as the background color behind the component. |
| `$theme-process-list-counter-gap-width` | Size of gap between counter and connector. |
| `$theme-process-list-counter-size` | Size of the counter circle. |
| `$theme-process-list-counter-text-color` | Color of the number text inside the counter circle. |
| `$theme-process-list-connector-color` | Color of the connector line between counter circles. |
| `$theme-process-list-connector-width` | Width of the connector line between counter circles. |
| `$theme-process-list-font-family` | Font family of the content text. |
| `$theme-process-list-font-size` | Font size of the content text. |
| `$theme-process-list-heading-color` | Color of the heading text. |
| `$theme-process-list-heading-font-family` | Font family of the heading text. |
| `$theme-process-list-heading-font-size` | Font size of the heading text. |

#### Process list variants

*This component has no variants.*

## Accessibility test status

The USWDS team did 6 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 6 | 2 | 0 | 4 | 0 |

Overview of recent accessibility test results:

- **Passed:** 2
- **Passed with exceptions:** 0
- **Conditional:** 4
- **Failed:** 0

Learn more on the [[22_accessibility-tests/process-list-accessibility-tests|process list accessibility tests page]].

## Package

- **Package usage:** `@forward "usa-process-list";`
- **Dependencies:** `uswds-fonts`

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-12-18 | N/A | - Guidance | No | **Added WCAG compliance tag and accessibility test status section.** More information: uswds-site#3007 |
| 2022-04-28 | 3.0.0 | - Assets - JavaScript - Styles | Breaking | Breaking **Updated to Sass module syntax and new package structure.** More information: uswds#4656 |
