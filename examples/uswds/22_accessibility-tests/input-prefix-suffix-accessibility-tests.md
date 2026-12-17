---
title: Input prefix/suffix accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/input-prefix-suffix/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Input prefix/suffix accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/input-prefix-suffix/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS input prefix or suffix component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Input prefix/suffix accessibility status

The USWDS team did 12 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 12 | 11 | 0 | 1 | 0 |

Overview of recent accessibility test results:

- **Passed:** 11
- **Passed with exceptions:** 0
- **Conditional:** 1
- **Failed:** 0

## Test the input prefix/suffix in your project

USWDS tests components in isolation.
You need to test the input prefix/suffix component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Input prefix/suffix accessibility checklist

### General tests

**Display is consistent in mobile views.**
When you view the input prefix-suffix component on mobile devices, it displays in both portrait and landscape orientation with no loss of functionality.

- WCAG AA
- 1.3.4 Orientation
- USWDS test status: **Passed**
- Last test: v3.11.0

**Color alone is not used to convey information.**
When viewing an input prefix-suffix, you do not have to rely on color alone to understand part of its meaning.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.11.0

**Input prefix suffix meets color contrast requirements.**
When you view the input prefix suffix on a page and use ANDI or color contrast analyzer to look at the hex colors, contrast between the button background and text is at least 4.5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.11.0

**Input prefix-suffix elements have proper contrast.**
When you use a color contrast analyzer, the contrast between the outline of the text field, text inputs, and icons are at least 3:1 from their respective surrounding backgrounds.

- WCAG AA
- 1.4.11 Non-text contrast
- USWDS test status: **Passed**
- Last test: v3.11.0

**Labels or instructions are provided.**
Clear, concise instructions on the type and format of required data is visible above the input prefix-suffix.

- WCAG A
- 3.3.2 Labels or instructions
- USWDS test status: **Passed**
- Last test: v3.11.0

### Zoom magnification tests

USWDS performed these tests to check input prefix/suffix accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the input prefix/suffix component is used.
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

**Content remains visible and functional when screen is magnified.**
When you zoom in to 200%, text stays in position inside the text field, and the input prefix-suffix icon or text retains its position inside the field.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.11.0

### Keyboard navigation tests

USWDS performed these tests to check input prefix/suffix accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the input prefix/suffix component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the input prefix/suffix.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Field can be accessed with keyboard navigation.**
Using only a keyboard, you’re able to tab into and out of the text input field associated with the input prefix-suffix.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.11.0

**Input prefix-suffix does not trap keyboard focus.**
When you access the text input area with a keyboard, you can easily move in and out to get to other content.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.11.0

**Focus indicators are clearly visible.**
When you use a keyboard to navigate through the input prefix-suffix, there will be a visible outline or other clear indication around each element where the focus is.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.11.0

### Screen reader tests

USWDS performed these tests to check input prefix/suffix accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the input prefix/suffix component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Images are hidden from screen readers.**
When using a screen reader, you hear no indication nor description of an icon.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.1.1 Non-text content
- USWDS test status: **Conditional**
- Last test: v3.11.0

**Screen reader announces text, label or supportive text.**
When interacting with the input prefix-suffix with a screen reader, you hear the field labels, text related to the field, and whether or not the field is required.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.11.0

**Each icon has a consistent meaning across pages.**
When you use a screen reader or view a input prefix-suffix icon, the icon’s meaning is the same across all pages.

- WCAG AA
- 3.2.4 Consistent identification
- USWDS test status: **Passed**
- Last test: v3.11.0

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-04-24 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3156 |
