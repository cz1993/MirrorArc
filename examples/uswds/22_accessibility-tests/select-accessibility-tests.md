---
title: Select accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/select/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Select accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/select/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS select component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Select accessibility status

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

## Test the select in your project

USWDS tests components in isolation.
You need to test the select component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Select accessibility checklist

### General tests

**Select component works on mobile devices.**
On mobile devices and tablets,
the select component should work in both portrait and landscape orientation with no loss of functionality.

- WCAG AA
- 1.3.4 Orientation
- USWDS test status: **Passed**
- Last test: v3.8.0

**Select text and background meet color contrast requirements.**
When you use ANDI or another color contrast analyzer on select,
contrast between the text and the background is at least 4.5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.0

**Select component has appropriate labels and instructions.**
When you view or interact with the select component on your page,
it is accompanied by a descriptive label.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Passed**
- Last test: v3.8.0

**Select component offers visual and auditory instructions.**
When you view or interact with the select component,
you hear details about the purpose of the input with a screen reader and see them on the page.
The instructions are specific to the component’s intent (e.g., “Select a state”, “Select a fruit”).

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 3.3.2 Labels or instructions
- USWDS test status: **Conditional**
- Last test: v3.8.0

### Zoom magnification tests

USWDS performed these tests to check select accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the select component is used.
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

**Select component remains functional when screen is magnified.**
When you view the select and zoom to 400%,
the select list remains both visible and functional.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.8.0

### Keyboard navigation tests

USWDS performed these tests to check select accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the select component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the select.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**All features of the select element are keyboard operable.**
When using a keyboard,
you are able to tab into the select element, arrow down to select an option, and hit enter to select.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.0

**The focus indicator appears around every element in the select component.**
When navigating to select,
you can see the focus indicator appear around the select component and on options within the select dropdown.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.0

**Navigating to select doesn’t trigger a change of context.**
When you interact with the select component,
the context of the component doesn’t change.
For example, landing on select doesn’t cause a window to open or focus to jump to another field.

- WCAG A
- 3.2.1 On Focus
- USWDS test status: **Passed**
- Last test: v3.8.0

### Screen reader tests

USWDS performed these tests to check select accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the select component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces select dropdown items in a list.**
When you navigate with arrow keys,
`enter` and `spacebar` key while using a screen reader, you hear the the drop down label and items in the list.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.0

**Select options are read in the same order that they appear on the page.**
When you use a screen reader and navigate through the dropdown list,
you hear each text option in the same order in which they appear on the page.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen reader provides information about the purpose of the select.**
When you are using a screen reader,
you will know the common purpose of the select option (e.g., “Select your state”).

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 1.3.5 Identify input purpose
- USWDS test status: **Conditional**
- Last test: v3.8.0

**Content doesn’t change until the user takes an action to change it.**
When using a screen reader to navigate to the select,
if you don’t take a prompted action, the content stays the same.

- WCAG A
- 3.2.2 On Input
- USWDS test status: **Passed**
- Last test: v3.8.0

**Select components are identified consistently.**
When using a screen reader to navigate a page with multiple select components,
each of them is announced as a select.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 3.2.4 Consistent identification
- USWDS test status: **Conditional**
- Last test: v3.8.0

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-06-19 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2702 |
