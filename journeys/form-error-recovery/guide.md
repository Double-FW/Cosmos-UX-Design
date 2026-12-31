---
title: "Form Error Recovery"
description: "Help people find, correct and resubmit form errors without losing valid answers."
---

# Form Error Recovery

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Numeric stepper](#numeric-stepper)
  - [Colour selection](#colour-selection)
  - [Recover from editing errors](#recover-from-editing-errors)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use this pattern after an unsuccessful form submission. Help people find what needs attention, return to the affected fields, correct their answers and try again. Treat a temporary service failure separately from an invalid answer. Use [Forms](../../practices/forms.md) and [HTML Form Elements](../../practices/html-form-elements.md) for individual controls.

<span id="recommended-markup"></span>

## Markup

Give the error summary a heading and list the errors as links to the controls or the appropriate first field in a group. Match the wording beside the field and in the summary. Keep field hints available and associate the inline error with the input. Only set `aria-invalid="true"` while the field is invalid.

Make a summary that receives programmatic focus a suitable focus destination, for example with `tabindex="-1"`. When focus moves there, use its heading and content to communicate the problem. An error that appears while focus remains elsewhere needs an appropriate announcement. Choose the method for each event and avoid duplicate announcements.

<span id="recommended-layout"></span>

## Layout

Put the summary near the beginning of the form and the inline error next to the field. Keep both discoverable through headings or normal reading order. Give errors a textual cue and keep labels, hints and valid entries visible when help or errors wrap. Keep the target field and its focus visible after following a summary link.

<span id="recommended-behaviour"></span>

## Behaviour

On an unsuccessful submit, show all detected errors the person can act on and take them to a useful starting point. For the summary-focus variant, move focus to the summary once after submitting on the same page or on the server-rendered error response when enhancement is available. With scripts blocked, make the page and error summary understandable in reading order and keep the field links working.

Preserve valid answers and editable invalid values where appropriate. Where a field must be entered again, explain it. When an error has been resolved, remove its invalid state and error association and keep the summary consistent. Retain unrelated errors and hints.

On a service failure, explain whether the submission was accepted or still pending, keep recoverable inputs and offer a usable retry or support route. Confirm successful resubmission with a clear outcome.

### Recover from specialised input and sensitive-field errors

Use the [specialised field guidance](../../practices/html-form-elements.md#specialised-input-formats-and-units) for format, names, addresses and identifiers; use [character and word counts](../../practices/forms.md#character-and-word-counts) for constrained text. Test manual entry, paste, correction, available fallback and the actual format rules. Treat a failed lookup, identity match or payment verification as a service or verification problem unless the field itself is invalid. Maintain a safe retry or assistance route. For sensitive fields preserve or require re-entry according to the approved handling policy; the summary, messages and evidence must not expose credentials or unrelated personal details. Distinguish a declined optional equality question from a missing required answer.

### Recover from selection and attachment errors

Use [Specialised selection controls](../../practices/html-form-elements.md#specialised-selection-controls) for the choice model and [File upload](../../practices/forms.md#file-upload) and [File preview and management](../../practices/forms.md#file-preview-and-management) for attachment states. Test the actual stored selection or attachment rather than only the visual state. Retain accepted choices and files where authorised; explain unavailability, failed transfer or upload and give a correction route. Do not report a pending or failed operation as acceptance.

### Recover from editing errors

Follow [Inline editing](../../practices/forms.md#inline-editing), [Rich text editors](../../practices/forms.md#rich-text-editors) and [Expression builders](../../practices/forms.md#expression-builders) for their owning contracts. Preserve the editable draft, meaningful selection or caret and unchanged values after a failed edit, and keep cancellation, preview and commitment separate. Test the applicable state and outcome using checks 21–23.

### Numeric stepper

Follow [Numeric stepper](../../practices/html-form-elements.md#numeric-stepper) for the owning contract. Apply this local check to the actual variant; do not impose form error recovery semantics on a different task.

### Colour selection

Follow [Colour selection](../../practices/colour-contrast-and-meaning.md#colour-selection) for the owning contract. Apply this local check to the actual variant; do not impose form error recovery semantics on a different task.

## Build this pattern

[Build Form Error Recovery](build.md) using the prompt, acceptance scenarios and verification plan. Confirm the host variant and its supported inputs before implementation.

## Testing Approach and ACT Scripts

Use the local scenarios for summary focus and recovery. Apply the [supplied Form Validation suite](../../qa/supplied/form-validation.md) only after checking the [Form validation applicability notes](../../qa/Review.md#contradictions-and-applicability). Exclude the unrelated promotion expectation.

The following IDs identify Cosmos verification procedures. Record the tested variant, fixture, environment, observed result and evidence.

| Scenario | Check and evidence | Expected outcome |
| --- | --- | --- |
| FORM-RECOVERY-01 | Find all invalid fields after submission. Browser and screen reader. Record focus, error wording and field associations. | The summary receives focus once, each link reaches the intended field or group, and the valid answer remains. |
| FORM-RECOVERY-02 | Correct one of several errors. Browser and screen reader. Inspect the error state before and after. | The corrected field loses its invalid state and old error association, its hint remains and the other error is still available. |
| FORM-RECOVERY-03 | Recover without enhancement. Keyboard and screen reader. Save the returned page and a trace of the correction route. | Returned errors and links are usable in reading order and a valid submission succeeds. |
| FORM-RECOVERY-04 | Separate failure from invalid input. Controlled browser fixture. Record failure, preserved input and retry result. | The failure identifies a next step, preserves recoverable values and leaves valid fields free of false field errors. |
| FORM-RECOVERY-05 | Verify successful recovery. Browser and human review. Record the confirmed result and any assistance required. | Success is clear and obsolete validation errors are no longer exposed in the current view. |
| FORM-RECOVERY-06 | Keyboard, paste, dictation where supported and server fixture; compare accepted input, caret and displayed unit. | Format and units are clear; valid data remains correctable and invalid or ambiguous data has a useful associated error. |
| FORM-RECOVERY-07 | Exercise below/at/over-limit text including paste, composed characters and line breaks; repeat with scripts blocked. | The count, announcement and validation agree; text remains editable and the obsolete error is removed. |
| FORM-RECOVERY-08 | Use synthetic names with one component, multiple components, punctuation and different scripts; inspect saved display. | Names are not silently altered or excluded by an unjustified format restriction. |
| FORM-RECOVERY-09 | Simulate no match, failure and differing regional structures; test manual editing and review. | The address can be supplied and corrected without a successful lookup. |
| FORM-RECOVERY-10 | Use provider test data, invalid format and unavailable verification fixtures; inspect redacted messages and review. | Account purpose, format and verification state are clear; sensitive details stay within the approved route. |
| FORM-RECOVERY-11 | Use provider test fixtures for field correction, decline and uncertain result; review messages, retained information and authorised retry. | Card entry and correction are usable, credentials stay protected and the outcome is not misrepresented. |
| FORM-RECOVERY-12 | Use recognised synthetic formats, spacing and case variants plus missing identifier; check labels and help. | Accepted formats are usable, invalid or missing entries have an explained route and the identifier is not unnecessarily disclosed. |
| FORM-RECOVERY-13 | Use designated NHS test data and missing/invalid number fixtures; check alternative routing and redacted evidence. | The identifier can be entered and corrected, or the person can follow the appropriate alternative without a false identity claim. |
| FORM-RECOVERY-14 | Test skip, decline and changes to conditional answers with synthetic data; inspect validation and completion. | The person can continue without disclosing optional data; any requested access support remains independently available. |
| FORM-RECOVERY-15 | Test group name, focus, selection, reflow and submitted value. | The peer group is operable and the chosen value changes without unintended commitment. |
| FORM-RECOVERY-16 | Test single/multiple variants separately, keyboard navigation, filtering, refresh, unavailable items and fallback. | Options and states are clear; focus remains visible and all selected values are reviewable and correctable. |
| FORM-RECOVERY-17 | Transfer in both directions; test limits, failure, reflow and no dragging. | The final set is correct and reviewable; focus and transfer feedback remain usable. |
| FORM-RECOVERY-18 | Test radio and checkbox variants, separate actions, image failure and magnification. | Choice, focus, description and secondary actions remain distinct and usable. |
| FORM-RECOVERY-19 | Use synthetic accepted/rejected files, interrupted upload, cancel and scripts blocked. | Limits, progress and errors are clear; successful attachments survive and the fallback remains usable. |
| FORM-RECOVERY-20 | Test preview accessibility, download, replacement, removal, denied access and failed request. | The person can review and manage the intended file; focus, data protection and confirmed state remain consistent. |
| <span id="form-recovery-21"></span> FORM-RECOVERY-21 | Test read/edit states, field naming, keyboard, touch, multiline behaviour, failed save, concurrent change and cancellation. | Edit and cancel are discoverable; validation and save outcome agree with the displayed value. |
| <span id="form-recovery-22"></span> FORM-RECOVERY-22 | Test keyboard and screen reader editing, selection, pasted content, format state, link dialog, undo, failure and resulting semantic document; compare supported alternate route. | The editing route and actual output are usable and the chosen formatting is retained without unintended changes. |
| <span id="form-recovery-23"></span> FORM-RECOVERY-23 | Test nested groups, precedence, invalid syntax or types, stale references, accessible move controls, equivalent route, preview and explicit application with synthetic data. | The person can inspect and correct the expression and distinguish preview from execution. |

### Numeric and colour selection checks

Use these local checks for the applicable variants; imported scripts apply only to their own scope.

| Method and action | Expected result |
| --- | --- |
| <span id="form-recovery-24"></span> Exercise bounds, step mismatch, empty and fractional entries where applicable, typing and paste, keyboard, single tap, screen reader, narrow layout and server validation. | Quantity, limits and unit remain understandable and operable; only the intended valid value is applied. |
| <span id="form-recovery-25"></span> Test finite palette and free-colour variants where offered, keyboard, single tap, screen reader, exact-value validity, forced colours, zoom, preview and cancellation. | A person can choose and confirm the intended colour using names or exact values without drag or colour-only cues. |

## Sources

- [GOV.UK Design System error summary](https://design-system.service.gov.uk/components/error-summary/)
- [W3C Understanding Error Identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html)
- [W3C Understanding Error Suggestion](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html)
