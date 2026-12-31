---
title: Forms
description: Help people enter information, correct errors and submit a web form.
---

# Forms

## Contents

- [Summary](#summary)
- [Purpose](#purpose)
- [Form markup](#form-markup)
- [Further Advice](#further-advice)
  - [Validation](#validation)
  - [Character and word counts](#character-and-word-counts)
  - [Error messages](#error-messages)
  - [File upload](#file-upload)
  - [File preview and management](#file-preview-and-management)
- [Correcting a field](#correcting-a-field)
- [Checks](#checks)
- [Sources](#sources)

## Summary

Help people understand what to enter, review their answers and recover when something goes wrong. A label that disappears while someone types makes it harder to check an answer. An error that clears the original entry can make the person start over.

## Purpose

Use this guide to design and test the whole form journey. For field markup and accessible names, use the linked guides below. For background on how design choices affect successful submission, see [Designing Usable Web Forms](https://storage.googleapis.com/pub-tools-public-publication-data/pdf/42513.pdf).

## Form markup

Use native controls suited to the information being collected. Give each field an accessible name and each editable field a persistent visible label. Put the label and relevant instructions where people can see them while editing, including when an on-screen keyboard is open. For an explicit label, match its `for` value to the control’s `id`. Use `name` for the submitted value’s key. Group related options with a `fieldset` and a `legend`. See [HTML Form Elements](html-form-elements.md) and [Labels](labels.md).

Show which fields are required before submission and use the native `required` attribute where the control supports it. Keep format and other persistent hints visible and associate them using `aria-describedby`. When a field has a hint and an error, include both IDs in its description so the person can hear the correction and still access the instructions.

Help people reuse information they have supplied before. Use the [input purpose and autofill guidance](html-form-elements.md#input-purpose-and-autofill) for personal details, and keep fields editable after autofill. Choose [input types and keyboard hints](html-form-elements.md#html5-input-types) that make entry easier while supporting the keyboard and assistive technologies people use.

For a compact single-field search, see [Search field labels](../patterns/search/guide.md#search-field-labels). Keep the general form label visible and use its wording in the accessible name so people can refer to the field by voice.

## Further Advice

### Reset

Omit a general [Reset button](https://www.nngroup.com/articles/reset-and-cancel-buttons/) unless users have a clear need to start over. If a radio group should allow people to withdraw a choice, offer a meaningful option such as ‘None of these’.

### Validation

Start a fresh form without `aria-invalid`. Validate on submission and give earlier feedback where it helps people fix a completed entry. If validating during typing, give people time to finish an answer and avoid repeatedly announcing intermediate errors. Use client-side validation to give convenient feedback. Validate submitted values on the server even when the browser has already checked them. Disable the browser’s validation UI with `novalidate` only when the form has an accessible alternative for reporting and recovering from errors.

When validation identifies an error, set `aria-invalid="true"` and associate the visible error with the field. Keep the entered values and leave the fields editable. Keep the submit control available so a person can attempt submission and find out what needs attention. During a pending request, communicate progress and prevent duplicate submissions as needed. If an entry passes a format check, describe that result accurately. A valid format can still contain incorrect information.

### Character and word counts

Set a limit only when there is a justified task or service constraint. State the limit and what it counts (characters or words) before people enter text, in a visible hint associated with the field. Keep the current remaining amount or excess available as text, close to the field, and make it understandable without colour. A password strength indication is a distinct security aid, not a substitute for the limit and format instructions.

Allow typing, dictation, pasting and editing even when the limit is exceeded; avoid cutting off an answer without explanation or losing entered text. Count the same way in client and server validation, including line breaks and composed or multi-code-point characters where supported. Announce useful threshold crossings or updates after a pause rather than every keystroke; use one appropriate live region without moving focus. The visible count should remain accurate while editing. If there is no enhancement, keep the limit visible and show an actionable associated error after submission, preserving the editable answer. Revalidate when corrected and remove the obsolete error. See [GOV.UK Character count](https://design-system.service.gov.uk/components/character-count/) for an implementation reference.

### Error messages

Identify the field, explain why the value was rejected and say how to correct it. Use visible text and keep error indicators clear in forced colours. See [the colour guide](colour-contrast-and-meaning.md).

When submission fails, make the failure and the next action easy to find. For several errors, provide a summary with links to the affected fields and move focus to the summary when that is the chosen recovery path. If focus stays on the submit control, make the error notification available without moving focus. Avoid announcing the same message through both focus and a live region. Follow [Dynamic Content](dynamic-content.md#status-messages). Use [Form Error Recovery](../journeys/form-error-recovery/guide.md) to connect the summary, inline errors, retry and successful resubmission.

#### Markup example

This fragment shows a field after a failed validation attempt. The host form provides submission, validation and any error summary or announcement logic.

```html
<label for="account-name">Account name (required)</label>
<p id="account-name-hint">Use letters and numbers only.</p>
<input id="account-name" name="accountName" type="text" required
       value="river walk" aria-invalid="true"
       aria-describedby="account-name-error account-name-hint">
<p id="account-name-error">Error: Remove the space from your account name.</p>
```

### File upload

Use a labelled native file input or a clearly named control that opens the platform file chooser. Explain the intended files, accepted formats, maximum size and count before selection, in persistent associated instructions. Mark required uploads clearly and offer an ordinary chooser even when drag-and-drop is supported. Support camera or other device-based acquisition only as an option alongside a usable file chooser where possible. The file name and any type or size limits must not rely on colour or an icon.

Distinguish chosen locally, uploading, processing, accepted and rejected files. Local selection alone is not evidence of a saved attachment. Where upload starts immediately after selection, explain that behaviour; for consequential submission keep a separate review and commitment step. With several files, provide an individually identifiable status for each file and a summary if useful. Use [Progress Indicators](../patterns/progress-indicators/guide.md#updating-existing-content-and-recovery) for measurable progress and distinguish indeterminate processing; announce meaningful transitions using [Notifications and Status Messages](../patterns/notifications-and-status-messages/guide.md#persistent-inline-feedback), not every progress increment. Keep the person's focus and other valid answers in place.

Allow cancellation while it is supported; explain the outcome if the request is already committed. Report file-specific failures in text with the reason and a usable replacement or retry action. Keep already accepted files and other recoverable form values when another file fails. Explain when a file must be chosen again rather than attempting to restore an inaccessible local path. Apply type, size, quantity, authorisation and server-side acceptance checks; client-side hints are not proof of acceptance. Define the fallback when scripts or enhanced upload fail, for example a server-rendered multipart form. Provide a supported assistance route if someone cannot supply a required file in the offered format.

### File preview and management

List each attached or stored file with a meaningful name, type, size where relevant and actual state. Separate files still being processed from those available for review. Use a regular list or table and named links or buttons that identify both the operation and the file (preview, download, replace, remove). Keep the actions operable by keyboard and at high zoom. Provide a readable accessible preview where the format and service allow it, and a supported download or alternative when an embedded viewer does not meet the person's access needs. Do not make visual thumbnail recognition or a pointer gesture the sole means to identify or manage a file. Follow [Information Panels](../patterns/information-panels/guide.md) or [Modal Dialogs](../patterns/modal-dialogs/guide.md) for preview focus and dismissal as applicable.

Explain whether Remove detaches the file from the current task or deletes a stored record, whether the operation is reversible and what will happen on submission. Use an appropriate confirmation or undo route for consequential changes. On replacement keep the previous accepted file until the replacement is accepted where the service supports that; otherwise make the risk and recovery clear before committing. After a successful removal or replacement, move focus to a logical surviving control if the original target disappears and report the actual result. If the request fails, retain the last confirmed record and give an actionable retry or support route; show uncertainty if the result is not known. Protect preview and download routes with the same authorisation and retention rules as the underlying file; explain expiry or unavailable records and avoid exposing sensitive filenames or content through unrelated feedback or evidence. Use the [submission record guidance](../patterns/notifications-and-status-messages/guide.md#keep-a-submission-record) for durable receipts.

## Correcting a field

When validation confirms that a field is corrected, set `aria-invalid="false"` or remove the attribute. Remove the obsolete text and its association. Keep separate hints linked to the field. Update any summary so it reflects the remaining errors. On another submission, confirm success only after the service accepts the form. Distinguish a submission or connection failure from a problem with a field value.

### ACT-style checks

Rule identifier: `gel-components-form-fields-validation`

Check a fresh form, a form with validation errors and the corrected form. Use the project’s supported browsers and screen readers. Apply field instructions and error checks to the variants that use them.

| Method and action | Expected result |
| --- | --- |
| Inspect the accessible names of input fields and read-only fields that display a value. Navigate the form with a screen reader. | Each field has a meaningful accessible name that identifies its purpose. |
| Focus, fill and revisit each editable field. Check the field again when it is invalid. | Its visible label stays available in every state, including after entry. A placeholder can provide an example while the label remains visible. |
| Read any format hint or instruction. Focus the field and inspect its accessible description before and after entering a value. | The instruction remains visible and programmatically associated with the field. |
| Inspect a fresh field, submit or otherwise validate an invalid value, and then correct it. | The fresh field has no authored `aria-invalid` state. It exposes `aria-invalid="true"` when validation finds an error. Once revalidated as correct, it exposes no invalid state. |
| Find the visible error, then move focus to the field and listen to its description. | The message identifies the problem and the next step. The field exposes the associated error and retains any persistent hint. |
| Correct the field and trigger validation. Revisit it and any error summary. | The obsolete error is gone visually and is no longer associated with the field or announced. The hint and any remaining errors are still available. |

## Checks

### Checks which could be automated

Detect missing or empty accessible names and broken ID references. Use manual checks to decide whether a name or description conveys the right information.

### Checks which should be (at least partly) performed manually

1. Complete, correct and submit the form using the keyboard. Check that focus is visible and follows a logical order, and that required fields are identifiable before submission.
2. Submit with several errors. Verify that entered values remain and each error can be located from the summary or submission feedback. Correct one field and check that the others still show their errors.
3. Simulate a failed request and retry. Check that the draft remains available and success is communicated only after acceptance.
4. Where autofill or a specialised input is offered, check that people can enter and correct values manually. Confirm that autofill puts the expected information in the right fields when it is enabled.
5. Test any character or word limit by typing and pasting below, at and over the limit. Compare the visible count with server validation, test the announced update and correct the text without losing it. Repeat with scripts blocked.
6. Increase text size and test a narrow viewport separately. Repeat with forced colours. Check that labels, instructions, focus and errors remain visible and usable.

7. Test upload and file management with synthetic files, including rejected types or sizes, interrupted requests, accepted files surviving another file failure, preview alternatives, replacement and removal. Verify the recorded state, fallback, focus, authorisation and feedback.

### Supplied QA scripts

- [Form fields and validation](../qa/supplied/form-validation.md) — Expectation 7 belongs to Promos. Exclude it from form scoring. Apply the Search guide’s compact search exception and accept either removing aria-invalid or setting it to false after correction.

Read the [applicability and review notes](../qa/Review.md) before using these scripts for release decisions.

## Sources

- [GOV.UK Design System: File upload](https://design-system.service.gov.uk/components/file-upload/)

- [GOV.UK Design System: Character count](https://design-system.service.gov.uk/components/character-count/)

- [Problems with using placeholders for labels](https://www.smashingmagazine.com/2018/06/placeholder-attribute/)
- [Native form validation](https://medium.com/samsung-internet-dev/native-form-validation-part-3-8e643e1dd06)
- [Problems with floating labels](https://medium.com/simple-human/floating-labels-are-a-bad-idea-82edb64220f6)
- [Visually hidden text example](https://gist.github.com/Heydon/c8d46c0dd18ce96b5833b3b564e9f472)
- [WCAG 2.1 1.4.1 Use of Color](https://www.w3.org/TR/WCAG21/#use-of-color)
- [Problems with disabled submit buttons](https://axesslab.com/disabled-buttons-suck/)
- [Designing Usable Web Forms](https://storage.googleapis.com/pub-tools-public-publication-data/pdf/42513.pdf)
- [Reset button](https://www.nngroup.com/articles/reset-and-cancel-buttons/)
