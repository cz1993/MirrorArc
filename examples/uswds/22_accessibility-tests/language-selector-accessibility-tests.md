---
title: Language selector accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/language-selector/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Language selector accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/language-selector/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS language selector component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Language selector accessibility status

The USWDS team did 12 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 12 | 10 | 2 | 0 | 0 |

Overview of recent accessibility test results:

- **Passed:** 10
- **Passed with exceptions:** 2
- **Conditional:** 0
- **Failed:** 0

## Test the language selector in your project

USWDS tests components in isolation.
You need to test the language selector component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Language selector accessibility checklist

### General tests

**Color alone is not used to convey information.**
When viewing the language selector, you do not have to rely on color alone to understand information.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.11.0

**Language selector meets color contrast requirements.**
When you view the language selector on a page and use ANDI or color contrast analyzer to look at the hex colors, contrast between the button background and text is at least 4.5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.11.0

**The purpose of the language selector is clear.**
The button (toggle) or the link in the language dropdown for the language selector clearly indicates that the language of the page will change upon selection.

**The language selector component may not pass all elements of this test.**

The language selector may be confusing to some users.

We have logged this issue and are prioritizing it.
Learn
more about this issue on GitHub.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Passed with exceptions**
- Last test: v3.11.0

### Zoom magnification tests

USWDS performed these tests to check language selector accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the language selector component is used.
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

**Using zoom does not obstruct the language selector.**
When you zoom to 400%, you can see the language selector button and (if applicable) dropdown options. It does not overlap with other content and no scrolling is needed to see the dropdown has opened.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.11.0

### Keyboard navigation tests

USWDS performed these tests to check language selector accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the language selector component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the language selector.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Content doesn’t change until the user takes an action to change it.**
When using a screen reader to navigate to the language selector, if you don’t take a prompted action, the content stays the same.

**The language selector component may not pass all elements of this test.**

Users may not expect the language of the page to change.

We have logged this issue and are prioritizing it.
Learn
more about this issue on GitHub.

- WCAG A
- 3.2.2 On Input
- USWDS test status: **Passed with exceptions**
- Last test: v3.11.0

**All features of the language selector are keyboard operable.**
When using a keyboard, you are able to tab into the language selector, arrow down to select an option, and hit enter to select.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.11.0

**Language selector does not trap keyboard focus.**
When you select elements in the language selector dropdown list with a keyboard, you can easily move in and out to get to other content.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.11.0

**Focus indicators are clearly visible.**
When you use a keyboard to tab into the language selector, the button and dropdown list have a visible outline or other clear indication of focus.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.11.0

### Screen reader tests

USWDS performed these tests to check language selector accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the language selector component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces elements to match visual order on screen.**
When you use a screen reader to tab into the language selector, elements are announced in the same order that they appear on the page.

- WCAG A
- 1.3.2 Meaningful sequence
- USWDS test status: **Passed**
- Last test: v3.11.0

**Screen reader announces label, role, and value for the language selector.**
When using a screen reader with a language selector, you hear the label of the button, the role and the state. For example, the label is announced as “Languages”, the value is announced as “collapsed” or “expanded”. When tabbing into the language options the number of options in the list is verbalized. For example, “List, with eight items”.

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Passed**
- Last test: v3.11.0

**Screen reader announces text, label or supportive text.**
When interacting with the language selector with a screen reader, you hear the button label and link names for each language.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.11.0

**Assistive technology can identify the languages used in the language selector.**
When using a screen reader to access the language selector, the screen reader is able to determine which language is being announced (example: Español, Arabic). The language is also declared in the code. For example “span lang=”ar” xml:lang=”ar””

- WCAG AA
- 3.1.2 Language of Parts
- USWDS test status: **Passed**
- Last test: v3.11.0

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-03-26 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3150 |
