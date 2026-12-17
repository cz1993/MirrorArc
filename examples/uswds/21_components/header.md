---
title: Header
type: source-ref
status: active
domain: components
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/components/header/
source_format: html
license: CC0-1.0
tags:
- uswds
- components
---

# Header

> [USWDS original](https://designsystem.digital.gov/components/header/) · Components · Text extract from 2026-12-17

A header helps users identify where they are and provides a quick, organized way to reach the main sections of a website.

Passed WCAG 2.1 AA

## When to use a header component

- **Most websites require header navigation.** Most websites
  require some form of navigation to help users find the information they
  need. While a horizontal navigation bar is just one option for navigation
  design, it is one of the most visible and familiar ways of helping users
  navigate a site.

## Header usability

- **List all important website sections as links in the horizontal
  navigation.**
- **Dropdown menus help preview lower-level content.** For large
  websites, use dropdown menus to help users preview lower-level content. If
  lower-level sections are closely related and users will need to quickly jump
  between them, consider using a side navigation instead of — or in addition
  to — a dropdown.
- **Use short, clear link labels.** Don’t use jargon or
  unfamiliar terms.
- **Left-justify.** Left-justified link labels are more easily
  scannable.
- **Present links in priority order.** Higher-demand links should
  appear farther to the left, and lower-demand links should appear farther to
  the right.
- **Avoid org-structure navigation.** Don’t model your navigation
  after your agency’s org structure. Instead, structure it according to the
  tasks and information your users most frequently need to access.
- **Highlight the current section.** Show users where they are
  within the site by highlighting the current section.
- **Always research your navigation.** Conduct research with your
  users, and base decisions about your site’s information architecture and
  navigation structure on your findings. Continue researching to confirm that
  updates meet your users’ needs.

## Header accessibility

Test the header component in your own project.

USWDS tested the header component for accessibility. You should test your implementation, too.

[[22_accessibility-tests/header-accessibility-tests|Use header accessibility tests]]

- **Add a skip navigation link before the header.** Include skip navigation links to allow those using
  screen readers to bypass long navigation lists. Make sure you include an `id` at the beginning of your
  main content and that it matches the skip navigation link. Find more information on skip navigation links at WebAIM.
- **Ensure your horizontal navigation is keyboard compatible.** Test to make sure
  users can use `Tab` to navigate and `Space` (or `Enter`) to open pages.
- **Include tab focus for all top-level navigation navigation items.** This feature will
  allow keyboard-reliant users to easily navigate interactive items.
- **Avoid using hover to expand dropdown lists.** Hover is difficult for some
  users and won't work on touch screens. Dropdowns should expand on click or
  with keyboard navigation.
- **Add context by labelling your nav element.** If your page has more than one
  `nav` element, use the `aria-label` attribute to help assistive technology users understand the purpose of the navigation.
- **Use list elements for your navigation links.** This helps screen reader users
  navigate header content.
- **Add alt text to your logo image.** If you’re using a logo that’s an image rather than text, make sure
  you include alternative text for screen readers.
- **Don't use an H1 for your logo.** If you’re using a logo that’s text, use an `em`, not an
  `h1`, unless it’s the homepage. Find more information here:
  http://csswizardry.com/2010/10/your-logo-is-an-image-not-a-h1/.

## Further reading

- Menu design resource from Nielsen Norman
- Tree Testing resource from UserTesting.com

## Implementation

### Header settings

| Variable | Description |
| --- | --- |
| `$theme-header-font-family` | Font family of the header. |
| `$theme-header-logo-text-width` | Width of the logo text area at desktop width as a percentage of the total header width. |
| `$theme-header-max-width` | Maximum width of the header. |
| `$theme-header-min-width` | Breakpoint at which the non-mobile header is shown. |

### Header variants

| Variant | Description |
| --- | --- |
| `.usa-header--basic` | Display a simple header. |
| `.usa-header--megamenu` | Display a megamenu. |
| `.usa-header--extended` | Display an extended header. |

**Note:** We recommend loading `uswds-init.js` when using banner, header, or modal components to assist in preventing flashes of unstyled content (FOUC) as well as cumulative layout shift (CLS). This small JavaScript file (less than 1 KB minified) helps the browser know if the USWDS JavaScript library is loading properly.


To add `uswds-init` to your site, simply copy `uswds-init.js` into your site assets from either the `uswds-core/src/js` package or the `dist/js` directory in the [downloadable package](https://designsystem.digital.gov/download/). Then, reference the file in the `<head>` of your HTML files. Alternatively, you can inline its contents directly into a `<script>` tag in your HTML files.

## Basic header

Orient users to a simple site.

### Guidance

#### About

- Use the basic header if you have few enough sections in your main navigation to fit comfortably next to your logo; this decision will depend on the length of your text and whether you include a search bar. You can customize the header (depending on your site structure) and use it with:
  - A text or image logo
  - With or without dropdown menus
  - With or without a search bar
  - With or without call-to-action buttons in place of the search bar

#### When to use the basic header

- **Limited sections.** The basic header is great if you have a modest number of sections in your main navigation.
- **Shallow hierarchy.** You may also use it if each main section listed in the horizontal navigation has six or fewer subsections that you’d like to include in a dropdown menu.

#### When to consider something else

- **Many sections or deep hierarchy.** Consider using the extended header if you have more sections in your horizontal navigation than will fit comfortably next to your logo or if you have complex sections that require the use of a megamenu.

### Package

- **Package usage:** `@forward "usa-header";`
- **Dependencies:** `uswds-fonts`,
  `uswds-helpers`,
  `usa-skipnav`,
  `usa-search`,
  `usa-button`,
  `usa-nav`,
  `usa-accordion`

## Basic header with megamenu

Orient users to a site with deeper hierarchical needs.

### Guidance

#### About

The basic header with a megamenu is similar in design to the basic header component. The megamenu allows for the inclusion of more links in dropdown menus. You can customize this header (depending on your site structure) and use it with:

- A text or image logo
- With or without a search bar
- With or without call-to-action buttons in place of the search bar

#### When to use the basic header with megamenu

- **Deep hierarchy.** Use the basic header with a megamenu if you’d like to include more than six links in any of your dropdown menus and if you have few enough main sections to allow your horizontal navigation to fit comfortably in the basic header.

#### When to consider something else

- **Not enough content to warrant a megamenu.** Consider using a basic dropdown, rather than a megamenu, unless you need to link to a large number of sub-pages.

### Package

- **Package usage:** `@forward "usa-header";`
- **Dependencies:** `uswds-fonts`,
  `uswds-helpers`,
  `usa-skipnav`,
  `usa-search`,
  `usa-button`,
  `usa-nav`,
  `usa-accordion`

## Extended header

Orient users to a site with lots of sections.

### Guidance

#### About

An extended header allows for the inclusion of more sections in a horizontal navigation. You can customize the header (depending on your site structure) and use it:

- With a text or image logo
- With or without dropdown menus
- With or without the expandable search bar
- With or without call-to-action buttons in place of the secondary links featured in your horizontal navigation

#### When to use the extended header

- **Lots of sections.** Use the extended header if you have too many sections in your horizontal navigation to fit comfortably in the basic header format.
- **Secondary links or specific calls to action.** Use the extended header if you’d like to include secondary links or specific calls to action in addition to the main content navigation — for example `Log in` and `Sign up` links.

#### When to consider something else

- **Simple site needs.** Consider using the basic header if you have less information — the basic header takes up less space.

### Package

- **Package usage:** `@forward "usa-header";`
- **Dependencies:** `uswds-fonts`,
  `uswds-helpers`,
  `usa-skipnav`,
  `usa-search`,
  `usa-button`,
  `usa-nav`,
  `usa-accordion`

## Extended header with megamenu

Orient users to a site with lots of sections and deeper hierarchical needs.

### Guidance

#### About

Like an extended header, an extended header with a megamenu allows for the inclusion of more sections in your horizontal navigation; it also allows you to include more links in your dropdowns. You can customize the header (depending on your site structure) and use it:

- With a text or image logo
- With or without the expandable search bar
- With or without call-to-action buttons in place of the secondary links in the horizontal navigation

#### When to use the extended header with megamenu

- **Lots of sections.** Use an extended header with a mega menu if you have too many sections in your horizontal navigation to fit comfortably in the basic header format.
- **Secondary links or specific calls to action.** This type of header is also useful if you’d like to include secondary links or specific calls to action in addition to the main content navigation — for example `Log in` and `Sign up` links.
- **Deep hierarchy.** Use this type of header if you’d like to include more than six links in any of your dropdowns.

#### When to consider something else

- **Shallow hierarchy.** Consider using a basic dropdown, rather than a megamenu, unless you need to link to a very large number of sub-pages.

### Package

- **Package usage:** `@forward "usa-header";`
- **Dependencies:** `uswds-fonts`,
  `uswds-helpers`,
  `usa-skipnav`,
  `usa-search`,
  `usa-button`,
  `usa-nav`,
  `usa-accordion`

## Accessibility test status

The USWDS team did 26 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 26 | 19 | 1 | 6 | 0 |

Overview of recent accessibility test results:

- **Passed:** 19
- **Passed with exceptions:** 1
- **Conditional:** 6
- **Failed:** 0

Learn more on the [[22_accessibility-tests/header-accessibility-tests|header accessibility tests page]].

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-05-23 | 3.13.0 | - Accessibility - Styles | No | **Disabled nonessential header and navigation transitions when reduced motion is requested.** The transition utility respects the operating system’s reduced-motion preference. More information: uswds#6268 |
| 2024-10-04 | 3.9.0 | - Accessibility - Styles | Breaking | Breaking **Removed the CSS order property from mobile header navigation.** Now, the visual order of the component matches the tab order. This is marked as a breaking change, but you only need to change your project code if you want to keep the search bar at the top of the menu. More information: uswds#6037 |
| 2024-08-13 | N/A | - Guidance | No | **Added accessibility tests page.** More information: uswds-site#2761 |
| 2023-12-08 | 3.7.1 | - Styles | No | **Fixed a bug that caused long button text to overflow into its padding.** Now, button text breaks to multiple lines as expected and maintains vertical center alignment. More information: uswds#5655 |
| 2023-12-08 | 3.7.1 | - Styles | No | **Improved the vertical alignment of the expand icon.** The icon will now maintain vertical alignment when menu button text breaks to multiple lines. More information: uswds#5654 |
| 2023-12-08 | 3.7.1 | - Styles | No | **Fixed a bug that prevented `$theme-max-header-width` from accepting a value of “none”.** More information: uswds#5624 |
| 2023-12-08 | 3.7.1 | - Styles | No | **Fixed the horizontal alignment of header submenu elements.** Now, `usa-nav__submenu` elements should align with other header elements. More information: uswds#5649 |
| 2023-11-20 | N/A | - Guidance | No | **Removed the role, banner component, and HTTPS sections.** More information: uswds-site#2162 |
| 2023-09-29 | 3.6.1 | - JavaScript - Styles | No | **Fixed a Safari-only bug that caused the mobile menu to unexpectedly close at a narrow range of window widths.** More information: uswds#5443 |
| 2023-07-14 | N/A | - Guidance | No | **Added header variants table to guidance page.** More information: uswds-site#2139 |
| 2023-06-09 | 3.5.0 | - Guidance - Markup | No | **Fixed a bug that caused inaccurate megamenu template markup in the documentation.** The markup in megamenu code examples now accurately includes the `usa-megamenu` class. More information: uswds#5311 |
| 2023-06-09 | 3.5.0 | - Markup | No | **Removed the `id` attribute from the `usa-logo` element.** More information: uswds#5319 |
| 2023-03-13 | 3.4.1 | - Styles | Breaking | Breaking **Extended headers now respect the value passed to `$theme-header-logo-text-width`.** For extended headers, the default setting value is narrower than the previous hard-coded value, which can cause unexpected line breaks for `usa-logo__text`. More information: uswds#5008 |
| 2023-03-09 | 3.4.0 | - Accessibility - Styles | No | **Secondary nav is now read properly on screen readers.** The separator between nav elements is no longer read on screen readers. More information: uswds#4963 |
| 2023-03-09 | 3.4.0 | - Styles | No | **Allow full-page width for header.** You can now set a value of `"none"` for any `max-width` setting, including `$theme-header-max-width`. More information: uswds#5072 |
| 2022-08-05 | 3.1.0 | - JavaScript - Markup | Breaking | Breaking **Added `type="button"` to all non-form buttons to prevent default submit behaviors.** This allowed us to remove `preventDefault()` from the relevant component JavaScript. More information: uswds#4695 |
| 2022-08-05 | 3.1.0 | - Styles | No | **Fixed mobile menu appearance for different CSS layouts.** The menu now appears properly on layouts using flex or CSS grid. More information: uswds#4817 |
| 2022-06-17 | 3.0.2 | - Styles | No | **Improved target area for header dropdown links.** Links in dropdown menus are now formatted as block elements to provide a larger selectable surface. More information: uswds#4708 |
| 2022-06-17 | 3.0.2 | - Styles | No | **Updated megamenu to always stay within the viewport.** We improved the styling of the header megamenu so it resizes properly when trying to capture screenshots. More information: uswds#4757 |
| 2022-04-28 | N/A | - Guidance | No | **Updated package name to `usa-header`.** More information: uswds-site#1538 |
| 2022-04-28 | 3.0.0 | - Assets - JavaScript - Styles | Breaking | Breaking **Updated to Sass module syntax and new package structure.** More information: uswds#4656 |
| 2022-04-11 | 2.13.3 | - Accessibility - Styles | No | **Added support for forced colors mode.** All our components now support proper display when users have a forced colors mode set in their operating system. More information: uswds#4610 |
| 2021-12-14 | 2.13.0 | - Accessibility - JavaScript | No | **Updated mobile navigation to make background content inert.** When the mobile navigation is active, all other non-nav content is hidden. This prevents accidentally leaving the focus of the active mobile menu. More information: uswds#4411 |
| 2021-12-14 | 2.13.0 | - Accessibility - Markup - Styles | Breaking | Breaking **Improved resilience of icon-only functionality in search.** Updated search to add a text equivalent if the image path is broken and does not load. More information: uswds#4274 |
| 2021-08-18 | 2.12.1 | - Accessibility - JavaScript | No | **Updated header dropdown menus to close with escape or focus out.** Now `esc` or focusing out will close dropdown menus in the header. More information: uswds#4275 |
| 2021-03-17 | 2.11.1 | - Assets | No | **Restored missing white icons.** Restored `add--white`, `check_circle--white`, `error--white`, `expand_more--white`, `info--white`, `remove--white`, and `warning--white` icons. More information: uswds#4106 |
| 2021-03-02 | 2.10.2 | - Assets | No | **Introduced white `add`, `remove`, and `expand_more` icons.** More information: uswds#4061 |
