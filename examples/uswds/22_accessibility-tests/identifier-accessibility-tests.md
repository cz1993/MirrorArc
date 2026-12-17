---
title: Identifier accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/identifier/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Identifier accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/identifier/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS identifier component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Identifier accessibility status

The USWDS team did 16 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 16 | 11 | 0 | 5 | 0 |

Overview of recent accessibility test results:

- **Passed:** 11
- **Passed with exceptions:** 0
- **Conditional:** 5
- **Failed:** 0

## Test the identifier in your project

USWDS tests components in isolation.
You need to test the identifier component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Identifier accessibility checklist

### General tests

**Color alone is not used to convey information.**
When viewing the identifier, you never have to rely on color alone to understand information.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.8.1

**Identifier text meets color contrast requirements.**
When you use a color contrast checker to view the identifier, contrast between the text color and background color is at least 4.5:1.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Conditional**
- Last test: v3.8.1

**Identifier icons meets color contrast requirements.**
When you use a color contrast checker to view the identifier, contrast between the icon and adjacent colors is at least 3:1.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 1.4.11 Non-text contrast
- USWDS test status: **Conditional**
- Last test: v3.8.1

**Links provide direct location description.**
You can read the text of any link in the identifier to understand where the link will take you.

- WCAG A
- 2.4.4 Link purpose (in context)
- USWDS test status: **Passed**
- Last test: v3.8.1

**Identifier appears consistently.**
The identifier appears in the same location on every page of your government website.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 3.2.3 Consistent navigation
- USWDS test status: **Conditional**
- Last test: v3.8.1

**Icon identifies external links.**
An external link in the identifier will have an icon next to it that indicates the user will be taken away from the current site.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 3.2.4 Consistent identification
- USWDS test status: **Conditional**
- Last test: v3.8.1

### Zoom magnification tests

USWDS performed these tests to check identifier accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the identifier component is used.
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

**Text can be resized without loss of information.**
When you zoom in to 200%, text remains readable and visible within the identifier.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.8.1

**Identifier links are visible and functional when screen is magnified.**
When you zoom in to 400%, identifier links are stacked and visible. No left-to-right scrolling is required.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.8.1

### Keyboard navigation tests

USWDS performed these tests to check identifier accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the identifier component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the identifier.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Keyboard navigates through links in logical order.**
When tabbing through the identifier, you can access the links in a logical reading order.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Passed**
- Last test: v3.8.1

**Keyboard navigates through all elements in identifier.**
When you navigate through the identifer with a keyboard, you can interact with every element inside the identifier.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.1

**Identifier does not trap keyboard focus.**
When you navigate with a keyboard, you can easily move into and out of the identifier.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.8.1

**Focus follows logical content order.**
When you tab through the identifier with a keyboard, the focus stays in order of the content as intended.

- WCAG A
- 2.4.3 Focus order
- USWDS test status: **Passed**
- Last test: v3.8.1

**Focus indicator is clearly visible.**
When you use a keyboard to focus on identifier elements, you will see a visible outline or other clear indication of focus.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.1

**Tabbing alone does not activate a link or other element.**
When you move around in the identifier with a keyboard, you have to take specific action to activate any interactive elements.

- WCAG A
- 3.2.1 On Focus
- USWDS test status: **Passed**
- Last test: v3.8.1

### Screen reader tests

USWDS performed these tests to check identifier accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the identifier component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces descriptive text for logos.**
When you use a screen reader on an identifier, the screen reader announces descriptive text for logos present in the identifier.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.1.1 Non-text content
- USWDS test status: **Conditional**
- Last test: v3.8.1

**Screen reader announces identifier region.**
When using a screen reader, you will hear “Region identifier” or “Agency identifer” when you reach the identifier region on the page.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.1

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-08-13 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2754 |
