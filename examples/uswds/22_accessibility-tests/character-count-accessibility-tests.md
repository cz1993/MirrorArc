---
title: Character count accessibility tests
type: source-ref
status: active
domain: accessibility-tests
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/character-count/accessibility-tests/
source_format: html
license: CC0-1.0
tags:
- uswds
- accessibility-tests
---

# Character count accessibility tests

> [USWDS original](https://designsystem.digital.gov/components/character-count/accessibility-tests/) · Accessibility tests · Text extract from 2026-12-17

Any USWDS character count component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Character count accessibility status

The USWDS team did 9 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 9 | 7 | 1 | 1 | 0 |

Overview of recent accessibility test results:

- **Passed:** 7
- **Passed with exceptions:** 1
- **Conditional:** 1
- **Failed:** 0

## Test the character count in your project

USWDS tests components in isolation.
You need to test the character count component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Character count accessibility checklist

### General tests

**Visible instructions explain the field’s input requirements.**
The text field has a visible label above it to indicate its purpose.
For example, “Enter your full name.”

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- 1.3.5 Identify input purpose
- USWDS test status: **Conditional**
- Last test: v3.7.1

**Users can see information about the number of characters remaining.**
Clear, readable information about character count appears below the text field.

- WCAG A
- 3.3.2 Labels or instructions
- USWDS test status: **Passed**
- Last test: v3.7.1

### Zoom magnification tests

USWDS performed these tests to check character count accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the character count component is used.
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

**Content remains visible and functional when screen is magnified.**
When you zoom in to 200%,
text stays in position inside the text field, and the character count keeps its position below the text field.

- WCAG AA
- 1.4.4 Resize text
- USWDS test status: **Passed**
- Last test: v3.7.1

**Formatting remains when screen is magnified.**
When you zoom in to 200%,
the character count keeps its formatting, and sufficient space remains between the character count and the text field above it.

- WCAG AA
- 1.4.12 Text spacing
- USWDS test status: **Passed**
- Last test: v3.7.1

### Keyboard navigation tests

USWDS performed these tests to check character count accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the character count component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the character count.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, use this resource from WebAIM.

**Field can be accessed with keyboard navigation.**
Using only a keyboard, you are able to tab into and out of the test input field associated with the character count.

- WCAG A
- 2.1.1 Keyboard
- USWDS test status: **Passed**
- Last test: v3.7.1

### Screen reader tests

USWDS performed these tests to check character count accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

####

1. Navigate to a page on your website where the character count component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. VoiceOver for Mac: Getting started guide
2. Narrator for Windows: Complete guide to Narrator

**Screen reader announces remaining character count.**
When you use a screen reader and tab to the text field,
you hear accurate information about how many characters remain for the user to enter.

- WCAG A
- 1.3.1 Info and relationships
- USWDS test status: **Passed**
- Last test: v3.7.1

**Screen reader announces field label and character count.**
When you tab into the text field with a screen reader,
it announces the purpose of the field and the presence of a character count.
For example, “This is a text input with a character count.”

- WCAG AA
- 2.4.6 Headings and labels
- USWDS test status: **Passed**
- Last test: v3.7.1

**Screen reader announces violations of character limit.**
After you enter one too many characters, the screen reader announces that you have exceeded the character limit.

- WCAG A
- 3.3.1 Error identification
- USWDS test status: **Passed**
- Last test: v3.7.1

**Users receive feedback about character count errors.**
After you enter too many characters, the screen reader states how many characters over the limit you’ve gone.
Red letters under the text field also show the how many characters over the limit you have entered.
Feedback about how many characters need to be removed can be heard and seen.

**The character count component may not pass all elements of this test.**

The character count informs screen reader users of how many characters over the limit they have entered,
but it does not explicitly tell them the character limit they need to stay under.

We have logged this issue and are prioritizing it.
Learn
more about this issue on GitHub.

- WCAG AA
- 3.3.3 Error suggestion
- USWDS test status: **Passed with exceptions**
- Last test: v3.7.1

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-05-15 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2607 |
