---
title: List accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/list/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# List accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/list/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS list component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## List accessibility status

The USWDS team did 5 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 5 | 5 | 0 | 0 | 0 |

Overview of recent accessibility test results:

- **Passed:** 5
- **Passed with exceptions:** 0
- **Conditional:** 0
- **Failed:** 0

## Test the list in your project

USWDS tests components in isolation.
You need to test the list component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## List accessibility checklist

### Zoom magnification tests

USWDS performed these tests to check list accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the list component is used.
2. Enlarge the view of your screen to 200%.
3. Once zoomed, use a mouse to complete the tests in the checklist.

---

Use one of the following methods to control screen magnification in your browser:

1. **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen.
   Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen.
   (To reset the zoom to the original value, click `ctrl` + `0`.)
2. **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen.
   (To reset the zoom to the original value, click `command` + `0`.)
3. **Browser settings**: Customize your browser settings to display pages at 200%.

**Text retains functionality when screen is magnified.**
When you zoom into 200%,
you can still see all list content.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.8.0

### Screen reader tests

USWDS performed these tests to check list accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the list component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces list.**
When you listen to a list with a screen reader,
the screen reader announces that it is a list and tells you how many items are in the list.
For example, “List; four items.”

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen reader announces list items in the correct order.**
When you listen to a list with a screen reader,
the screen reader announces list items in the same order that they appear on the screen (e.g., top to bottom for English pages).

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen reader correctly reads unordered lists.**
When you listen to an unordered list with a screen reader,
you hear “bullet item name” or “bullet” before each list item.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen reader correctly reads ordered lists.**
When you listen to an ordered list with a screen reader,
you hear the number announced before each list item (e.g., “Two; list item text”).

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.0

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-08-13 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2746 |
