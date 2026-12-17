---
title: Progress easily
type: source-ref
status: active
domain: patterns
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/patterns/complete-a-complex-form/progress-easily/
source_format: html
license: CC0-1.0
tags:
- uswds
- patterns
---

# Progress easily

> [USWDS original](https://designsystem.digital.gov/patterns/complete-a-complex-form/progress-easily/) · Patterns · Text extract from 2026-12-17

Empower users to successfully complete complex forms by reducing cognitive load and guiding them through the process in a way that is humane and respectful.

## About this pattern

### What problem does this solve?

Complex forms can be intimidating, overwhelming, and stressful at the best of times. Applying for the services and benefits a person most needs at the worst of times – when they may be experiencing added stresses like the trauma of natural disasters, displacement, joblessness, financial hardship, health issues, loss of a loved one, discrimination, or violence – can make a complex form seem like an impossible task to complete.

Employing principles learned through user experience techniques like progressive disclosure and trauma-informed design can help the user maintain focus, and promote calm while guiding them step-by-step through a form, increasing the likelihood of successful form submission.

### When to use this pattern

Use this pattern when you are asking users to provide more than basic contact information, especially if you are collecting information that may require disclosing sensitive personal, financial, health, or safety details in a digital form.

### What’s the solution

Provide the user with the most straightforward path through successful form completion by simplifying the user interface, progressively disclosing form questions and content, and employing trauma-informed research and design practices.

Respectful, inclusive voice and tone throughout the form – the questions, field labels, hint text, and form messaging – will be critical success factors, as well as delivering questions that progress from simple to more difficult to answer. Help users avoid making mistakes with clear hint text, and empower them to recover from mistakes easily by providing actionable validation messaging. Any system or validation messaging should be free of blame and avoid alarming users.

## Guidance

### What to do

- Make sure you’re helping users to understand expectations as you are [[23_patterns/complete-a-complex-form-establish-trust|Establishing trust]]. Be transparent in why specific information is being collected, how it will be used, and how that information will be safeguarded.
- Design with mobile in mind. Consider the touch screen experience and how forms can be delivered in bandwidth-challenged environments.
- Progressively disclose information, guiding the user from simple to more difficult questions.
- Break questions into small, meaningful chunks. Only show questions on one micro-topic at a time.
- Show the user where they are in the process. Because data entered may impact future steps, consider whether a component like the [[21_components/step-indicator|Step Indicator]] is a fit for a specific form.
- Allow the user to complete the form in the order they choose, if possible. If changes to answers may impact steps already completed, inform the user of potential impacts and confirm before invalidating previous form entries.
- Allow the users to save and resume. Some users may need to take breaks as they complete a form on a difficult topic. If users can save and resume the form, tell them so up front, so they know this is an option.
- Do provide users with an option to get help (a phone number or chat, for example) if they get stuck or have a question.
- Offer error messages and inline validation to help users correct mistakes and move through the form.

### What not to do

- Don’t assume your users are using a desktop or laptop computer, in the privacy of their own homes.
- Don’t hide critical information — especially information that is useful or provides context — behind links that will navigate the user away from the form, even using a new window or tab. Users may find it disorienting or lose their place in the form. Consider whether using [[21_components/modal|modals]] for critical explanatory content that may be required to understand and complete the task is necessary, or if on-screen help text can provide the necessary information.
- Avoid error messaging that is vague or places blame on the user. Users in stressful situations may find terse or unclear validation messaging frustrating and a barrier to completion.
- Don’t disable form inputs. Disabled states can confuse users due to low color contrast, lack of meaningful feedback for users of screen readers, and no focus capability for keyboard navigators.

### Usability guidance

- **Design to support people in difficult times.** People under stress may have poor recall, make frequent errors completing forms, and may not notice the errors they make. They likely have a hard time staying focused, cannot easily categorize objects, and are easily frustrated. Use care when surfacing content that appears based on previous answers. People under stress may already feel exposed and vulnerable. Use calm, straightforward language.
- Whenever possible, **allow users to save and resume** long and potentially stress-inducing forms rather than assuming a form will be completed in a single session. Users may be accessing the form on a mobile device, or in a shared public space like a shelter or library where privacy is not guaranteed. They may be distracted by the environment or family members, or discover that additional records are needed. Some users simply need time to work up to answering difficult, potentially painful questions.

### Accessibility

- **Customization.** As you customize, make sure you follow [accessibility guidelines for form templates](https://designsystem.digital.gov/templates/form-templates/) and the [[21_components/form|accessibility guidelines for form controls]].

## Related components, patterns, and templates

- [[21_components/modal|Modal]] component
- [[21_components/step-indicator|Step indicator]] component
- [[23_patterns/complete-a-complex-form-keep-a-record|Keep a record of submitted information]] pattern
- [[23_patterns/complete-a-complex-form-establish-trust|Understand expectations and establish trust]] pattern

### Trauma-informed design

- About trauma-informed design – design resources for homelessness. (n.d.) Retrieved on July 26, 2022, from http://designresourcesforhomelessness.org/
- Concept of trauma and guidance for a trauma-informed approach. Substance Abuse and Mental Health Services Administration (SAMHSA) - U.S. Department of Health and Human Services. (July 2014) Retrieved on July 21, 2022, from https://store.samhsa.gov/sites/default/files/d7/priv/sma14-4884.pdf
- Project 3: implementing trauma-informed content. (July 9, 2019) Retrieved on July 26, 2022, from https://www.phila.gov/2019-07-09-project-3-implementing-trauma-informed-content/
- Trauma-informed computing: towards safer technology experiences for all. Journal article Association for Computing Machinery in Proceedings of the 2022 CHI Conference on Human Factors in Computing Systems (CHI ’22). 2022. Retrieved on July 22, 2022, from https://doi.org/10.1145/3491102.3517475
- Trauma-informed design research - Design practice that helps not harms. (August 9, 2021) Retrieved on July 26, 2022, from https://uxdesign.cc/trauma-informed-design-research-69b9ba5f8b08
- Trauma-informed web heuristics for communication designers. Journal article, Association for Computing Machinery by Shannon Kelly, Benjamin Lauren, and Kaitlyn Nguyen 39th ACM International Conference on Design of Communication (SIGDOC ’21). (2021) Retrieved on July 26, 2022 from https://doi.org/10.1145/3472714.3473638
- VA.gov design system - content presentation. (May 2, 2022) Retrieved on July 21, 2022, from https://design.va.gov/patterns/help-users-to/recover-from-errors
- VA.gov design system - patterns. (May 26, 2022) Retrieved on July 26, 2022 from https://design.va.gov/patterns/
- What is trauma-informed design? (June 4, 2021) Retrieved on July 26, 2022 from https://www.birdcallux.com/blog/what-is-trauma-informed-design

### Progressive disclosure

- 10 usability heuristics for user interface design. (April 24, 1994. Updated November 15, 2020.) Retrieved on July 22, 2022, from https://www.nngroup.com/articles/ten-usability-heuristics/
- 10 UI design patterns you should be paying attention to. (June 23, 2009), Retrieved on July 27, 2022, from
  https://www.smashingmagazine.com/2009/06/10-ui-design-patterns-you-should-be-paying-attention-to/
- Design patterns: progressive disclosure for mobile apps. (May 26, 2016) Retrieved on July 26, 2022, from https://uxplanet.org/design-patterns-progressive-disclosure-for-mobile-apps-f41001a293ba
- Designing for progressive disclosure. (May 4, 2020) Retrieved on July 26, 2022, from https://www.uxmatters.com/mt/archives/2020/05/designing-for-progressive-disclosure.php
- Progressive disclosure. (December 3, 2006) Retrieved on July 26, 2022, from https://www.nngroup.com/articles/progressive-disclosure/
- Progressive disclosure: all you need to know. (January 27, 2021) Retrieved on July 26, 2022, from https://www.justinmind.com/ux-design/progressive-disclosure
- Progressive disclosure design pattern. (n.d.) Retrieved on July 26, 2022, from https://ui-patterns.com/patterns/ProgressiveDisclosure
- Progressive disclosure: simplifying the complexity. (August 5, 2019) Retrieved on July 26, 2022, from https://www.shopify.com/nz/partners/blog/progressive-disclosure
- Training wheels in a user interface. Journal article, Association for Computing Machinery by John M. Carroll and Caroline Carrithers Vol. 8 (August 1, 1984). Retrieved on July 27, 2022, from https://doi.org/10.1145/358198.358218

## Disclaimer

Links to nongovernment sources are made for educational or source citation purposes only, and do not represent an endorsement of the organizations by the General Services Administration. The General Services Administration does not assume any responsibility for the content, operation, or policies of other entities’ websites.

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-10-15 | N/A | - Guidance | No | **Added guidance for error messages and disabled states to the “what to do” and “what not to do” sections.** More information: uswds-site#2744 |
| 2022-11-14 | 3.3.0 | - Guidance | No | **Pattern published.** More information: uswds-site#1889 |
