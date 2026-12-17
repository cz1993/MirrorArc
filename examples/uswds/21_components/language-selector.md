---
title: Language selector
type: source-ref
status: active
domain: components
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/language-selector/
source_format: html
license: CC0-1.0
tags:
- uswds
- components
---

# Language selector

> [USWDS original](https://designsystem.digital.gov/components/language-selector/) · Components · Text extract from 2026-12-17

The consistent placement, interface, and behavior of the language selection component allows users to easily find and access content in the language the user is most comfortable in.

Passed WCAG 2.1 AA

## Language selector pattern guidance

For more specific guidance about language selection design patterns, see the [[23_patterns/select-a-language|Select a language]] pattern family. This pattern family includes several language selection patterns that use this component:

- [[23_patterns/select-a-language-two-languages|Select between two languages]]
- [[23_patterns/select-a-language-three-or-more-languages|Select from three or more languages]]
- [[23_patterns/select-a-language-selected-content|Find selected content in other languages]]

## Language selector with two languages

Allow users to select their preferred language when visiting a website in two languages.

### Guidance

#### When to use the language selector with two languages component

- **Two languages are available.** Help users find information in their preferred language when equivalent translated content is available in two languages.

#### When to consider something else

- **Limited translated content is available.** Consider using something else if the entirety of your content is not translated to a second language.

#### Accessibility guidance

- **There should be enough color contrast between the button, the text inside the button, and the background to ensure readability.**
- **The language of each page should be identified using the HTML lang attribute** (`<html lang="en">`, for example). Please see H57: Using the language attribute on the HTML element.

### Package

- **Package usage:** `@forward "usa-language-selector";`

## Language selector with three or more languages

Give users the ability to select their preferred language when visiting a website available in three or more languages.

### Guidance

#### When to use the language selector with three or more languages component

- **Content is available in three or more languages.** Use this component if your site offers equivalent content in three or more languages.

#### When to consider something else

- **Incomplete content translations.** If your site includes content in three or more languages but the majority of content is not available in each language.

#### Accessibility guidance

- **There should be enough color contrast between the button, the text inside the button, and the background to ensure readability.**
- **The language of each page should be identified using the HTML lang attribute (`<html lang="en">`, for example).** Please see H57: Using the language attribute on the HTML element.
- **All logically related items/links must be presented as an HTML unordered list.** Please see H48: Using ol, ul and dl for lists or groups of links.
- **Language links should contain a span element with the lang attribute.** Every language link in the language selector dropdown that is different from content of the current page, should be defined using the lang attribute on a `<span>` tag wrapping the relevant text (e.g., `<span lang="es">Hola</span> means Hello.`). Please see H58: Using language attributes to identify changes in the human language.

#### Using the language selector with three or more languages component

- **The language button uses the `.usa-button` class** and can be customized using the many available [[21_components/button|button variants]].
- **For the in-header example**, the language button uses the `usa-button--small` variant to match the size of the search button.
- **The language selector dropdown utilizes the [[21_components/accordion|accordion component]]** which is also a dependency in the [[21_components/header|header component]] and is used by the navigation dropdowns in all example headers.
- **Customize the language button as needed for your implementation.**

### Package

- **Package usage:** `@forward "usa-language-selector";`

## Language selector unstyled

Use the unstyled version of the language button if your implementation calls for a link, or must be placed in a secondary navigation section with other links.

### Guidance

#### When to use the language selector unstyled component

- **Limited space.** The unstyled version of the language button is good solution if you have limited space in your area of placement.
- **Secondary navigation.** You may also use it in a secondary or maintenance navigation section as long as the navigation remains visible on desktop and mobile.

#### When to consider something else

- **Button groupings.** Consider using a styled language button if your area of placement contains other buttons.

#### Accessibility guidance

- **There should be enough color contrast between the text of the link and the background to ensure readability.**
- **Provide a visual element that shows when the text is a link.** For example, permanently underline text or when hovering.
- **The language of each page should be identified using the HTML lang attribute (`<html lang="en">`, for example).** Please see H57: Using the language attribute on the HTML element.
- **All logically related items/links must be presented as an HTML unordered list.** Please see H48: Using ol, ul and dl for lists or groups of links.
- **Language links should contain a span element with the lang attribute.** Every language link in the language selector dropdown, that is different from content of the current page, should be defined using the lang attribute on a `<span>` tag wrapping the relevant text (e.g., `<span lang="es">Hola</span> means Hello.`). Please see H58: Using language attributes to identify changes in the human language.

#### Using the language selector unstyled component

- **The unstyled language button utilizes the [[21_components/button|unstyled button class]] and is easy to implement or customize further.**

### Package

- **Package usage:** `@forward "usa-language-selector";`

## Accessibility test status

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

Learn more on the [[22_accessibility-tests/language-selector-accessibility-tests|language selector accessibility tests page]].

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2026-08-18 | 3.14.0 | - JavaScript | No | **Fixed an error when the Escape key was pressed to close the language selector.** Removed a stale function call that caused the component to throw an error. The component now uses the standard dropdown close path. More information: uswds#6713 |
| 2025-03-26 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#3150 |
| 2023-11-20 | N/A | - Guidance | No | **Removed the note about using links styled as buttons in the two languages variant.** More information: uswds-site#2162 |
| 2022-11-14 | 3.3.0 | - Guidance | No | **Component released.** More information: uswds#4937 |
