---
title: Input mask accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/input-mask/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Input mask accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/input-mask/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS input mask component should pass these manual accessibility tests.

Failed WCAG 2.1 AA

## Input mask accessibility status

The USWDS team did 9 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 9 | 6 | 2 | 0 | 1 |

Overview of recent accessibility test results:

- **Passed:** 6
- **Passed with exceptions:** 2
- **Conditional:** 0
- **Failed:** 1

## Test the input mask in your project

USWDS tests components in isolation.
You need to test the input mask component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Input mask accessibility checklist

### General tests

**Input mask heading is clear and descriptive.**
When you view the input mask, the headings and hint text are clear and concise.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Passed**
- Last test: v3.11.0

### Zoom magnification tests

USWDS performed these tests to check input mask accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the input mask component is used.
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

**Input mask remains visible and functional when screen is magnified.**
When you zoom in to 200%, the input mask is still readable, legible, usable and properly sized.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.11.0

### Keyboard navigation tests

USWDS performed these tests to check input mask accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the input mask component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the input mask.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**The input mask is operable using only a keyboard.**
Using only a keyboard, you can navigate to the input mask, type in it, and navigate away from it.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.11.0

**Input mask does not trap focus.**
When you navigate with a keyboard, you can easily move into and out of the input mask.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.11.0

**Tabbing into the input mask doesn’t trigger a change of context.**
When using a keyboard to access the input mask, there is no change until you activate it with the enter key or spacebar. For example, entering text doesn’t cause the focus to jump to the next field.

- WCAG A
- 3.2.1 On Focus
- USWDS test status: **Passed**
- Last test: v3.11.0

### Screen reader tests

USWDS performed these tests to check input mask accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the input mask component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces field purpose.**
When using a screen reader to access the input mask field, you hear the field label, text related to the field, and whether or not the field is required.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.11.0

**Clear feedback is provided.**
When you type into the input mask and make a mistake, you receive clear instructions about how to fix your mistake. This feedback should be shown on the page and announced through screen readers.

**The input mask component does not pass this test.**

The input mask does not announce invalid data entry and correction suggestions aren't provided.

We have logged this issue and are prioritizing it.
Learn
more about this issue on GitHub.

- WCAG AA
- 3.3.3 Error suggestion
- USWDS test status: **Failed**
- Last test: v3.11.0

**Screen readers announce the field’s purpose.**
When using a screen reader, you hear the purpose of the input mask field. For example, you hear “Enter your U.S. telephone number.”

**The input mask component may not pass all elements of this test.**

The input mask may not allow auto complete when collecting data about a user.

We have logged this issue and are prioritizing it.
Learn
more about this issue on GitHub.

- WCAG AA
- 1.3.5 Identify input purpose
- USWDS test status: **Passed with exceptions**
- Last test: v3.11.0

**Instructions and hint text are read by a screen reader.**
When you access an input mask with a screen reader, the instructions, example, and hint text are announced. You can also hear if the field is required.

**The input mask component may not pass all elements of this test.**

Instructions and examples are next to the input mask field but it is not clear to users that there are invalid character combinations.

We have logged this issue and are prioritizing it.
Learn
more about this issue on GitHub.

- WCAG A
- 3.3.2 Labels or instructions
- USWDS test status: **Passed with exceptions**
- Last test: v3.11.0
