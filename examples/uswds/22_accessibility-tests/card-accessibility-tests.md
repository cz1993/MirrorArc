---
title: Card accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/card/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Card accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/card/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS card component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Card accessibility status

The USWDS team did 14 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 14 | 9 | 0 | 5 | 0 |

Overview of recent accessibility test results:

- **Passed:** 9
- **Passed with exceptions:** 0
- **Conditional:** 5
- **Failed:** 0

## Test the card in your project

USWDS tests components in isolation.
You need to test the card component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Card accessibility checklist

### General tests

**Color is not the only method used to convey meaning.**
When you view the elements in a card,
you can see and read text, and do not have to rely on color alone for meaning.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Card content meets color contrast requirements.**
When you look at a card and use a color contrast analyzer,
contrast between the text and background color is at least 4:5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.2

**Links provide direct location description.**
You can read the text of any link in a card to understand where the link will take you.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 2.4.4 Link purpose (in context)
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Headings are clear and descriptive.**
When you view a card, the heading is clear and concise.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Touch target size for all clickable elements meets height and width requirements.**
When you use the browser inspect tool,
the size and spacing of the touch target are at least 24px wide and 24px tall.

- WCAG AA
- 2.5.8 Target Size (WCAG 2.2)
- USWDS test status: **Passed**
- Last test: v3.8.2

### Zoom magnification tests

USWDS performed these tests to check card accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the card component is used.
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

**Using zoom does not obstruct the card elements.**
When you zoom in at 400%, you can see the card content and scroll up and down.
It does not overlap with other page content and there is no loss of information.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.8.2

### Keyboard navigation tests

USWDS performed these tests to check card accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the card component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the card.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Content is accessible through keyboard alone.**
When you use only a keyboard, all links and buttons in the card are accessible.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.2

**Keyboard actions will not trap focus.**
When you use a keyboard, you can tab into and out of each card,
and you can easily move in and out of content.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.8.2

**Focus follows a logical content order.**
When you navigate through the card with a keyboard,
the focus follows a logical order in relation to other card content.

- WCAG A
- 2.4.3 Focus order
- USWDS test status: **Passed**
- Last test: v3.8.2

**Focus indicator is clearly visible around card interactive elements.**
When you use a keyboard to tab into the card’s interactive elements,
there is a visible outline or other clear indication of focus.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.2

### Screen reader tests

USWDS performed these tests to check card accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the card component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces groups of cards as an unordered list.**
When you use a screen reader to navigate through a card component,
you hear each card in a group announced as a list item.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Conditional**
- Last test: v3.8.2

**Screen reader announces card content.**
When you use a screen reader to navigate through a card component,
you hear the hierarchy of headings and interactive elements as they are presented on the page.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Conditional**
- Last test: v3.8.1

**Card content is announced in the same order it appears on the page.**
When you navigate through card content with a screen reader,
the announced content matches the visual presentation.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Passed**
- Last test: v3.8.2

**Screen reader announces roles and states of links.**
When you use a screen reader and tab through the card’s interactive elements,
you hear each element’s role announced.
If there are links, you will hear if the link has been visited or not.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Passed**
- Last test: v3.8.2

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-02-14 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3101 |
