---
title: Side navigation accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/side-navigation/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Side navigation accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/side-navigation/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS side navigation component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Side navigation accessibility status

The USWDS team did 10 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 10 | 5 | 0 | 5 | 0 |

Overview of recent accessibility test results:

- **Passed:** 5
- **Passed with exceptions:** 0
- **Conditional:** 5
- **Failed:** 0

## Test the side navigation in your project

USWDS tests components in isolation.
You need to test the side navigation component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Side navigation accessibility checklist

### General tests

**Side navigation appears in the same location and order on every page of the website.**
When you navigate to different pages on the website, the side navigation is always in the same order and in the same place.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 3.2.3 Consistent navigation
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Side navigation clearly indicates location on the website.**
When viewing side navigation content, the links have distinct styling that give clear visual indication of where you are in the site. There are also other visual elements to further indicate where you are in relation to the navigation tree.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AAA
- 2.4.8 Location
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Side navigation link text and background meet color contrast requirements.**
When you use a color contrast checker to view the side navigation, contrast between the text and background colors is at least 4.5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.2

**Color is not the only method used to convey side navigation link states.**
When viewing the side navigation links, you can read text to understand what page you are on. There may also be underlining missing to indicate you are on the current page.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.8.2

### Keyboard navigation tests

USWDS performed these tests to check side navigation accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the side navigation component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the side navigation.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Keyboard can access all links in the side navigation.**
When you navigate through the side navigation with a keyboard, you can interact with every link inside it.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.2

**Side navigation does not trap keyboard focus.**
When you navigate through side navigation links with a keyboard, you can easily move into and out to get to other content.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Focus indicator is clearly visible in side navigation.**
When you use a keyboard to navigate through the side navigation, there will be a visible outline or other clear indication where the focus is.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.2

### Screen reader tests

USWDS performed these tests to check side navigation accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the side navigation component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces side navigation region and items.**
When using a screen reader to access the side navigation, you hear “side navigation” or “section navigation” and the list of items in the navigation.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.2

**Screen reader provides direct description of links.**
When you navigate to the side navigation with a screen reader, link titles are read aloud, and match the text seen on screen.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 2.4.4 Link purpose (in context)
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Side navigation link titles and states of links are announced.**
When using a screen reader and you tab through the side navigation, you hear link titles and if they have been visited or not. You will also be able to tell if a link is a parent or sub-menu link and how many links are present.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Conditional**
- Last test: v3.8.2

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-10-16 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2864 |
