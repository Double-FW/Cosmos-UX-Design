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

## Sources

- [GOV.UK Design System error summary](https://design-system.service.gov.uk/components/error-summary/)
- [W3C Understanding Error Identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html)
- [W3C Understanding Error Suggestion](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html)
