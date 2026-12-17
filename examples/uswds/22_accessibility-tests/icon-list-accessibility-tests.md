---
title: Icon list accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/icon-list/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Icon list accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/icon-list/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS icon list component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Icon list accessibility status

The USWDS team did 7 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 7 | 1 | 0 | 6 | 0 |

Overview of recent accessibility test results:

- **Passed:** 1
- **Passed with exceptions:** 0
- **Conditional:** 6
- **Failed:** 0

## Test the icon list in your project

USWDS tests components in isolation.
You need to test the icon list component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Icon list accessibility checklist

### General tests

**Descriptive alt text identifies icon purpose.**
When you view icons in an icon list component, you can mouse over an icon to see its meaning or purpose. Decorative icons will have no alt text.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.1.1 Non-text content
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Color alone is not used to convey information.**
When you view an icon list, you never have to rely on color alone to understand the meaning of the icons being used.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Icons meet color contrast requirements.**
When you look at an icon list and use ANDI or another color contrast analyzer to look at the hex numbers, contrast between the icons and the background is at least 3:1.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 1.4.11 Non-text contrast
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Icon list content is written in plain language.**
When you read the content in the icon list, the information is easy to understand. Content is written at the appropriate level for the audience.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AAA
- 3.1.5 Reading level
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Icons used in an icon list are used the same way across the site.**
When you see or tab to any icon list, icons used will always be represent the same thing in other lists on other parts of the website.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 3.2.4 Consistent identification
- USWDS test status: **Conditional**
- Last test: v3.8.2

### Zoom magnification tests

USWDS performed these tests to check icon list accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the icon list component is used.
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

**Text and icons retain functionality when screen is magnified.**
When you zoom in to 200%, icons and text are readable and retain all of their functionality.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.8.2

### Screen reader tests

USWDS performed these tests to check icon list accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the icon list component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces icon meaning and purpose when needed.**
When you listen to icon descriptions in a list using a screen reader, you can understand their meaning. Alt text descriptions indicate purpose.

**This test is only relevant if your icons have meaning and you choose to expose them to screen readers. Visit [[21_components/icon-list|icon list accessibility guidance]] for more information.**
Be sure to test this in your project.

- WCAG AAA
- 1.3.6 Identify purpose
- USWDS test status: **Conditional**
- Last test: v3.8.2

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-12-13 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3008 |
