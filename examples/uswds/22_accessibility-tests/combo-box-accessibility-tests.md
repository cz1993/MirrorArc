---
title: Combo box accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/combo-box/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Combo box accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/combo-box/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS combo box component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Combo box accessibility status

The USWDS team did 16 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 16 | 13 | 0 | 3 | 0 |

Overview of recent accessibility test results:

- **Passed:** 13
- **Passed with exceptions:** 0
- **Conditional:** 3
- **Failed:** 0

## Test the combo box in your project

USWDS tests components in isolation.
You need to test the combo box component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Combo box accessibility checklist

### General tests

**Combo box works on mobile devices.**
On mobile devices and tablets, combo box should work in both portrait and landscape orientation with no loss of functionality.

- WCAG AA
- 1.3.4 Orientation
- USWDS test status: **Passed**
- Last test: v3.8.0

**Color is not the only method used to convey meaning.**
When viewing a combo box, you never have to rely only on color to understand content.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.8.0

**Text content inside the combo box has proper contrast.**
When viewing the combo box, the text content within it has 4.5:1 contrast for both selected and deselected states.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.0

**Combo box icon elements have proper contrast.**
When you use a color contrast analyzer, the contrast between the clear content “x” button and dropdown arrow is at least 3:1 from their respective surrounding backgrounds.

- WCAG AA
- 1.4.11 Non-text contrast
- USWDS test status: **Passed**
- Last test: v3.8.0

**Combo box has appropriate labels and instructions.**
When you view or interact with the combo box component on your page, it is accompanied by a descriptive label.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Passed**
- Last test: v3.8.0

**Page context does not change before form submission.**
Unless notified beforehand, page content stays the same until you submit the form. If selection results are opened within a new window, an advanced warning should be given alongside combo box instructions.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 3.2.2 On Input
- USWDS test status: **Conditional**
- Last test: v3.8.1

### Zoom magnification tests

USWDS performed these tests to check combo box accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the combo box component is used.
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

**Using zoom does not obstruct the combo box.**
When you zoom to 400%, you can see the combo box input and initial dropdown options. It does not overlap with other content and no scrolling is needed to see the dropdown has opened.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.8.0

### Keyboard navigation tests

USWDS performed these tests to check combo box accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the combo box component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the combo box.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Focus indicator is clearly visible around combo box.**
When you tab into a combo box, a visible outline or other clear indication of focus appears around the combo box and options within.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.0

**Tabbing into the combo box doesn’t trigger a change of context.**
When using a keyboard to access the combo box, there is no change until you activate with enter key or spacebar.

- WCAG A
- 3.2.1 On Focus
- USWDS test status: **Passed**
- Last test: v3.8.0

**Keyboard actions can access all combo box functionality.**
You can type, select, clear input and perform all other functions in a combo box element using only your keyboard.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.0

### Screen reader tests

USWDS performed these tests to check combo box accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the combo box component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces type and number of options.**
When interacting with the combo box with a screen reader, you hear the component’s label, the option names, and how many options there are.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen reader announces “combo box” upon initial interaction.**
When you tab onto a combo box with a screen reader, you hear “combo box” along with instructions needed to complete the combo box.

- WCAG AA
- 1.3.5 Identify input purpose
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen readers identify combo boxes the same way when more than one is on a page.**
When you tab to a combo box on a page that has other combo boxes, you will hear “combo box” every time you tab to a new combo box.

- WCAG AA
- 3.2.4 Consistent identification
- USWDS test status: **Passed**
- Last test: v3.8.0

**Combo box offers visual and auditory instructions.**
When you use the combo box component, you hear details about the purpose of the input with a screen reader and see them on the page. The instructions are specific to the form’s intent (e.g., “Select a state”, “Select a fruit”).

- WCAG A
- 3.3.2 Labels or instructions
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen reader announces label, role, value, and state for combo box.**
When you tab to a combo box, you hear its label, that it is a combo box, its expanded or collapsed state, and the current value if the field has one. For example, “Select a fruit, combo box, collapsed.” If a value is present, you also hear that value (for example, “Blackberry”).

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Conditional**
- Last test: v3.8.0

**Screen reader announces a default selection without opening the list.**
Test a combo box that already has a value (`data-default-value` or an equivalent preset). When you tab to it while collapsed, you hear the current value. You should not have to expand the list to learn what is selected.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Conditional**
- Last test: v3.8.0

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-09-18 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2811 |
