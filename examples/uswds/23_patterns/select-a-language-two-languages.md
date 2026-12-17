---
title: Two languages
type: source-ref
status: active
domain: patterns
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/patterns/select-a-language/two-languages/
source_format: html
license: CC0-1.0
tags:
- uswds
- patterns
---

# Two languages

> [USWDS original](https://designsystem.digital.gov/patterns/select-a-language/two-languages/) · Patterns · Text extract from 2026-12-17

This pattern helps users, especially those with limited English proficiency, select their preferred language when visiting a website in two languages, like English and Spanish.

## About this pattern

### What problem does this solve?

Inconsistent placement and language selection interface components can be a barrier to users with limited English-language skills, preventing them from easily finding and accessing content in another language.

### When to use this pattern

Use this pattern when the content is available in two languages.

### When to consider something else

- When content is available in three or more languages, see the [[23_patterns/select-a-language-three-or-more-languages|Select from three or more languages]] pattern.
- When only selected multilingual content is available in some languages, see the [[23_patterns/select-a-language-selected-content|Selected content available]] pattern.

### What’s the solution?

Place the language selector button at the top of the screen above site navigation to allow the user to toggle between two languages. Place the toggle on the top right of the page for left-to-right-languages and on the top left of the page for right-to-left languages, if possible.

## Guidance

### What to do

- Place the language menu button in the upper corner of the screen for consistency. If possible, flip the arrangement of the header for right-to-left languages. The language button should be positioned at the top right of the page for left-to-right languages and on the top left for right-to-left languages.
- Make the language access button a single, independent element.
- Include the language toggle in the header so that it remains visible and in the same position as the user scrolls up and down a webpage if the website has a “sticky” or “fixed” header.
- Take users to an equivalent page that includes the same or similar content.
- Capitalize the name of each language (for example, English, Español).
- Strongly consider labeling the name in the common, native language like Español (Spanish) or 简体字 (Chinese - Simplified).

### What not to do

- Do not create a dead end for users by taking them to a page with little or no meaningful content.
- Strongly consider whether including icons or graphics on the language selection button offers communication value, as these may represent different concepts to different cultures.
- Do not use flags or country codes to indicate languages. Flags do not map to languages; Arabic, for example, is spoken in many countries. The country code `ES` may not be universally understood to indicate Spanish.
- Avoid auto-redirecting language based on detecting location or browser settings. This can be confusing and disorienting.
- Do not combine this element with other navigation items.

### Usability guidance

- **Ensure there’s enough color contrast** between the button, the text inside the button, and the site background to ensure readability.

### Accessibility

- **Customization.** As you customize, make sure you follow [[21_components/button|accessibility guidelines for buttons]].
- If the text will be visually presented as a button but coded as a link, it is recommended to **add ARIA role=”button”** so that screen readers announce it as a button. Additionally, JavaScript will also need to be added so that keyboard users can activate the button using both the Enter and Spacebar keys. See Understanding Success Criterion 4.1.2 - Understanding WCAG 2.0 for more information.
- **Use the HTML `lang` attributes** to set the language of the page (`<html lang='en'>`, for example). See H57: Using the language attribute on the HTML element for more information.
- Consider including a **prominent in-page notice or link** in addition to the link in the header, in order to increase visibility for the user.

## See pattern in use

- USA.gov

## Related components, patterns, and templates

- [[21_components/button|Button]] component
- [[21_components/header|Header]] component
- [[21_components/language-selector|Language selector]] component
- [[23_patterns/select-a-language-selected-content|Find selected multilingual content]] pattern
- [[23_patterns/select-a-language-three-or-more-languages|Select from three or more languages]] pattern

## Disclaimer

Links to nongovernment sources are made for educational or source citation purposes only, and do not represent an endorsement of the organizations by the General Services Administration. The General Services Administration does not assume any responsibility for the content, operation, or policies of other entities’ websites.

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-04-11 | N/A | - Guidance | No | **Fixed broken component preview links.** More information: uswds-site#2566 |
| 2022-11-14 | 3.3.0 | - Guidance | No | **Pattern published.** |
