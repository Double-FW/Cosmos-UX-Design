---
title: "Build Combobox"
description: "Specify and verify Combobox in the host interface."
---

# Build Combobox

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Use an editable combobox when people type to find a value and choose it from suggestions. Decide whether they can keep free text or must choose a supplied value. If people can scan a short, fixed list, start with a native select. When suggestions lead directly to other pages, use ordinary links and follow [Search](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/patterns/search/guide.md#use-suggestions-or-submit-a-query).

Confirm the relevant variants, host constraints, browsers, input modes and supported assistive technology. Fill in the [Component Semantics Contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template) for each variant and attach evidence from the rendered interface.

Give the input a visible label. For an editable combobox with a listbox popup, use an input with `role="combobox"`, expose `aria-expanded` and associate the input with the popup through `aria-controls`. Set `aria-autocomplete` to reflect the suggestion behaviour. Give each option a stable ID. While DOM focus stays on the input, identify the active option using `aria-activedescendant`. Clear that reference when there is no active option or the list closes. Expose selection consistently with the chosen interaction model.

Keep loading and empty feedback outside the option list so it cannot be mistaken for a choice. Associate any validation error with the input. Follow [Forms](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/practices/forms.md#error-messages) for error feedback.

Start with a manual selection model. Let people edit with the usual text keys. Down Arrow moves to a suggestion when the popup is available. Arrow keys move through options, Enter accepts the active option, Escape closes the popup without committing a different option, and Tab continues through the form. When the popup is closed, let the form handle Enter normally. Specify what happens when the popup is open with no active option. For the manual-selection variant used here, Enter with no active option follows normal form submission and validation.

Selecting an option by click or tap commits the same value as keyboard selection. Baseline validation must agree with the input policy. Free-text variants keep the typed value. Constrained variants explain how to choose an allowed value and validate on submission.

Discourage stale choices by clearing or replacing them when the query changes. Ignore replies for an earlier query. Provide a usable text or server-backed selection route if the suggestion service is unavailable. Preserve text editing and input-method composition.

For token fields, caret-triggered suggestions, use the applicable variant in the owning guide. Verify the actual editing state, correction, cancellation and commitment or insertion outcome.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Combobox

  @COMBOBOX-01
  Scenario: Move to a combobox suggestion
    Given an editable combobox has focus, matching listbox options and no active option
    When the person presses Down Arrow
    Then the first option becomes active and visible while focus stays on the input
    And the input identifies the active option through aria-activedescendant

  @COMBOBOX-02
  Scenario: Keep typed text on dismissal
    Given a free-text combobox contains typed text, has focus and shows an active suggestion
    When the person presses Escape
    Then the popup closes without replacing the typed text
    And the input no longer identifies an active option
    When the person presses Tab
    Then focus reaches the next form control and the typed value remains available for submission

  @COMBOBOX-03
  Scenario: Use either input route
    Given a fixture offers two distinct options with a known value for each
    When the person chooses the second option by touch and repeats using the keyboard
    Then both routes commit the same value and the popup closes without an additional activation

  @COMBOBOX-04
  Scenario: Reject a value outside the list
    Given the service requires a known option and the typed value does not match one
    When the person submits, then chooses an allowed option and submits again
    Then validation explains how to correct the field and the valid option can be submitted

  @COMBOBOX-05
  Scenario: Recover from stale or unavailable suggestions
    Given a suggestion service can delay a response and offers a fallback when it fails
    When the person changes the query before the earlier response arrives
    Then only suggestions for the current query can be accepted
    When the current suggestion request fails
    Then the person can use the fallback while their typed input remains available

  @COMBOBOX-06
  Scenario: Accept the active combobox suggestion
    Given an editable combobox input has focus and an active suggestion
    When the person presses Enter
    Then the active option's value appears in the input and the popup closes
    And focus stays on the input and aria-expanded is false

  @COMBOBOX-07
  Scenario: Enter and remove individual tokens
    Given a labelled multi-value field accepts typed or suggested tokens and has a duplicate or limit rule
    When the person adds tokens by keyboard and touch, pastes several values, removes one and corrects rejected input
    Then each accepted value and removal target is identifiable, focus stays useful and ordinary text editing remains available
    And only the intended current token set is submitted, without silent loss or extra submission on insertion

  @COMBOBOX-08
  Scenario: Insert a suggestion at the current caret
    Given an editor offers suggestions for an active trigger range and an alternative insertion action
    When the person moves the caret, dismisses stale suggestions, reopens and explicitly selects a current suggestion
    Then only the intended range is replaced and surrounding text and caret are preserved
    And dismissal or stale results do not insert content, submit a message or execute a command
```

## Retrieval pack

- [Owning guide and layout](guide.md#layout)
- [Relevant Cosmos checks](guide.md#testing-approach-and-act-scripts)
- [Search linked suggestions](../search/guide.md#use-suggestions-or-submit-a-query)
- [Forms error messages](../../practices/forms.md#error-messages)
- [Focus indication](../../practices/focus.md#focus-indication)

- [Token fields](guide.md#token-fields)
- [Caret-triggered suggestions](guide.md#caret-triggered-suggestions)

## Verification and acceptance

Use the original local scenarios for the editable listbox variant. For token fields and caret-triggered suggestions, apply checks 07–08 and the chosen popup or editor contract; do not apply the single-value submission behaviour to a multiline editor. The current [Search tests](../search/guide.md#testing-approach-and-act-scripts) cover linked suggestions. Use the [testing matrix](../../testing-matrix/README.md#allocate-execution) for keyboard, naming and evidence methods.

| Scenario | Verification and evidence |
| --- | --- |
| COMBOBOX-01 | Press Down Arrow then Enter in the same combobox; record active option, focus, value and popup state.  Browser and screen reader. Record focus, exposed active option and entered value. |
| COMBOBOX-06 | Use the verification sequence for COMBOBOX-01 above. |
| COMBOBOX-02 | Browser. Record the input contents, focus and submitted value. |
| COMBOBOX-03 | Browser and touch. Record selected value and observed activation. |
| COMBOBOX-04 | Technical tester. Record the error, association, retained text and final value. |
| COMBOBOX-05 | Browser. Preserve query and response traces and evidence of the fallback. |
| COMBOBOX-07 | Test typed, suggested and pasted values, duplicates, limits, invalid input, removal, focus, reflow, failed suggestions and actual submission. [Guide procedure and expected result](guide.md#combobox-07) |
| COMBOBOX-08 | Test multiline text, trigger literals, selection, input composition, out-of-order results, changed caret or document, keyboard/touch insertion, dismissal, fallback and undo. [Guide procedure and expected result](guide.md#combobox-08) |

For each applicable scenario record the host build, fixture, expected and observed outcome, and evidence. Record exclusions and incomplete checks with a reason.
