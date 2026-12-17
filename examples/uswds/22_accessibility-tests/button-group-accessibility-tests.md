---
title: Button group accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/button-group/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Button group accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/button-group/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS button group component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Button group accessibility status

The USWDS team did 13 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 13 | 10 | 0 | 3 | 0 |

Overview of recent accessibility test results:

- **Passed:** 10
- **Passed with exceptions:** 0
- **Conditional:** 3
- **Failed:** 0

## Test the button group in your project

USWDS tests components in isolation.
You need to test the button group component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Button group accessibility checklist

### General tests

**Color is not the only method used to convey button meaning.**
When you view buttons in a group, you can see and read text, and do not have to rely on color alone for meaning.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.8.1

**Button group content meets color contrast requirements.**
When you use ANDI color contrast analyzer on a button in a group, the contrast between the text and background color is at least 4:5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.1

**The width of each button is at least 44 px.**
When you select “inspect element” to review a button’s size, you can see the total width of the button is at least 44 pixels wide.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AAA
- 2.5.5 Target size
- USWDS test status: **Conditional**
- Last test: v3.8.1

**Content and buttons don’t change until the user takes an action.**
When navigating into a button group, the content stays the same on initial interaction. Nothing else happens until you take action to interact.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 3.2.2 On Input
- USWDS test status: **Conditional**
- Last test: v3.8.1

### Zoom magnification tests

USWDS performed these tests to check button group accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the button group component is used.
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

**Using zoom does not obstruct the button group.**
When you zoom to 400%, you can see the button group and scroll up and down. It does not overlap with other content and there is no loss of information on the page.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.8.1

### Keyboard navigation tests

USWDS performed these tests to check button group accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the button group component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the button group.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Keyboard actions can access all button group functionality.**
You can navigate back and forth between buttons in the button group and perform all other functions using only your keyboard.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.1

**Button group does not trap keyboard focus.**
When you use your keyboard to tab back and forth in a button group, you can easily move in and out to get to other content.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.8.1

**Button focus follows logical content order.**
When you tab through the button group with a keyboard, the focus stays in order of the content as intended.

- WCAG A
- 2.4.3 Focus order
- USWDS test status: **Passed**
- Last test: v3.8.1

**Focus indicator is clearly visible on button group.**
When you use a keyboard to tab into the buttons in a group, the selected button has a visible outline or other clear indication of focus.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.1

**Focus indicators have proper size, perimeter, and contrast.**
When you use a keyboard to tab into a button group, the focus indicator has proper size, perimeter and contrast.

- WCAG AAA
- 2.4.13 Focus appearance (WCAG 2.2)
- USWDS test status: **Passed**
- Last test: v3.8.1

### Screen reader tests

USWDS performed these tests to check button group accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the button group component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces buttons in group.**
When you use a screen reader to navigate into a button group, the button labels you hear match the visual labels on the screen.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.1

**Buttons are announced in the same order that they appear on the page.**
When you navigate to the first button in a group using a screen reader and tab back and forth between buttons, the announced button labels match the visual presentation.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Passed**
- Last test: v3.8.1

**Screen reader announces labels and state of each element.**
When you use a screen reader and tab through a button group, you hear the element “button” or “link” and that it is part of a group. You will also hear if a link has been visited or not.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Conditional**
- Last test: v3.8.1

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-12-19 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3009 |
