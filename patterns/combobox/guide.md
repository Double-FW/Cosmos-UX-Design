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
  - [Token fields](#token-fields)
  - [Caret-triggered suggestions](#caret-triggered-suggestions)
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

### Token fields

Use a token field to enter several distinct values, such as recipients or tags, while keeping each accepted value independently reviewable and removable. Label the field and explain whether free text, suggestions or both are allowed, accepted separators, quantity limits and duplicate policy. Present accepted tokens as a meaningful list with readable value and context, and a named Remove action for each (for example, Remove London). Use ordinary controls and tab order for a simple list. A composite token collection needs a documented, tested focus model and an ordinary way back to the input. Do not put remove buttons inside listbox options. Distinguish text still being typed from committed tokens, and do not rely on pill shape, colour or a cross icon alone.

When a person deliberately accepts a suggestion or adds a valid typed value, add exactly that value, clear only the accepted input and preserve a useful focus location for further entry. For an editable suggestion popup follow the combobox contract above, with option state distinct from accepted tokens. For paste of multiple entries, parse according to the stated separators; keep malformed entries available for correction and announce a useful result, not every token individually. Do not silently drop duplicate or invalid values. Make removal independent of field editing; Backspace at an empty input may select or remove a token only if the behaviour is discoverable, intentional and reversible where appropriate. Preserve ordinary Backspace within typed text. On removal choose a logical surviving token or input, and expose the changed value list. Handle reflow, errors, unavailable suggestions and explicit form submission without losing tokens, adding unintended values or submitting merely because a token is accepted. Validate the actual set and its permissions at submission.

### Caret-triggered suggestions

Use caret-triggered suggestions when a person is editing text and needs to insert a reference, mention, template or other supported item at the current editing position. Provide a discoverable trigger and an equivalent named insertion action, not just a hidden character shortcut. Identify the scope and meaning of suggestions, including disambiguating similarly named recipients or references. Plain text detection must not assume that a typed trigger character is always an instruction. Preserve normal typing, paste, composition, dictation and text selection.

Track the active trigger range and current caret or selection in the document. For a supported single-line editable combobox with listbox popup follow its focus, expanded and active-descendant contract. In a multiline or rich editor do not replace meaningful editing semantics with a combobox role merely to display suggestions; choose a supported accessible popup interaction or an explicitly opened labelled insertion panel/dialog with deliberate focus movement and restoration. Make the active choice visible and available to assistive technology; keep the popup non-modal unless it actually has modal behaviour. When interaction is in the editor, preserve ordinary editing keys except for the documented active suggestion navigation. Enter with an active choice accepts it; without one preserve ordinary editing behaviour, including newline where applicable. Escape dismisses without inserting; Tab leaves through the documented route rather than trapping the person. Test the actual supported keyboard and screen reader model.

Accept only the current explicit choice, replace only the relevant trigger range, retain surrounding text and restore the caret to a meaningful insertion point. If the query, caret, selection, document version or permission changes, invalidate stale suggestions; never insert into an obsolete range or execute a command merely on highlighting or insertion. For an actual command invocation follow [Search command palettes](../search/guide.md#search-command-palettes), including review before consequential execution. Keep mention insertion distinct from notification or message submission; explain when a selected reference will be shared or notify someone. Dismissal or failed lookup retains authored text and a usable alternative route. Make the insertion undoable as a coherent edit where supported.

## Build this pattern

[Build Combobox](build.md) using the prompt, acceptance scenarios and verification plan. Confirm the host variant and its supported inputs before implementation.

## Testing Approach and ACT Scripts

Use the original local scenarios for the editable listbox variant. For token fields and caret-triggered suggestions, apply checks 07–08 and the chosen popup or editor contract; do not apply the single-value submission behaviour to a multiline editor. The current [Search tests](../search/guide.md#testing-approach-and-act-scripts) cover linked suggestions. Use the [testing matrix](../../testing-matrix/README.md#allocate-execution) for keyboard, naming and evidence methods.

The following IDs identify Cosmos verification procedures. Record the tested variant, fixture, environment, observed result and evidence.

| Scenario | Check and evidence | Expected outcome |
| --- | --- | --- |
| COMBOBOX-01 | Enter a value using suggestions. Browser and screen reader. Record focus, exposed active option and entered value. | The active option stays visible and identifiable, the chosen value is entered and the popup closes. |
| COMBOBOX-02 | Keep typed text on dismissal. Browser. Record the input contents, focus and submitted value. | The popup closes, no different value is selected and the typed value can be submitted. |
| COMBOBOX-03 | Use either input route. Browser and touch. Record selected value and observed activation. | Both routes commit the same value and the popup closes without an additional activation. |
| COMBOBOX-04 | Reject a value outside the list. Technical tester. Record the error, association, retained text and final value. | Validation explains how to correct the field and the valid option can be submitted. |
| COMBOBOX-05 | Recover from stale or unavailable suggestions. Browser. Preserve query and response traces and evidence of the fallback. | Only choices for the current query can be accepted and the fallback remains usable. |
| <span id="combobox-07"></span> COMBOBOX-07 | Test typed, suggested and pasted values, duplicates, limits, invalid input, removal, focus, reflow, failed suggestions and actual submission. | Token identity, individual correction, focus and actual submitted set agree. |
| <span id="combobox-08"></span> COMBOBOX-08 | Test multiline text, trigger literals, selection, input composition, out-of-order results, changed caret or document, keyboard/touch insertion, dismissal, fallback and undo. | The suggestion state matches the current range; insertion is deliberate, scoped and reversible where supported. |

## Sources

- [React Aria: TokenField (implementation example)](https://react-aria.adobe.com/TokenField)

- [W3C APG Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)
- [W3C APG Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
