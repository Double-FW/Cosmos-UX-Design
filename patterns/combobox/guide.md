---
title: "Combobox"
description: "Help people choose a value from a list of suggestions while typing."
---

# Combobox

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use an editable combobox when people type to find a value and choose it from suggestions. Decide whether they can keep free text or must choose a supplied value. If people can scan a short, fixed list, start with a native select. When suggestions lead directly to other pages, use ordinary links and follow [Search](../search/guide.md#use-suggestions-or-submit-a-query).

<span id="recommended-markup"></span>

## Markup

Give the input a visible label. For an editable combobox with a listbox popup, use an input with `role="combobox"`, expose `aria-expanded` and associate the input with the popup through `aria-controls`. Set `aria-autocomplete` to reflect the suggestion behaviour. Give each option a stable ID. While DOM focus stays on the input, identify the active option using `aria-activedescendant`. Clear that reference when there is no active option or the list closes. Expose selection consistently with the chosen interaction model.

Keep loading and empty feedback outside the option list so it cannot be mistaken for a choice. Associate any validation error with the input. Follow [Forms](../../practices/forms.md#error-messages) for error feedback.

<span id="recommended-layout"></span>

## Layout

Place the popup next to the input. Keep the active option visible as people move through the list, and distinguish it from a committed value where both are shown. Let long option names wrap and leave space for the label, input and error message at narrow widths. Keep the active option and the input's focus distinguishable in forced colours.

<span id="recommended-behaviour"></span>

## Behaviour

Start with a manual selection model. Let people edit with the usual text keys. Down Arrow moves to a suggestion when the popup is available. Arrow keys move through options, Enter accepts the active option, Escape closes the popup without committing a different option, and Tab continues through the form. When the popup is closed, let the form handle Enter normally. Specify what happens when the popup is open with no active option. For the manual-selection variant used here, Enter with no active option follows normal form submission and validation.

Selecting an option by click or tap commits the same value as keyboard selection. Baseline validation must agree with the input policy. Free-text variants keep the typed value. Constrained variants explain how to choose an allowed value and validate on submission.

Discourage stale choices by clearing or replacing them when the query changes. Ignore replies for an earlier query. Provide a usable text or server-backed selection route if the suggestion service is unavailable. Preserve text editing and input-method composition.

## Build this pattern

[Build Combobox](build.md) using the prompt, acceptance scenarios and verification plan. Confirm the host variant and its supported inputs before implementation.

## Testing Approach and ACT Scripts

Use the local scenarios for the editable listbox variant. The current [Search tests](../search/guide.md#testing-approach-and-act-scripts) cover linked suggestions. Use the [testing matrix](../../testing-matrix/README.md#allocate-execution) for keyboard, naming and evidence methods.

The following IDs identify Cosmos verification procedures. Record the tested variant, fixture, environment, observed result and evidence.

| Scenario | Check and evidence | Expected outcome |
| --- | --- | --- |
| COMBOBOX-01 | Enter a value using suggestions. Browser and screen reader. Record focus, exposed active option and entered value. | The active option stays visible and identifiable, the chosen value is entered and the popup closes. |
| COMBOBOX-02 | Keep typed text on dismissal. Browser. Record the input contents, focus and submitted value. | The popup closes, no different value is selected and the typed value can be submitted. |
| COMBOBOX-03 | Use either input route. Browser and touch. Record selected value and observed activation. | Both routes commit the same value and the popup closes without an additional activation. |
| COMBOBOX-04 | Reject a value outside the list. Technical tester. Record the error, association, retained text and final value. | Validation explains how to correct the field and the valid option can be submitted. |
| COMBOBOX-05 | Recover from stale or unavailable suggestions. Browser. Preserve query and response traces and evidence of the fallback. | Only choices for the current query can be accepted and the fallback remains usable. |

## Sources

- [W3C APG Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)
- [W3C APG Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
