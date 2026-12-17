---
title: Breadcrumb accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/breadcrumb/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Breadcrumb accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/breadcrumb/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS breadcrumb should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Breadcrumb accessibility status

The USWDS team did 14 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 14 | 11 | 0 | 3 | 0 |

Overview of recent accessibility test results:

- **Passed:** 11
- **Passed with exceptions:** 0
- **Conditional:** 3
- **Failed:** 0

## Test the breadcrumb in your project

USWDS tests components in isolation.
You need to test the breadcrumb component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Breadcrumb accessibility checklist

### General tests

**Breadcrumb text and background meet color contrast requirements.**
When you use a color contrast checker to view the breadcrumb navigation,
contrast between the text and background colors is at least 4.5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.2

**Breadcrumb separators (arrows) meet color contrast requirements.**
When you use a color contrast checker to view the breadcrumb navigation,
contrast between the separators (arrows) and background colors is at least 3:1.

- WCAG AA
- 1.4.11 Non-text contrast
- USWDS test status: **Passed**
- Last test: v3.8.2

**Breadcrumb links appear in the same location and order on every page of the website.**
When you navigate to different pages on the website, the breadcrumb links are
always in the same order and in the same place.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 3.2.3 Consistent navigation
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Breadcrumb links provide location within a set of pages.**
When navigating through different pages,
the breadcrumb provides clarity on your location on the site.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AAA
- 2.4.8 Location
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Color is not the only method used to convey the breadcrumb link states.**
When navigating through the breadcrumb links, you can read text to understand what page you are on.
There may also be underlining missing to indicate you are on the current page.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.8.2

### Zoom magnification tests

USWDS performed these tests to check breadcrumb accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the breadcrumb component is used.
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

**Breadcrumb text and links are visible and functional when screen is magnified.**
When you zoom in to 200%, breadcrumb link text is still readable and legible and properly sized.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.8.2

**Breadcrumb text and links can wrap when magnified more than 200%.**
When you zoom in to 400%, longer breadcrumb link text may wrap,
but is still readable and legible and properly sized.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Conditional**
- Last test: v3.8.2

### Keyboard navigation tests

USWDS performed these tests to check breadcrumb accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the breadcrumb component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the breadcrumb.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Keyboard can access all links in the breadcrumb.**
When you navigate through the breadcrumb navigation with a keyboard,
you can interact with every link inside it.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.2

**Focus follows logical content order.**
When you tab through the breadcrumb with a keyboard, the focus on the links stays in logical
order in relation to the other links in the breadcrumb.

- WCAG A
- 2.4.3 Focus order
- USWDS test status: **Passed**
- Last test: v3.8.2

**Focus indicator is clearly visible in breadcrumb.**
When you use a keyboard to tab into the breadcrumb, the links have a visible underline,
bold style or other clear indication that links are interactive.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.2

### Screen reader tests

USWDS performed these tests to check breadcrumb accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the breadcrumb component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces breadcrumb navigation region and items.**
When using a screen reader to access the breadcrumb navigation,
you hear “breadcrumb navigation” and the list of items in the navigation.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.8.2

**Screen reader announces breadcrumb navigation in hierarchical order.**
When you use a screen reader and reach the breadcrumb navigation,
items will be announced in the order that reflects order of the pages on the site.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Passed**
- Last test: v3.8.2

**Screen reader announces breadcrumb link titles and state of each link.**
When using a screen reader and you tab through the breadcrumb links, you hear link title and if it has been visited or not.
You will also hear “current” for the final breadcrumb item.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Passed**
- Last test: v3.8.2

**Screen reader provides direct description of links.**
When you navigate to the breadcrumb with a screen reader,
link titles are read aloud, and match the text seen on screen.

- WCAG A
- 2.4.4 Link purpose (in context)
- USWDS test status: **Passed**
- Last test: v3.8.2

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-10-16 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2853 |
