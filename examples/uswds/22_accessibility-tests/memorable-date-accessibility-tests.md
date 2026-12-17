---
title: Memorable date accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/memorable-date/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Memorable date accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/memorable-date/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS memorable date component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Memorable date accessibility status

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

## Test the memorable date in your project

USWDS tests components in isolation.
You need to test the memorable date component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Memorable date accessibility checklist

### General tests

**Memorable date display is consistent on mobile devices.**
When you view the memorable date component on mobile devices and tablets, it displays in both portrait and landscape orientation with no loss of functionality.

- WCAG AA
- 1.3.4 Orientation
- USWDS test status: **Passed**
- Last test: v3.8.2

**Memorable date fields announce their purpose.**
When you navigate to the select and input fields, you hear that the input expects the day, month, or year.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 1.3.5 Identify input purpose
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Element label text and background meet color contrast requirements.**
When you use ANDI or another color contrast analyzer on memorable date, all labels and text inside elements meet a 4.5:1 WCAG contrast ratio.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.2

**Memorable date elements have proper contrast.**
When you use a color contrast analyzer, the contrast between the outline of the select component, text inputs, and select icon is at least 3:1 from their respective surrounding backgrounds.

- WCAG AA
- 1.4.11 Non-text contrast
- USWDS test status: **Passed**
- Last test: v3.8.2

**Touch target size for all clickable elements meets height and width requirements.**
The size and spacing of the touch target are at least 24px wide and 24px tall.

- WCAG AA
- 2.5.8 Target Size (WCAG 2.2)
- USWDS test status: **Passed**
- Last test: v3.8.2

### Zoom magnification tests

USWDS performed these tests to check memorable date accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the memorable date component is used.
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

**Using zoom does not obstruct memorable date elements.**
When you zoom in to 400%, the content is still visible on the page. There is also no need for horizontal scrolling.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.8.2

### Keyboard navigation tests

USWDS performed these tests to check memorable date accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the memorable date component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the memorable date.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Keyboard actions can access all memorable date functionality.**
You can change month, day and year and perform all other functions in a memorable date element using only your keyboard.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.2

**Memorable date does not trap keyboard focus.**
When you select elements in the memorable date component with a keyboard, you can easily move in and out to get to other content.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.8.2

**Focus indicator is clearly visible around memorable date elements.**
When tabbing through the memorable date, a visible indicator shows where the user is.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.2

**Tabbing into the memorable date doesn’t trigger a change of context.**
When using a keyboard to select elements in the memorable date, there is no change until you activate the component with the enter key or spacebar.

- WCAG A
- 3.2.1 On Focus
- USWDS test status: **Passed**
- Last test: v3.8.2

### Screen reader tests

USWDS performed these tests to check memorable date accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the memorable date component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces example text, label or supportive text.**
When interacting with the memorable date with a screen reader, you hear the field labels, text related to the field, and whether or not the field is required.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.2

**Field labels, date values and formats are announced.**
When using a screen reader and you tab through the memorable date, you can hear field labels (e.g., “Date of birth”), the type of data that’s being requested (e.g., “Month combo box”), and in which format.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Passed**
- Last test: v3.8.2

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-11-19 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2919 |
