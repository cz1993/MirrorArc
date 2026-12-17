---
title: Step indicator accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/step-indicator/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Step indicator accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/step-indicator/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS step indicator component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Step indicator accessibility status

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

## Test the step indicator in your project

USWDS tests components in isolation.
You need to test the step indicator component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Step indicator accessibility checklist

### General tests

**Color is not the only method used to convey information.**
When you view the steps of the step indicator, heading text helps you understand what step you are on.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.8.1

**Step indicator text and background meet color contrast requirements.**
When you use a color contrast checker, contrast between the text and background is at least 4.5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.1

**Step indicator bars meet color contrast requirements.**
When you use a color contrast checker to view the step indicator bars, contrast between the bars and background colors is at least 3:1.

- WCAG AA
- 1.4.11 Non-text contrast
- USWDS test status: **Passed**
- Last test: v3.8.1

**All headings are clear and descriptive.**
When you view the step indicator, headings that state the current step are clear and concise.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Conditional**
- Last test: v3.8.1

**Step indicator appears in the same location across pages.**
When you navigate to different pages of a form, the step indicator is in the same place on each page.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 3.2.3 Consistent navigation
- USWDS test status: **Conditional**
- Last test: v3.8.1

### Zoom magnification tests

USWDS performed these tests to check step indicator accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the step indicator component is used.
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

**Step indicator steps are visible at 400%.**
When you zoom in at 400%, step indicator steps are still visible. Content does not overlap.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.8.1

### Screen reader tests

USWDS performed these tests to check step indicator accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the step indicator component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces steps in indicator.**
When you use a screen reader, you hear the current value of the step indicator.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.1

**Screen reader announces steps in the same order they appear on the page.**
When you navigate through the step indicator with a screen reader and arrow keys, each announced step matches the visual label.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Passed**
- Last test: v3.8.1

**Screen reader announces step indicator list and status.**
When you navigate through the step indicator list with a screen reader and arrow keys, you hear how many list items are within the indicator. If you navigate to an incomplete step, you will hear an incomplete status.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Passed**
- Last test: v3.8.1

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-02-14 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3098 |
