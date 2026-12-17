---
title: Modal accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/modal/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Modal accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/modal/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS modal component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Modal accessibility status

The USWDS team did 14 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 14 | 13 | 0 | 1 | 0 |

Overview of recent accessibility test results:

- **Passed:** 13
- **Passed with exceptions:** 0
- **Conditional:** 1
- **Failed:** 0

## Test the modal in your project

USWDS tests components in isolation.
You need to test the modal component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Modal accessibility checklist

### General tests

**Modal is visible in multiple screen orientations.**
When you view a modal on mobile,
the modal is visible in portrait and landscape views.

- WCAG AA
- 1.3.4 Orientation
- USWDS test status: **Passed**
- Last test: v3.8.2

**Modal content meets color contrast requirements.**
When you use a color contrast checker on modal elements,
contrast between text and background color is at least 4:5.1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.2

**Close icon meets color contrast requirements.**
When you use a color contrast analyzer to look at the “close” icon,
the color of the “x” to close the modal against the background color
has a contrast of at least 3:1.

- WCAG AA
- 1.4.11 Non-text contrast
- USWDS test status: **Passed**
- Last test: v3.8.2

**Headings and labels are descriptive.**
When you view a modal, headings and interactive elements with labels are clear and concise.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Conditional**
- Last test: v3.8.2

### Zoom magnification tests

USWDS performed these tests to check modal accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the modal component is used.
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

**Modal content is visible at 400% zoom.**
When you zoom in at 400%, modal content is still visible.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.8.2

### Keyboard navigation tests

USWDS performed these tests to check modal accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the modal component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the modal.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Active modals can be dismissed without using the mouse.**
When a modal is open, you can close it by pressing the escape key
or by tabbing to the close button and activating it with “space” or “enter”.

- WCAG AA
- 1.4.13 Content on hover or focus
- USWDS test status: **Passed**
- Last test: v3.8.2

**Modal content elements are accessible using a keyboard.**
When you use a keyboard to navigate in a modal,
you can interact with all elements and content within the modal.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.2

**Modal focus stays inside of the modal.**
When you use a keyboard to navigate into a modal,
focus stays inside the modal until you close the modal.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.8.2

**Focus returns to the expected element after the modal is closed.**
When you use a keyboard to close a modal,
focus returns to the element that triggered the modal.

- WCAG A
- 2.4.3 Focus order
- USWDS test status: **Passed**
- Last test: v3.8.2

**Focus follows a logical order inside the modal.**
When you tab inside a modal with your keyboard,
focus on modal interactive elements stays in logical order in relation to other content.
The close button is last focusable element.

- WCAG A
- 2.4.3 Focus order
- USWDS test status: **Passed**
- Last test: v3.8.2

**Focus indicator is clearly visible.**
When you use a keyboard to focus in a modal,
interactive elements will have a visible outline or other clear indication of focus.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.2

**Focused content is always visible.**
When you use a keyboard to navigate through a modal,
the focused element is always at least partially visible.

- WCAG AA
- 2.4.11 Focus Not Obscured (Minimum) (WCAG 2.2)
- USWDS test status: **Passed**
- Last test: v3.8.2

### Screen reader tests

USWDS performed these tests to check modal accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the modal component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces modal headings.**
When you use a screen reader and navigate through a modal,
the modal heading level is announced to indicate the purpose of the modal.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.2

**Screen reader announces modal content in logical order.**
When you use a screen reader and navigate through a modal,
the announced content matches the visual presentation.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Passed**
- Last test: v3.8.2

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-02-14 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3103 |
