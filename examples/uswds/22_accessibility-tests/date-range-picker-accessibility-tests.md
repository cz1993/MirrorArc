---
title: Date range picker accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/date-range-picker/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Date range picker accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/date-range-picker/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS date range picker component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Date range picker accessibility status

The USWDS team did 16 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 16 | 13 | 1 | 2 | 0 |

Overview of recent accessibility test results:

- **Passed:** 13
- **Passed with exceptions:** 1
- **Conditional:** 2
- **Failed:** 0

## Test the date range picker in your project

USWDS tests components in isolation.
You need to test the date range picker component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Date range picker accessibility checklist

### General tests

**Touch target size for all clickable elements meets height and width requirements.**
When you select any date range picker element to inspect and review component code,
you can see the total width of the touch target is at least 24 pixels wide and 24 pixels tall.

- WCAG AA
- 2.5.8 Target Size (WCAG 2.2)
- USWDS test status: **Passed**
- Last test: v3.7.1

**Content doesn’t change before submission.**
When you enter a date into the date range picker,
the date stays the same and content doesn’t change unless you take another action (e.g., you hit the submit button).

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 3.2.2 On Input
- USWDS test status: **Conditional**
- Last test: v3.7.1

**Errors are clearly identified.**
If you type in a date range in an incorrect format, the error is identified and described to you in the text.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 3.3.1 Error identification
- USWDS test status: **Conditional**
- Last test: v3.7.1

**Text instructions for the date range picker are clear.**
When you view the date range picker, you find clear, simple instructions in text for what type of date format is expected.

**The date range picker component may not pass all elements of this test.**

The helper text relates to what format is expected of the date,
but there are not visible instructions for how to use the calendar button.
To meet user needs, you will need to add instructions for each element in the date picker.

We have logged this issue and are prioritizing it.
Learn
more about this issue on GitHub.

- WCAG A
- 3.3.2 Labels or instructions
- USWDS test status: **Passed with exceptions**
- Last test: v3.7.1

### Zoom magnification tests

USWDS performed these tests to check date range picker accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the date range picker component is used.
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

**Date range picker elements are visible and functional when screen is magnified.**
When you zoom in to 200%, you can use the date range picker components with no loss of information.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.7.1

**Using zoom does not obstruct the date range picker.**
When you zoom to 400%, you can see the date range picker and options.
It does not overlap with other content and no scrolling is needed.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.7.1

### Keyboard navigation tests

USWDS performed these tests to check date range picker accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the date range picker component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the date range picker.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Date range picker elements are accessible using only keyboard.**
When you use a keyboard, you can navigate in and out of all the date range picker elements using only the keyboard
(e.g., date entry fields, calendar buttons, date range picker calendar).

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.7.1

**Date range picker does not trap keyboard focus.**
When you tab through the date range picker with a keyboard,
you can easily move in and out of the elements to get to other content.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.7.1

**Focus follows logical content order.**
When you tab through a date range picker with a keyboard,
focus on the input field and calendar button stays in logical order in relation to the other content.

- WCAG A
- 2.4.3 Focus order
- USWDS test status: **Passed**
- Last test: v3.7.1

**Focus indicator is clearly visible.**
When you use a keyboard to focus on the date range picker entry field, button, and/or inside the calendar,
you see a visible outline or other clear indication of focus for interactive elements.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.7.1

**Focus indicators have proper size, perimeter, and contrast.**
When you use a keyboard to tab into a date range picker, the focus indicator has proper size, perimeter and contrast.

- WCAG AAA
- 2.4.13 Focus appearance (WCAG 2.2)
- USWDS test status: **Passed**
- Last test: v3.7.1

**Tabbing into the date range picker doesn’t trigger a change of context.**
When using a keyboard to select elements in the date range picker,
there is no change until you activate the component with the enter key or spacebar.

- WCAG A
- 3.2.1 On Focus
- USWDS test status: **Passed**
- Last test: v3.7.1

### Screen reader tests

USWDS performed these tests to check date range picker accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the date range picker component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces date range picker elements.**
When you use a screen reader and navigate through a date range picker,
you hear you can edit the text input and open the calendar button.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.7.1

**Screen reader announces elements to match visual order on screen.**
When you use a screen reader to tab into the date range picker,
elements are announced in the same order that they appear on the page.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Passed**
- Last test: v3.7.1

**Screen reader announces date range picker fields and their purpose.**
When you navigate to the date entry field, you hear that the input expects the day, month and year.

- WCAG AA
- 1.3.5 Identify input purpose
- USWDS test status: **Passed**
- Last test: v3.7.1

**Screen reader announces date range picker component and date selection status.**
When you use a screen reader with the date range picker calendars, you hear the element labels,
the role and the state. If there is a date already selected, you hear the selection.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Passed**
- Last test: v3.7.1

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-01-14 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3052 |
