---
title: Process list accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/process-list/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Process list accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/process-list/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS process list component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Process list accessibility status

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

## Test the process list in your project

USWDS tests components in isolation.
You need to test the process list component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Process list accessibility checklist

### General tests

**Headings are structured in a logical order.**
When you interact with a process list, you understand headings move in a logical order. For example, headings move from `h2` to `h3`.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Conditional**
- Last test: v3.10.0

**Circled numbers, text, and background in the process list meet color contrast requirements.**
When you use a color contrast checker to view the process list, contrast between text, the number color and background color is at least 4.5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.2

**All headings are clear and descriptive.**
When you view the process list, the headings are clear and concise.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Step content is written in plain language.**
When you read content and steps in the process list, the information is easy to understand. Steps are written at the appropriate level for the audience.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AAA
- 3.1.5 Reading level
- USWDS test status: **Conditional**
- Last test: v3.8.2

### Screen reader tests

USWDS performed these tests to check process list accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the process list component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces list name and nested lists.**
When you interact with a process list with a screen reader, you hear the list label, the list item names, and how many list items there are.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.2

**Screen reader announces location of process list and order of steps to match visual order on screen.**
When you use a screen reader to tab into the process list, the number of list items are announced before the first step in the process is described.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Conditional**
- Last test: v3.8.2

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-12-18 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3007 |
