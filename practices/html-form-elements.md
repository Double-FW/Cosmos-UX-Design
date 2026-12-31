---
title: HTML Form Elements
description: Using basic HTML form elements, applied accessibly, remove barriers for users as they interact and provide feedback using web forms.
---

# HTML form elements

Several basic HTML form input elements are used to collect information from users. These include:

* **text** - including related text-like inputs, including email, password, and tel, used for collecting short text input from users
* **textarea** - used for collecting longer text input from users
* **select** - used for collecting a single choice from a drop-down list of options
* **checkbox** - used for collecting multiple choices from a list of options
* **radio** - used for collecting a single choice from a list of options

There are a few rules to using each of these elements that will help ensure they are accessible to all users.

## Contents

- [Visible labels](#visible-labels)
- [Accessible names](#accessible-names)
- [Grouping related form elements](#grouping-related-form-elements)
- [Instructions and error messages](#instructions-and-error-messages)
- [Input purpose and autofill](#input-purpose-and-autofill)
- [HTML5 input types](#html5-input-types)
  - [Numeric stepper](#numeric-stepper)
  - [Specialised input formats and units](#specialised-input-formats-and-units)
  - [Name entry](#name-entry)
  - [Address entry](#address-entry)
  - [Bank detail entry](#bank-detail-entry)
  - [Payment card entry](#payment-card-entry)
  - [National Insurance number entry](#national-insurance-number-entry)
  - [NHS number entry](#nhs-number-entry)
  - [Equality information entry](#equality-information-entry)
- [Specialised selection controls](#specialised-selection-controls)
  - [Segmented controls](#segmented-controls)
  - [Standalone listboxes](#standalone-listboxes)
  - [Dual-list selectors](#dual-list-selectors)
  - [Selectable option cards](#selectable-option-cards)
- [Buttons](#buttons)
- [Checkpoints for the Tester](#checkpoints-for-the-tester)
- [Sources](#sources)

## Visible labels

Use a persistent visible label for editable fields. This label should be clearly associated with its form element by its position; it should be obvious which label belongs to which form input element. For pages presented in a left-to-right language, the label should be positioned above or to the left of its form element; the exception to this rule is the checkbox and radio button elements, for which the convention is for the visible label to be positioned to the right of the form element.

Prefer text that clearly identifies the field. For a compact, unambiguous single-field search, see [Search field labels](../patterns/search/guide.md#search-field-labels).

A placeholder can give a short example. Keep the label visible while the person types, and place essential instructions alongside the field.

## Accessible names

Every form element must have an accessible name that identifies its purpose; this is used by assistive technologies, such as screen readers, to identify the form element. The simplest way to provide an accessible name is to wrap the visible label in an HTML `label` element and associate it to the form element using the `for` attribute on the HTML `label` element and the `id` attribute on the form input element. The value of the `for` attribute must match the value of the form input element's `id` attribute exactly:

```html
<label for="customer-name-input">Name</label>
<input type="text" id="customer-name-input" name="customer-name">
```

The `name` attribute on the HTML `input` element is used when processing the submitted form data but it does not create an accessible name in the web browser.

In cases where it is not possible to provide each form element with a unique `id` attribute, the associated visible label can be associated with the form element by wrapping them both within the same HTML `label` element:

```html
<label>
  Name
  <input type="text" name="customer-name">
</label>
```

As well as providing an accessible name, the benefit of using a `label` element is that clicking or tapping on the label automatically moves focus to its form element. This is particularly useful for touchscreen users who may not be able to tap on the form element itself accurately.

```html
<label for="name">Name</label>
<input type="text" id="name" name="customer-name">
```

In rare cases, it may not be practical to use the recommended HTML `label` element, for example, when implementing some custom form input elements or due to design constraints where a visible label would make the layout or visual style of the input confusing. In such cases, the accessible name can be provided using either the `aria-label` attribute or the `aria-labelledby` attribute on the form element.

The value of the `aria-label` attribute should be the same as the visible label or include the visible label text verbatim:

```html
Name
<input type="text" name="customer-name" aria-label="Name">
```

The value of the `aria-labelledby` attribute should be the same as the value of the `id` attribute of the visible label:

```html
<span id="name-label">Name</span>
<input type="text" name="customer-name" aria-labelledby="name-label">
```

## Grouping related form elements

When a form contains several related form input elements, presenting them as a group is helpful. This will help to make the form easier to navigate and understand. The simplest way to group form input elements is to use an HTML `fieldset` element, which visually and semantically groups related form input elements. The HTML `fieldset` element should include an HTML `legend` element that provides a visible label for the entire group of form elements.

```html
<fieldset>
  <legend>Address</legend>
  <label for="address-line-1">Line 1</label>
  <input type="text" id="address-line-1" name="address-line-1">
  <label for="address-line-2">Line 2</label>
  <input type="text" id="address-line-2" name="address-line-2">
  <label for="address-town">Town</label>
  <input type="text" id="address-town" name="address-town">
  <label for="address-county">County</label>
  <input type="text" id="address-county" name="address-county">
  <label for="address-postcode">Postcode</label>
  <input type="text" id="address-postcode" name="address-postcode">
</fieldset>
```

> Screen reader: "Line 1, edit text, Address, group"
> ...
> Screen reader: "end of, Address, group"

Grouping input elements is particularly useful for multiple checkboxes and radio buttons, as the question asked by the group of checkboxes or radio buttons should be provided as a visible label for the whole group. The legend should be positioned above the group of checkboxes or radio buttons.

```html
<fieldset>
  <legend>What are your favorite colors?</legend>
  <label>
    <input type="checkbox" name="favorite-color" value="red">
    Red
  </label>
  <label>
    <input type="checkbox" name="favorite-color" value="green">
    Green
  </label>
  <label>
    <input type="checkbox" name="favorite-color" value="blue">
    Blue
  </label>
</fieldset>
```

```html
<fieldset>
  <legend>What is your favorite color?</legend>
  <label>
    <input type="radio" name="favorite-color" value="red">
    Red
  </label>
  <label>
    <input type="radio" name="favorite-color" value="green">
    Green
  </label>
  <label>
    <input type="radio" name="favorite-color" value="blue">
    Blue
  </label>
</fieldset>
```

A screen reader will announce the visible label for the group of form elements when the user enters the group but will not repeat it for every form element within the group:

> Screen reader: "What is your favorite color? group. Green, radio button, checked."

## Instructions and error messages

Keep essential instructions visible. Associate help text with the control using `aria-describedby`. Its value may contain several space-separated IDs, so the same control can reference both instructions and an error message.

```html
<label for="account-code">Account code</label>
<input id="account-code" name="account-code" aria-describedby="account-code-hint">
<p id="account-code-hint">Use the six characters shown on your welcome letter.</p>
```

See [Forms](forms.md#validation) for how to keep entered values and connect validation errors to fields.

## Input purpose and autofill

For fields collecting personal details, choose the `autocomplete` token that describes the information. Under [WCAG 2.1 1.3.5 Identify Input Purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose) (Level AA), the purpose must be programmatically identifiable where it is [listed in the standard](https://www.w3.org/TR/WCAG21/#input-purposes) and the technology supports identifying it. Autofill also depends on the browser, device and user settings. Keep every field available for manual entry and correction.

```html
<label for="given-name">First name</label>
<input id="given-name" name="firstName" autocomplete="given-name">
<label for="family-name">Last name</label>
<input id="family-name" name="lastName" autocomplete="family-name">
```

For choosing an entry format or an availability calendar, see [Calendars and Date Pickers](../patterns/calendars-and-date-pickers/guide.md).

## HTML5 input types

Choose a native input type for the data, such as `email` for an email address and `tel` for a phone number. Browsers can offer a layout or on-screen keyboard suited to that type. Test the control in the supported environments, including with assistive technology.   

Use `type="number"` when changing the value by increments makes sense. For a digit-based identifier such as a reference number with leading zeroes, use text and consider `inputmode="numeric"` to request a suitable on-screen keyboard. Validate the expected value separately. For dates, check that people can enter and correct the date with a keyboard. Offer a labelled text-entry alternative if the picker cannot support that in the target environment. 

### Numeric stepper

Use a numeric stepper for changing a quantity or measurement by known increments, not for an identifier, a process stage or a slider that selects a position. Prefer a labelled native number input when the supported platform permits ordinary entry, correction and step changes. Present the unit, step size and actual permitted range, including decimals or negative values where applicable. Do not silently round, clamp or substitute an invalid entry; explain the constraint and retain the person's correctable entry. If adding explicit Increase and Decrease buttons, give each a name that includes the affected quantity, use ordinary buttons that do not submit the form, and keep the value, available actions, native constraints and submitted data synchronised.

Where a custom spinbutton is justified, follow the [W3C APG spinbutton pattern](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/): expose its name, role, current value and applicable bounds, with readable value text where numeric units alone are ambiguous. Support Up/Down adjustment, standard editing and direct entry where the task permits; do not intercept text editing commands. Offer independently operable single-click/tap controls, not hold-only or drag-only operation. At a bound, make the unavailable direction apparent without losing focus; do not wrap unexpectedly. Test invalid empty, fractional and out-of-range input, repeated changes and keyboard, pointer, touch and assistive technology. Keep changes provisional until an explicit commitment where they affect price, order or another consequence; for immediate basket updates follow [Baskets and Checkout](../journeys/baskets-and-checkout/guide.md#update-the-basket) and retain a recoverable confirmed quantity on failure.

Use [FORM-RECOVERY-24](../journeys/form-error-recovery/guide.md#form-recovery-24) for the local outcome check.

### Specialised input formats and units

Use a native text input or appropriate native type before implementing a mask. An identifier is not a quantity: preserve leading zeroes, allow ordinary editing and paste, and do not expose increment controls for codes. Select a keyboard hint that permits all required characters, such as numeric for digits or decimal for a decimal quantity. The hint does not validate the value. For currencies, measurements and other units, put the unit in the label or persistent associated hint as well as any visual prefix or suffix. Accept customary separators, spacing and symbols where their interpretation is unambiguous. Explain locale-specific decimal or grouping conventions rather than silently changing an ambiguous amount.

If formatting is enhanced during entry, preserve the person's selection, caret and ability to insert, delete and correct characters; avoid forced focus movement or auto-submission. Allow pasted and autofilled values, and do not rely on a visual mask to communicate the format. Provide a usable text-entry path if enhancement is absent or does not work with a supported input method. Validate the agreed format on submission, explain errors in context and retain correctable values. Follow [Calendars and Date Pickers](../patterns/calendars-and-date-pickers/guide.md) for date selection and [Forms](forms.md#validation) for validation.

### Name entry

Ask for the name the service actually needs. Use one full-name text field with `autocomplete="name"` when separate components are not necessary; use clearly named fields and the corresponding autocomplete tokens when a specific downstream process needs them. Explain if a name must correspond to a particular document or account and distinguish it from a preferred name or name for correspondence. Do not require a family name, title, initials, or a particular ordering unless the service has a justified requirement and an alternative for people who cannot supply it.

Accept single names, different scripts and diacritics, spaces, apostrophes and hyphens where supported; do not impose English-only validation. Preserve entered case, spelling and punctuation in the display. Test representative names and confirm any downstream constraints with the service owner rather than silently shortening or transliterating a name.

### Address entry

Identify which address is needed, such as correspondence, delivery or billing, and whether a different address can be used. Collect country or region where it changes the required fields; accommodate local address structures, not only a single domestic format. Use visible labels, appropriate autocomplete tokens and grouping for related fields. Do not require address lines or administrative areas that are not applicable.

If a postcode or address search is used, provide an accessible choice list and a clearly discoverable manual-entry route before and after the search. Keep manual entry usable when results are absent, inaccurate, cannot load, or do not contain the person's address. Let people review and correct the selected address before proceeding. If a property identifier is used internally, do not require the person to know it; distinguish address matching from proof that someone lives there. Where the service permits, offer a correspondence or supported alternative for people without a fixed address. Do not discard their valid answers when a lookup fails.

### Bank detail entry

Distinguish providing an account for an incoming payment from authorising money to leave an account. Use a secure service or approved payment provider and ask only for details required by the relevant payment scheme. For a UK domestic account, label account holder name, sort code and account number separately; request additional references only where needed. Show the expected format, accept pasted values with ordinary spacing or separators and preserve leading zeroes. A numeric keyboard hint can help for digit-only entries; use text input rather than a number spinner. Support the actual scheme's alternative account formats where applicable rather than forcing a UK format.

Allow users to review and correct details before committing. Explain if the account cannot be verified and distinguish a format check from confirmation of the account or payment. Do not ask people to send bank details through ordinary email or expose them in a shared log, error summary or confirmation message. Use a safe recovery route if verification fails, and do not promise to retain details where the approved provider does not allow it.

### Payment card entry

Use an approved payment provider where available and assess its interface with the same supported inputs and assistive technologies as the host journey. If collecting card details, give each required field its own label: card number, expiry, name on card and security code as applicable. Keep the merchant, amount and payment decision clear in the surrounding journey. For eligible fields use appropriate card-related autocomplete tokens under the provider's policy. Explain card-dependent security code location and format in text, not only through a logo or image; do not assume the cardholder's name matches another name in the service.

Permit manual editing, paste and familiar separators, preserve leading zeroes where relevant and avoid treating the card number as an incrementable quantity. Make expiry format and correction explicit. Validate through the approved provider; a plausible format or accepted card type is not evidence of payment. Do not store or reproduce full card credentials in error summaries, analytics, receipts or support messages; follow the provider's secure review and re-entry requirements. A decline, provider failure or uncertain payment outcome needs a safe recovery path, not a false field error. Use [Baskets and Checkout](../journeys/baskets-and-checkout/guide.md#confirm-or-recover) and [Confirmation pages](../patterns/notifications-and-status-messages/guide.md#confirmation-pages).

### National Insurance number entry

Ask for a National Insurance number only when the service needs that identifier; do not use the number alone as proof of identity. Label it in full, use a single text field accepting letters and digits, and give a spaced example from the [GOV.UK National Insurance number pattern](https://design-system.service.gov.uk/patterns/national-insurance-numbers/). Accept lowercase and uppercase input and harmless spacing or punctuation; normalise a separate value for validation rather than deleting characters unexpectedly while someone types. Check the accepted structure against the relevant service's verified rules. Offer a way to find the number, and a supported alternative or help route where someone does not know or have it. Keep the number out of unrelated messages and avoid using real identifiers in fixtures.

### NHS number entry

In a service using the NHS number, explain why it is needed and help people find it, for example on an NHS document or in the appropriate NHS account. Use a single labelled text field with a numeric keyboard hint; preserve digits, accept spaces and show the familiar three-three-four grouping. Use an example or test identifier from the [NHS digital service manual](https://service-manual.nhs.uk/design-system/patterns/ask-for-nhs-numbers), not a real patient's details. Verify the format and any required check against the service's approved rules; do not treat a valid number as proof of the person's identity or of a correct patient match. Provide an alternative matching or assistance route for people who cannot supply the number, appropriate to the service's risk and access requirements. Keep identifier data out of unrelated outputs, logs and test evidence.

### Equality information entry

Separate optional equality monitoring from information needed to meet a person's access needs or establish service eligibility. Explain why the questions are asked, who can use the answers, how they will be used, and whether a response is optional. Do not make access to the service depend on optional monitoring answers. For optional questions offer a way to skip or decline without implying a negative answer; leave choices unselected by default.

Use clearly worded questions, grouped native radios or checkboxes according to whether one or several answers are valid, and options that allow people to describe themselves where the service can support that. Do not infer identity, disability or access needs from another answer or force a person into an unsuitable category. If an answer reveals an additional field, keep its label, instructions, place in reading order and validation clear; skipping or declining must not leave an impossible required field. Review wording and categories with the accountable service and research teams, and follow [Informed Choice and Preferences](informed-choice-and-preferences.md) and [Double FW Data Ethics and Disability](https://github.com/Double-FW/Data_Ethics_and_Disability) for use and governance. Use only synthetic data in examples and test evidence.

## Specialised selection controls

### Segmented controls

Choose the semantics from the task, not the joined visual shape. For one value from a small peer group, use native radios with a group label, individually named options and visible selected states. A segmented row can be styled around these controls; preserve a visible focus indicator and native keyboard operation. A custom radio group must implement the [radio group keyboard and state model](https://www.w3.org/WAI/ARIA/apg/patterns/radio/), including one group entry in the Tab order, arrow navigation and a clear selected state. State whether the change is immediate or applied on explicit submission.

For genuinely independent on/off actions use [switches or toggle buttons](../patterns/switches-and-toggle-buttons/guide.md); for changing an associated content panel use [Tabs](../patterns/tabs/guide.md). Do not assign radio, switch and tab semantics to the same control. Keep each choice reachable by keyboard, touch, pointer and speech input where supported; wrap or stack the group at narrow widths. Do not use colour alone to show selection. Do not submit the form, move focus or unexpectedly navigate just because the selected value changed. Where changing mode updates other content, preserve compatible user input and expose a meaningful update.

### Standalone listboxes

Use a native select for a straightforward single choice, or grouped checkboxes for a short multiple-choice task. An interactive standalone listbox presents a set of options for selection, not links for navigation or buttons for actions. For a text field with suggestions use [Combobox](../patterns/combobox/guide.md). Use a custom listbox only when its selection or presentation requirements justify it and the supported environments can operate it.

For a custom listbox give the widget and each option an accessible name; expose the listbox, option and selected semantics, and multi-selection capability when applicable. Label any option groups. Keep option content concise: place links, editing actions or other interactive descendants outside the option. Use the [W3C listbox interaction model](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/) for the chosen single- or multiple-selection variant. Provide a predictable entry point, Up and Down navigation, Home and End for longer lists and type-ahead where appropriate. Use either managed DOM focus or an active descendant, with the active option visible when scrolling. Maintain a clear distinction between focus and selected state; for multiple selection prefer the model allowing Space to toggle the focused option without requiring held modifier keys. Explain any supported range or bulk selection shortcuts. If selection follows focus in a single-choice list, make that behaviour consistent and do not trigger a consequential action on navigation.

Expose unavailable options consistently and provide an explanation where needed. Preserve selection during scrolling, filtering or refresh when items remain available; identify selections hidden by filters and offer a way to review them. Keep the selected values in the form's submitted data, validate them against the current options, explain unavailability and provide an ordinary accessible choice route if the custom enhancement fails.

### Dual-list selectors

Use two labelled sets when the task is to transfer items between available and selected lists; otherwise prefer a single list of checkboxes. Distinguish highlighting a candidate from adding it to the selected set. Use native selection controls or the documented [listbox contract](#standalone-listboxes) on each side. Put named Add and Remove buttons in predictable reading and tab order, with clear scope (selected items or all applicable items). Do not depend on dragging, a double-click, hover or a pointing gesture to transfer an item. If dragging is offered, [Drag and Drop](../patterns/drag-and-drop/guide.md) applies as an enhancement.

Show both sets and counts, and preserve the underlying item identities, ordering rules and constraints. In narrow layouts stack the sets and actions in a logical sequence. When an item moves, keep focus at the transfer action if it remains operable, or move it to a predictable remaining option or relevant set heading; never leave it on a removed element. Communicate the result once with a concise status update and make the changed lists available to reread. Prevent duplicated selections, explain any limits and offer a way to reverse a transfer before committing. If an item can no longer be transferred, preserve the last confirmed sets and explain the action or recovery. Persist and validate the final selected set, not just the most recently highlighted option; supply an accessible baseline such as checkboxes or server-rendered transfer actions.

### Selectable option cards

Use a card to present a choice with supporting context, not as an additional navigation control. For a single choice use a radio group; for multiple choices use checkboxes. Associate the visible choice name with the native control and include essential conditions or distinctions in its description or nearby readable content. An image may complement the description but must not be the only means of distinguishing choices. Follow [Cards](../patterns/cards/guide.md) for layout and meaningful content.

Make the option target generous where it contains no other interactive elements. Do not nest a link or secondary action inside a label or interactive card target; put independently named controls outside the choice activation area so reading details does not change the selection. A card that navigates to another page is a link rather than a radio choice. Keep focus visible independently of the checked state, expose selected and unavailable states in text or semantics, and do not rely on the border colour alone. Keep the group and its options usable when text wraps or images fail. Changing the selection is not confirmation of a consequential choice; keep a review or submit action separate where required. Retain valid choices after a form error, and explain any unavailable option with a way to choose again.

## Buttons

Standard HTML `button` elements are more accessible to screen reader and keyboard-only users, as they are more likely to be recognized and supported by their assistive technologies.

```html
<button type="button">Button</button>
<button type="reset">Reset</button>
<button type="submit">Submit</button>
```

There is arguably little reason to use the button type `reset` (when was the last time _you_ needed to empty all the data you entered into a form by pressing a button?) However, the "reset" button can confuse keyboard users; activating it can accidentally delete the entire form input without warning.

### Submit buttons

A submit button should be provided for each form. The submit button should be positioned at the form's end and clearly labeled. The submit button should be an HTML `button` element or an HTML `input` element with a `type` attribute of `submit`.

```html
<form action="…">
  <label for="name">Name</label>
  <input type="text" id="name" name="name">
  <button type="submit">Submit</button>
</form>
```

The same approach should be taken for forms that are submitted using JavaScript rather than an HTML `form` element.

You must only submit a form when the user explicitly initiates it. For example, do not automatically submit a form when the user changes the value of an HTML `select` element. This is not an expected behavior and can cause issues for users of assistive technologies who may accidentally trigger the submission when filling out the form, causing data loss and frustration.

## Checkpoints for the Tester

1. Ensure each form element has a visible label that identifies the element's purpose.
1. Ensure that each form element has an accessible name that is either the same or includes, as an unbroken string within the accessible name, the text of the visible label.
1. Ensure that related groups of form elements are collected together using an HTML `fieldset` element.
1. Ensure that HTML `fieldset` elements have an HTML `legend` element as their first child, with visible text content that describes the group's purpose.
1. Ensure additional instructions and error messages are associated with the form element they relate to.
1. Ensure that each form has a submit button that is clearly labeled.
1. Ensure that forms are not automatically submitted when the user changes the value of an element.
1. For fields with autocomplete, inspect the token and try autofill using test data. Check that the correct values appear and that they can be entered or corrected manually.

9. For the supported specialised fields, test ordinary editing, copy and paste, autofill where appropriate, accepted separators, leading zeroes and representative local or international names and addresses. Inspect the visible labels, hints, related errors and any unit. Test unavailable lookup and verification services, alternative routes, data handling and recovery with synthetic fixtures. Use the [Form Error Recovery scenarios](../journeys/form-error-recovery/guide.md#testing-approach-and-act-scripts) for variant-specific evidence.

10. Exercise the supported selection variants with keyboard, pointer, touch and assistive technology; distinguish focus from selection, verify submitted values, test unavailable options and recover without enhancement. See [Form Error Recovery](../journeys/form-error-recovery/guide.md#testing-approach-and-act-scripts).

### Supplied QA scripts

- [Form fields and validation](../qa/supplied/form-validation.md) — Apply the field naming, instructions and state checks to the controls in scope.
- [Checkbox and Radio Button Test Criteria](../qa/supplied/checkbox-radio.md).

Read the [applicability and review notes](../qa/Review.md) before using these scripts for release decisions.

## Sources

- [W3C APG: Spinbutton](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/) (informative)

- [W3C APG: Listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/)
- [W3C APG: Radio Group](https://www.w3.org/WAI/ARIA/apg/patterns/radio/)

- [GOV.UK Design System: Names](https://design-system.service.gov.uk/patterns/names/)
- [GOV.UK Design System: Addresses](https://design-system.service.gov.uk/patterns/addresses/)
- [GOV.UK Design System: Bank details](https://design-system.service.gov.uk/patterns/bank-details/)
- [GOV.UK Design System: Payment card details](https://design-system.service.gov.uk/patterns/payment-card-details/)
- [GOV.UK Design System: National Insurance numbers](https://design-system.service.gov.uk/patterns/national-insurance-numbers/)
- [NHS digital service manual: NHS numbers](https://service-manual.nhs.uk/design-system/patterns/ask-for-nhs-numbers)
- [GOV.UK Design System: Equality information](https://design-system.service.gov.uk/patterns/equality-information/)
- [NHS digital service manual: Text input](https://service-manual.nhs.uk/design-system/components/text-input)

- [_The input element_ Whatwg HTML Living Standard](https://html.spec.whatwg.org/multipage/input.html)
- For example, see the issue reported by Gov.UK of [incompatibility of input type of "email" and Dragon Naturally Speaking](https://github.com/alphagov/govuk-design-system/issues/2187) voice recognition software.
- [_Why the GOV.UK Design System team changed the input type for numbers_ Gov.UK Technology in government blog](https://technology.blog.gov.uk/2020/02/24/why-the-gov-uk-design-system-team-changed-the-input-type-for-numbers/)
- [_Date and time input types_ caniuse.com](https://caniuse.com/input-datetime)
- [WCAG 2.1 1.3.5 Identify Input Purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)
- [listed in the standard](https://www.w3.org/TR/WCAG21/#input-purposes)
