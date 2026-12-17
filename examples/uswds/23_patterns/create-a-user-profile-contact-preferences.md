---
title: Contact preferences
type: source-ref
status: active
domain: patterns
created: '2026-12-17'
updated: '2026-12-17'
owner: USWDS
markdown_category: authoritative_markdown_source
authority: publisher-excerpt
source_url: https://designsystem.digital.gov/patterns/create-a-user-profile/contact-preferences/
source_format: html
license: CC0-1.0
tags:
- uswds
- patterns
---

# Contact preferences

> [USWDS original](https://designsystem.digital.gov/patterns/create-a-user-profile/contact-preferences/) · Patterns · Text extract from 2026-12-17

The contact preferences design pattern allows users to easily indicate how they would like to be contacted in the future.

## About this pattern

### What problem does this solve?

Effectively reaching the user is critical to good communication and building trust. Users have different preferred methods of communication, which become especially important during times of stress, disaster, or emergency response.

### When to use this pattern

Use this pattern when collecting contact preference information from the user. Contact preferences options should only be offered if you can support the listed contact methods.

### When to consider something else

If you do not have the current capability of contacting the user via multiple channels of communication, do not ask the user for their communication preferences. Allowing a user to select a preferred communication option that is not operational risks communication gaps and can destroy a user’s trust in a program or service.

### What’s the solution?

Allow the user to select from available options, and to include a brief message in a text input or textarea field if explanation is required. Use hint text to better explain the field’s purpose, for example, if the preferred contact method is dependent on time or date, or if there’s another factor that needs to be considered when communicating with the user.

## Guidance

### What to do

- Offer options for how to be contacted, if possible, since some users may not have a permanent physical or mailing address, due to displacement, infrastructure problems following a disaster or other reasons.
- Only collect contact preference information if you need it and can deliver on the promise to the user that you will contact them via their preferred communications channel.
- Explain under what conditions you will reach out to the user and what the anticipated timeline will be, if possible.
- Do consider the safety implications of users who share their phone, voicemail, or email with other members of their household. Consider asking for permission to leave potentially sensitive messages.

### What not to do

- Do not provide the user with preference options for a communication channel you don’t currently support. If you cannot SMS message a user, for example, don’t provide that as a preference option.
- Do not ask for preferred means of communication if you will not be communicating with the user.
- Do not assume that communication channels are private unless explicitly stated through permission-based settings or in the message itself.
- Do not make answering this question required for form completion.

### Considerations

- **Consider multiple means of communication for critical messaging.** While prioritizing the user’s preferred communication method (for example, text message), do follow up with alternate methods (for example, email) to improve the likelihood of the user seeing your communication.
- **User needs.** Strongly consider allowing users to specify any accessibility or language accommodations they require, such as needing an ASL interpreter, preferring braille formatted mailed communications, or preferring audio communication when available.

### Usability guidance

- See [[21_components/radio-buttons|usability guidance for radio buttons]].

### Accessibility

- **Follow input guidance.** These text fields should follow the accessibility [[21_components/text-input|guidelines for all text inputs]].
- **Customization.** As you customize, make sure you follow [accessibility guidelines for form templates](https://designsystem.digital.gov/templates/form-templates/) and the [[21_components/form|accessibility guidelines for form controls]].

## Related components, patterns, and templates

- [[21_components/radio-buttons|Radio buttons]] component
- [[21_components/text-input|Text input]] component
- [Address](https://designsystem.digital.gov/patterns/create-a-user-profile/address) pattern
- [Email address](https://designsystem.digital.gov/patterns/create-a-user-profile/email-address) pattern
- [Phone number](https://designsystem.digital.gov/patterns/create-a-user-profile/phone-number) pattern
- [Address form](https://designsystem.digital.gov/templates/form-templates/address-form/) template

## Disclaimer

Links to nongovernment sources are made for educational or source citation purposes only, and do not represent an endorsement of the organizations by the General Services Administration. The General Services Administration does not assume any responsibility for the content, operation, or policies of other entities’ websites.

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2022-11-14 | 3.3.0 | - Guidance | No | **Pattern published.** |
