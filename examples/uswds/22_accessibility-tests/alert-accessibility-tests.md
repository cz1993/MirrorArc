---
title: Alert accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/alert/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Alert accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/alert/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS alert component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Alert accessibility status

The USWDS team did 9 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 9 | 3 | 0 | 6 | 0 |

Overview of recent accessibility test results:

- **Passed:** 3
- **Passed with exceptions:** 0
- **Conditional:** 6
- **Failed:** 0

## Test the alert in your project

USWDS tests components in isolation.
You need to test the alert component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Alert accessibility checklist

### General tests

**Color alone is not used to convey meaning.**
When viewing an alert, you never have to rely on color alone to determine part of its meaning.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.8.2

**Alert content meets color contrast requirements.**
When you use ANDI color contrast analyzer on the alert, the contrast between the text and background color is at least 4.5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.2

**All headings are clear and descriptive.**
When you view the alert, the heading is clear and concise.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Each alert and alert icon has a consistent meaning across pages.**
When you use a screen reader or view the page,
the alert icon and layout mean the same thing across all pages where an alert is used.
No other alert or element uses the same icon or layout.
For example, when you see a “warning” alert, the exclamation point icon and yellow design,
supporting ARIA labels, headings and alt text are solely used to show a warning on the page.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 3.2.4 Consistent identification
- USWDS test status: **Conditional**
- Last test: v3.8.2

### Zoom magnification tests

USWDS performed these tests to check alert accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the alert component is used.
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

**Alert remains visible and functional when screen is magnified.**
When you zoom to 400%, you can still read content in the alert and surrounding area easily.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.8.2

### Screen reader tests

USWDS performed these tests to check alert accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the alert component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces the alert in logical order.**
When you use a screen reader and navigate to the alert,
the content in the alert follows the visual location on the page.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Screen reader announces alert region.**
When using a screen reader to access an alert, you hear the role of the region or landmark announced.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AAA
- 1.3.6 Identify purpose
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Screen reader announces role values.**
When you use a screen reader to access an alert, you hear the appropriate role announced.
For example, time-sensitive alerts with `role="alert"` will announce “alert”.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Status alerts are announced by screen readers.**
When triggered, assertive alert (i.e., warning status) content and status message is announced to screen reader users.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 4.1.3 Status Messages
- USWDS test status: **Conditional**
- Last test: v3.8.2

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-01-14 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3048 |
