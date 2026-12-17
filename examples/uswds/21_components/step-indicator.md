---
title: Step indicator
type: source-ref
status: active
domain: components
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/step-indicator/
source_format: html
license: CC0-1.0
tags:
- uswds
- components
---

# Step indicator

> [USWDS original](https://designsystem.digital.gov/components/step-indicator/) · Components · Text extract from 2026-12-17

A step indicator updates users on their progress through a multi-step process.

Passed WCAG 2.1 AA

## Guidance

### When to use the step indicator component

- **Multiple steps and screens.** Use the step indicator when the user is working through a form or process that will span several different pages that can be organized into three or more high-level steps or chapters. This helps users understand the progression of long forms and reduces uncertainty as they complete each screen.
- **Linear progression.** The step indicator is designed to complement standard back/next navigation in a linear sequence, not to be navigation of its own.

### When to consider something else

- **Long forms with conditional logic.** Consider another approach if the number of steps might change due to user input.
- **Nonlinear progression.** The step indicator isn’t appropriate for nonlinear forms or interactions that might be completed in any order.
- **Very short forms.** Don’t use a step indicator for short forms without chapters or sections. If a form or process has fewer than three sections, don’t use a step indicator.

### Usability guidance

- **Indicate where a user is in the process.** Use a color and text treatment for the current step segment that is distinct from both the completed and pending step segments. The current segment should be the most visually prominent segment in the step indicator. Pending segments should be the least visually prominent of the segments, but should still maintain accessible contrast and not appear disabled.
- **Use short or single-word labels.** If labelling the step indicators, stick to very short words.
- **Provide navigation separately.** Use navigation like a [[21_components/button-group|button group]] to step forward and backward through a form.
- **Place a heading directly below the step indicator.** Each step needs an explicit heading. The step indicator segments (even with labels and counters) are not sufficient as a heading for a page or screen.
- **Display step and total left of the heading.** Using text like “[step] of [total]” next to the heading reinforces the number of total steps and helps users keep track of their location in the overall process.

### Accessibility guidance

Test the step indicator component in your own project.

USWDS tested the step indicator component for accessibility. You should test your implementation, too.

[[22_accessibility-tests/step-indicator-accessibility-tests|Use step indicator accessibility tests]]

- **Use semantic heading levels.** Though our default code uses an `<h4>`, use the correct heading level in your own implementation.
- **Use visually hidden text on labels.** Use visually hidden text make the completion status of each step explicit.
- **Indicate the current step.** When using labeled segments, use `aria-current="true"` on the list item representing the current step.
- **Hide unlabeled segments.** There is no content inside the segments when labels aren’t used, so it is safe to add `aria-hidden="true"` to the element with the class name `usa-step-indicator__segments`.

### Using the step indicator component

- **Use counters to reinforce step progression.** The counter pattern (step numbers in a circle) attracts more attention to the indicator bar, but more strongly communicates step-by-step progression. Use counters when you want to reinforce step progression. Omit them if testing proves that this reinforcement is unnecessary for your audience.
- **Omit labels with verbose content.** Aim for clear and crisp labels. Omit labels to save space or if the step names are too long to comfortably fit in the step indicator.
- **Use the centered variant with centered content and headings.** The centered variant is designed to complement centered content and headings. If you have left-aligned content and headings, use the default alignment.
- **Center the heading with utilities.** Use the `flex-justify-center` utility on `usa-step-indicator__header` to center the heading.
- **Centered counters need narrower gaps and a thinner segment.** If you use a centered variant with counters, you should use a narrower gap (2px is a good starting point) to increase the continuity between segments. A narrower counter gap (again, 2px is a good starting point) can also improve legibility. Centered counters can also benefit from a thinner segment, as the centered variant focusses emphasis on the counter instead of the segment.
- **Pending text should use gray.** Pending text should use the gray family that complements the background and the pending segment colors. Use warm grays with warm backgrounds and segments, and cool grays with cool backgrounds and segments.
- **Pending segments can use gray or complete family.** Pending segments can use gray, just as with pending text, but they can also use a light grade of the complete color family.
- **The current color can be a contrast color.** The current color can be in the same family as the complete color or it can be a contrast color that distinguishes itself from the complete color.
- **Thicker segments use wider counter gaps.** It can be distracting to use a thick segment with a narrow counter gap. Use a gap of at least 0.5 units on a 1 unit segment.
- **Avoid wide counter gaps.** Counter gaps can improve legibility of the counters, but wide counter gaps hurt the overall continuity between the counters and the segments.

#### Step indicator settings

| Variable | Description |
| --- | --- |
| `$step-indicator-background-color` | Background color of the component and the gaps around the counters. |
| `$theme-step-indicator-counter-gap` | Gap between the counter and the segment. |
| `$theme-step-indicator-counter-border-width` | Size of the border around the pending steps. |
| `$theme-step-indicator-font-family` | Font family of the labels and counter numbers. |
| `$theme-step-indicator-heading-font-family` | Font family of the heading. |
| `$theme-step-indicator-heading-color` | Color of the heading. |
| `$theme-step-indicator-heading-font-size` | Font size of the heading on screens of **$theme-step-indicator-min-width** and larger. |
| `$theme-step-indicator-heading-font-size-small` | Font size of the heading on screens smaller than **$theme-step-indicator-min-width**. |
| `$theme-step-indicator-label-font-size` | Font size of segment labels. |
| `$theme-step-indicator-min-width` | Width at which the component displays large-width features. |
| `$theme-step-indicator-segment-color-pending` | Color of pending step segments. Use a grade of 40 more than **$step-indicator-background-color**. |
| `$theme-step-indicator-segment-color-complete` | Color of complete step segments. Use a grade of at least 60. |
| `$theme-step-indicator-segment-color-current` | Color of the current step segments. Use a grade at least 20 less than **$theme-step-indicator-segment-color-complete**. |
| `$theme-step-indicator-segment-gap` | Gap between step segments. |
| `$theme-step-indicator-segment-height` | Height of the step segment. Note that the mobile segment height is always 1 unit. |
| `$theme-step-indicator-text-pending-color` | The text color of pending steps. Use a gray grade of 60 more than the **$step-indicator-background-color**. |

#### Step indicator variants

| Variant | Description |
| --- | --- |
| `.usa-step-indicator--no-labels` | Don’t show step labels. |
| `.usa-step-indicator--counters` | Show step counters. |
| `.usa-step-indicator--counters-sm` | Show small step counters |
| `.usa-step-indicator--center` | Center counters and labels in each step. |

## Accessibility test status

The USWDS team did 9 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 9 | 7 | 0 | 2 | 0 |

Overview of recent accessibility test results:

- **Passed:** 7
- **Passed with exceptions:** 0
- **Conditional:** 2
- **Failed:** 0

Learn more on the [[22_accessibility-tests/step-indicator-accessibility-tests|step indicator accessibility tests page]].

## Package

- **Package usage:** `@forward "usa-step-indicator";`
- **Dependencies:** `uswds-fonts`,
  `uswds-helpers`

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-02-14 | N/A | - Guidance | No | **Added WCAG compliance tag and accessibility test status section.** More information: uswds-site#3098 |
| 2024-11-13 | 3.10.0 | - Accessibility - Guidance - Markup | No | **Removed the `aria-label` from the wrapper of the step indicator component.** This resolves an error related to having an invalid attribute on a `div` element. More information: uswds#6146 |
| 2023-03-09 | 3.4.0 | - Accessibility - Styles | No | **Improved contrast on pending items.** Graphical elements related to pending items now meet accessibility standards for contrast ratio. More information: uswds#5048 |
| 2022-04-28 | 3.0.0 | - Accessibility - Assets - JavaScript - Styles | Breaking | Breaking **Updated to Sass module syntax and new package structure.** More information: uswds#4656 |
