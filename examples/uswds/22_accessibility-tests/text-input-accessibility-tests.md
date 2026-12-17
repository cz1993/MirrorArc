---
title: Text input accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/text-input/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Text input accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/text-input/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS text input component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Text input accessibility status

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

## Test the text input in your project

USWDS tests components in isolation.
You need to test the text input component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Text input accessibility checklist

### General tests

**Instructions that use visual cues also provide non-visual instruction.**
If you use visual cues like shapes or locations to describe controls (e.g., “input below”), also provide extra instructions. This way, users who can’t see shapes or locations can still understand how to use the controls.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.3.3 Sensory characteristics
- USWDS test status: **Conditional**
- Last test: v3.8.0

**Text inputs work on mobile devices.**
On mobile devices and tablets, text inputs should work in both portrait and
landscape orientation with no loss of functionality.

- WCAG AA
- 1.3.4 Orientation
- USWDS test status: **Passed**
- Last test: v3.8.0

**Color is not the only method used to convey meaning.**
When you use text input fields, you never have to rely only on color to understand content.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.8.0

### Zoom magnification tests

USWDS performed these tests to check text input accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the text input component is used.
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

**Text inputs remain functional when screen is magnified.**
When you zoom to 200%, the text area remains visible and functional.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.8.0

### Keyboard navigation tests

USWDS performed these tests to check text input accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the text input component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the text input.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Text field is accesible via keyboard navigation.**
Using only a keyboard, you can navigate to the text field, type in it, and navigate away from it.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.0

**Focus indicators are clearly visible around text inputs.**
When you use a keyboard to tab into a text input, you see an indicator around the input field.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.0

### Screen reader tests

USWDS performed these tests to check text input accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the text input component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Fields and labels are read in the same order that they appear on the page.**
When you use a screen reader and navigate through input fields, you hear each text field and
label announced in the same order in which they appear on the page (e.g., left to right and
top to bottom for English pages).

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Conditional**
- Last test: v3.8.0

**Screen reader announces field purpose.**
When you use a screen reader and navigate to a text input, you hear that the purpose
of the input is to type in text. For example, “Edit, blank. Type in text.”

- WCAG AA
- 1.3.5 Identify input purpose
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen reader announces field labels and instructions.**
When you use a screen reader and navigate to a text input, you hear the label or
instructions that appear above the text area. (For example, “Enter first name.”)

- WCAG A
- 3.3.2 Labels or instructions
- USWDS test status: **Passed**
- Last test: v3.8.0

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-06-19 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2697 |
