---
title: Banner accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/banner/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Banner accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/banner/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS banner component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Banner accessibility status

The USWDS team did 14 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 14 | 12 | 0 | 2 | 0 |

Overview of recent accessibility test results:

- **Passed:** 12
- **Passed with exceptions:** 0
- **Conditional:** 2
- **Failed:** 0

## Test the banner in your project

USWDS tests components in isolation.
You need to test the banner component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Banner accessibility checklist

### General tests

**Color is not the only method used to convey meaning in the banner.**
When viewing the banner, you never have to rely on color alone to understand meaning.

- WCAG A
- 1.4.1 Use of color
- USWDS test status: **Passed**
- Last test: v3.8.0

**Text meets color contrast requirements.**
When you open the banner and use ANDI or another color contrast analyzer to look at the hex numbers,
the contrast between the banner text and background color is at least 4.5:1.

- WCAG AA
- 1.4.3 Contrast (Minimum)
- USWDS test status: **Passed**
- Last test: v3.8.0

**Icons meet color contrast requirements.**
When you open the banner and use ANDI or another color contrast analyzer to look at the hex numbers,
contrast between the icons and the background is at least 3:1.

- WCAG AA
- 1.4.11 Non-text contrast
- USWDS test status: **Passed**
- Last test: v3.8.0

**Banner appears consistently.**
The banner appears in the same location on every page of your government website.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 3.2.4 Consistent identification
- USWDS test status: **Conditional**
- Last test: v3.8.0

### Zoom magnification tests

USWDS performed these tests to check banner accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the banner component is used.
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

**Text remains visible when screen is magnified.**
When you zoom in to 200%,
all text remains visible and the button text retains functionality.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.8.0

**Banner content is visible and functional when screen is magnified.**
When you zoom in to 400%,
banner content adjusts to fit the width of the screen without losing functionality.

- WCAG AA
- 1.4.10 Reflow
- USWDS test status: **Passed**
- Last test: v3.8.0

### Keyboard navigation tests

USWDS performed these tests to check banner accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the banner component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the banner.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Banner can be accessed, opened, and closed with only a keyboard.**
When you navigate your site with a keyboard,
you can access the banner by using `tab` to move forward or `shift` + `tab` to move backwards.
You can use the `enter` and `spacebar` keys to open and close the banner.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.8.0

**Banner does not trap keyboard focus.**
When you navigate with a keyboard, you can easily move into and out of the banner,
regardless of whether the banner is open or closed.
When you navigate out of an open banner using your keyboard, it doesn’t automatically close.

- WCAG A
- 2.1.2 No keyboard trap
- USWDS test status: **Passed**
- Last test: v3.8.0

**The banner button is the first interactive object after the “skip navigation” link.**
When you navigate your site with a keyboard and bypass the “skip navigation” link,
the “Here’s how you know” banner button is the first focusable item on the page.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- 2.4.3 Focus order
- USWDS test status: **Conditional**
- Last test: v3.8.0

**Focus indicator is clearly visible on banner.**
When you use a keyboard to tab into the banner,
the “Here’s how you know” button has a visible outline or other clear indication of focus.
On a mobile device, this focus indicator should surround the entire banner element.

- WCAG AA
- 2.4.7 Focus visible
- USWDS test status: **Passed**
- Last test: v3.8.0

### Screen reader tests

USWDS performed these tests to check banner accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the banner component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces button.**
When you use a screen reader and access the banner,
the screen reader uses the word “button” to announce the “Here’s how you know” button.

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen reader announces collapsed and expanded states.**
When you first access the “Here’s how you know” button while using a screen reader,
the screen reader announces that it is “collapsed.”
When activated, the screen reader announces “expanded.”

- WCAG A
- 4.1.2 Name, role, value
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen reader does not announce decorative icons.**
When you open the banner with a screen reader,
you don’t hear any information about the flag, blue government building, or green circled lock icon.
When you view the alt text for the flag, blue government building, and green circled lock icon,
you see that the alt tag has an empty value.

- WCAG A
- 1.1.1 Non-text content
- USWDS test status: **Passed**
- Last test: v3.8.0

**Screen reader announces the lock icon inside the parentheses.**
When you open the banner with a screen reader,
the screen reader uses the words “lock icon” to announce the lock icon inside the parentheses.

- WCAG A
- 1.1.1 Non-text content
- USWDS test status: **Passed**
- Last test: v3.8.0

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-06-07 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2687 |
