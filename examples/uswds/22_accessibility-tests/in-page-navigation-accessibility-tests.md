---
title: In-page navigation accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/in-page-navigation/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# In-page navigation accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/in-page-navigation/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS in-page navigation component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## In-page navigation accessibility status

The USWDS team did 14 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 14 | 10 | 0 | 4 | 0 |

Overview of recent accessibility test results:

- **Passed:** 10
- **Passed with exceptions:** 0
- **Conditional:** 4
- **Failed:** 0

## Test the in-page navigation in your project

USWDS tests components in isolation.
You need to test the in-page navigation component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## In-page navigation accessibility checklist

### General tests

**In-page navigation adjusts on mobile.**
When you rotate between portrait mode and landscape mode on a mobile device, in-page navigation is not restricted to a single view.

- WCAG AA
- 1.3.4 Orientation
- USWDS test status: **Passed**
- Last test: v3.8.1

**Color is not the only method used to convey in-page navigation link states.**
When you view the in-page navigation links, you can read text to understand what page you are on. There may also be underlining missing to indicate you are on the current page.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.8.1

**In-page navigation text and background meet color contrast requirements.**
When you use a color contrast checker to view the in-page navigation, contrast between the text and background colors is at least 4.5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.1

**Navigation links clearly indicate location on the website.**
When you view the in-page navigation, there is distinct styling that gives clear visual indication of where you are on the page. When using a screen reader, you will hear “current” as the indicator for location.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AAA
- 2.4.8 Location
- USWDS test status: **Conditional**
- Last test: v3.8.1

### Zoom magnification tests

USWDS performed these tests to check in-page navigation accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the in-page navigation component is used.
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

**In-page navigation text and links are visible and functional when screen is magnified.**
When you zoom in to 200%, in-page links are still readable and legible and properly sized.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.8.1

### Keyboard navigation tests

USWDS performed these tests to check in-page navigation accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the in-page navigation component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the in-page navigation.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Keyboard can access all in-page navigation links.**
When you navigate through the in-page navigation with a keyboard, you can interact with every link inside it.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.1

**In-page navigation content does not trap keyboard focus.**
When you tab through in-page navigation links with a keyboard, you can easily move into and out to get to other content.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.8.1

**Focus follows logical content order.**
When you tab through the in-page navigation with a keyboard, the focus on the links moves in logical order in relation to the other links there.

- WCAG A
- 2.4.3 Focus order
- USWDS test status: **Passed**
- Last test: v3.8.1

**Focus indicator is clearly visible for in-page navigation.**
When you use a keyboard to tab into the in-page navigation, there will be a visible outline or other clear indication of focus on links.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.1

**Heading order is the same as displayed on the page.**
When you use the keyboard to access in-page navigation, headings are nested appropriately and match the header order as they appear on the page.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Conditional**
- Last test: v3.8.1

### Screen reader tests

USWDS performed these tests to check in-page navigation accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the in-page navigation component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces in-page navigation region.**
When using a screen reader to access the in-page navigation, you hear “complementary navigation region” or “complementary landmark”, identifying the navigation pane.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.1

**Screen reader announces links in logical order.**
When you use a screen reader and reach in-page navigation links, they will be announced in the order that matches the order of content on the page.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Conditional**
- Last test: v3.8.1

**Screen reader provides clear description of links.**
When you navigate to the in-page navigation with a screen reader, link titles are read aloud and match the text seen on screen.

- WCAG A
- 2.4.4 Link purpose (in context)
- USWDS test status: **Passed**
- Last test: v3.8.1

**Link text provides direct location description.**
You can read the text of any link in the in-page navigation to understand where the link will take you.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AAA
- 2.4.9 Link Purpose (link only)
- USWDS test status: **Conditional**
- Last test: v3.8.1

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-10-16 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2863 |
