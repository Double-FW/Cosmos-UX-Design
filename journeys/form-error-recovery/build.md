---
title: "Build Form Error Recovery"
description: "Specify and verify Form Error Recovery in the host interface."
---

# Build Form Error Recovery

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Use this pattern after an unsuccessful form submission. Help people find what needs attention, return to the affected fields, correct their answers and try again. Treat a temporary service failure separately from an invalid answer. Use [Forms](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/practices/forms.md) and [HTML Form Elements](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/practices/html-form-elements.md) for individual controls.

Confirm the relevant variants, host constraints, browsers, input modes and supported assistive technology. Fill in the [Component Semantics Contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template) for each variant and attach evidence from the rendered interface.

Give the error summary a heading and list the errors as links to the controls or the appropriate first field in a group. Match the wording beside the field and in the summary. Keep field hints available and associate the inline error with the input. Only set `aria-invalid="true"` while the field is invalid.

Make a summary that receives programmatic focus a suitable focus destination, for example with `tabindex="-1"`. When focus moves there, use its heading and content to communicate the problem. An error that appears while focus remains elsewhere needs an appropriate announcement. Choose the method for each event and avoid duplicate announcements.

On an unsuccessful submit, show all detected errors the person can act on and take them to a useful starting point. For the summary-focus variant, move focus to the summary once after submitting on the same page or on the server-rendered error response when enhancement is available. With scripts blocked, make the page and error summary understandable in reading order and keep the field links working.

Preserve valid answers and editable invalid values where appropriate. Where a field must be entered again, explain it. When an error has been resolved, remove its invalid state and error association and keep the summary consistent. Retain unrelated errors and hints.

On a service failure, explain whether the submission was accepted or still pending, keep recoverable inputs and offer a usable retry or support route. Confirm successful resubmission with a clear outcome.

For specialised field variants use the [HTML Form Elements guide](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/practices/html-form-elements.md#specialised-input-formats-and-units) and [Forms character and word counts](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/practices/forms.md#character-and-word-counts). Use synthetic fixtures and the approved secure handling policy; do not expose personal identifiers or payment credentials in evidence. Distinguish field invalidity from lookup/verification failure, uncertain outcome and optional disclosure.

For selection and attachment variants, verify the selected values and actual file lifecycle, distinguish pending from accepted state and preserve usable correction and fallback.

Use the editing contracts in [Forms](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/practices/forms.md) for inline editing, rich text and expression builders. Verify the actual editing state, correction, cancellation and commitment or insertion outcome.

Use the applicable local checks for numeric stepper; colour selection. Distinguish passive presentation from interactive controls and apply imported suites only to their actual variants.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Form Error Recovery

  @FORM-RECOVERY-01
  Scenario: Find all invalid fields after submission
    Given a form has two invalid answers and one valid answer and uses summary focus
    When the person submits the form
    Then the error summary receives focus and lists both errors
    And the valid answer remains available
    When the person follows a summary link
    Then focus reaches the associated field or the appropriate first field in its group

  @FORM-RECOVERY-02
  Scenario: Correct one of several errors
    Given a returned form has two visible field errors and a summary
    When the person fixes one field and triggers the documented validation
    Then the corrected field loses its invalid state and old error association, its hint remains and the other error is still available

  @FORM-RECOVERY-03
  Scenario: Recover without enhancement
    Given a server-rendered form can return validation errors and scripts are blocked
    When the person submits a known invalid answer, follows the error link and corrects the field
    Then returned errors and links are usable in reading order and a valid submission succeeds

  @FORM-RECOVERY-04
  Scenario: Separate failure from invalid input
    Given a form contains valid answers and the test service can reject the connection
    When the person submits, sees the failure and retries in the known recovery state
    Then the failure identifies a next step, preserves recoverable values and leaves valid fields free of false field errors

  @FORM-RECOVERY-05
  Scenario: Verify successful recovery
    Given all previously invalid fields have been corrected
    When the person submits the corrected form
    Then success is clear and obsolete validation errors are no longer exposed in the current view

  @FORM-RECOVERY-06
  Scenario: Edit specialised values without a forced format
    Given a field collects a formatted identifier or a quantity with a unit
    When the person pastes and edits a supported value and corrects an invalid value
    Then the unit and format are clear and editing, leading zeroes and caret behaviour remain usable where relevant
    And validation interprets the supported value correctly and reports ambiguity without loss

  @FORM-RECOVERY-07
  Scenario: Correct a character or word limit
    Given a justified text limit is stated before entry
    When the person types and pastes below, at and beyond the limit and then corrects the answer
    Then the visible count and server result agree, and useful feedback is available without moving focus
    And no text is silently discarded and the limit and correction remain available without enhancement

  @FORM-RECOVERY-08
  Scenario: Enter a name without an arbitrary format
    Given the service has stated its actual name requirement
    When the person enters a supported single name or name with non-English characters and corrects it
    Then the field accepts the appropriate name structure or offers an explained alternative
    And the stored display value preserves the intended spelling

  @FORM-RECOVERY-09
  Scenario: Enter an address when lookup fails
    Given the address may not appear in the lookup service or may follow a different local structure
    When the person tries the lookup, uses manual entry and reviews the result
    Then the manual route remains usable when search fails or returns no match
    And the confirmed address reflects their entry and inapplicable fields are not required

  @FORM-RECOVERY-10
  Scenario: Correct bank details securely
    Given a secure service collects account details for an identified payment purpose
    When the person pastes a supported account identifier, corrects an error and reviews it
    Then the appropriate account format including leading zeroes is preserved and the actual validation result is clear
    And correction or a secure alternative is available without exposing sensitive values in errors or evidence

  @FORM-RECOVERY-11
  Scenario: Recover from a card detail or provider failure
    Given an approved payment route accepts a supported test card and can return an error or uncertain outcome
    When the person corrects a field and encounters a separate provider failure
    Then required card fields and security code instructions are understandable, and provider failure is distinguished from field invalidity
    And the next step avoids duplicate commitments and does not expose credentials

  @FORM-RECOVERY-12
  Scenario: Enter or recover a National Insurance number
    Given a service requires a National Insurance number and offers help
    When the person pastes an accepted test format or cannot supply the identifier
    Then the full label and format guidance remain clear and supported case and spacing are accepted
    And an appropriate help or alternative route is available without equating format validity with identity

  @FORM-RECOVERY-13
  Scenario: Enter or recover an NHS number
    Given the service uses NHS numbers with an approved alternative matching or assistance route
    When the person enters a test number with spaces or cannot provide the number
    Then the label, digit format and finding instructions are clear
    And the alternative is usable and a format check is not represented as a confirmed patient match

  @FORM-RECOVERY-14
  Scenario: Decline optional equality monitoring
    Given an optional monitoring question is separate from eligibility and access support
    When the person skips or declines it and continues the main task
    Then the optional nature and purpose are clear and no answer is inferred
    And no hidden required follow-up or validation error blocks the task

  @FORM-RECOVERY-15
  Scenario: Change a segmented choice without unintended submission
    Given a segmented group represents one value among peers
    When the person navigates and chooses another option using the documented keyboard model
    Then the selected value and focus are distinguishable and the group exposes its choice semantics
    And the chosen value remains reviewable without an unintended submission or navigation

  @FORM-RECOVERY-16
  Scenario: Select options in a standalone listbox
    Given a listbox supports single or multiple selection and an equivalent baseline
    When the person navigates, selects, changes selection and encounters an unavailable or refreshed option
    Then focus and selection are distinct and the selected state agrees with the visible and stored choice
    And the person can review all selected items and recover through the baseline if needed

  @FORM-RECOVERY-17
  Scenario: Transfer options without dragging
    Given available and selected lists have labelled transfer actions
    When the person adds and removes items using the keyboard and encounters a failed or constrained transfer
    Then the resulting sets, counts and focus are consistent with the actual result
    And a usable correction or reversal route remains available without drag gestures

  @FORM-RECOVERY-18
  Scenario: Select a card without activating a secondary action
    Given a group of selectable cards contains supporting content and separate detail actions
    When the person selects and deselects where applicable and opens a separate detail action
    Then the native choice state and focus remain explicit and the detail action does not inadvertently change the selection
    And the selected option remains available to review and submit or correct

  @FORM-RECOVERY-19
  Scenario: Recover an interrupted or rejected upload
    Given a form supports file selection with limits and retains other recoverable answers
    When the person selects files through the chooser and one upload fails after another is accepted
    Then each file has understandable actual status and an actionable correction or retry
    And accepted files and recoverable answers remain, and progress is not presented as acceptance

  @FORM-RECOVERY-20
  Scenario: Review and manage an existing attachment
    Given a stored or attached file offers review and authorised management actions
    When the person opens or downloads the file, replaces it and attempts removal or encounters a failure
    Then the file and action names, preview alternatives and actual outcome are understandable
    And focus remains logical, authorised access is enforced and last confirmed state or explicit uncertainty is preserved on failure

  @FORM-RECOVERY-21
  Scenario: Edit a value in its current context
    Given a displayed value has a named Edit control and the service supports save failure
    When the person opens the editor, modifies the value, cancels and then repeats with an invalid or failed save before correcting it
    Then the original value survives cancellation and the proposed value survives a failed save for correction
    And only the intended confirmed edit becomes the displayed value and focus has a logical destination

  @FORM-RECOVERY-22
  Scenario: Author and review accessible rich text
    Given an editor supports text, headings, links and formatting such as bold
    When the person types and selects text, uses the formatting controls, inserts or cancels a link, and saves or retries
    Then the editor and controls remain identifiable, the intended selection and editing position are preserved and formatting states reflect actual content
    And saved output retains intended semantic structure and no essential text entry or exit depends on a gesture

  @FORM-RECOVERY-23
  Scenario: Build and correct an expression without applying it inadvertently
    Given a builder supports operands, operators and grouped conditions and provides a test preview
    When the person adds and changes conditions, corrects an invalid expression, previews the result and then explicitly applies it
    Then the actual expression and readable structure agree and errors identify the affected part
    And preview never applies the rule and only a valid authorised intended expression is committed

  @FORM-RECOVERY-24
  Scenario: Adjust and correct a numeric quantity
    Given a labelled quantity has a stated step and allowed range, a valid starting value, and optional increment/decrement controls
    When the person increases, decreases, reaches a bound, enters an invalid value, corrects it and confirms
    Then visible and exposed quantity, unit and constraints agree with the intended submitted value
    And invalid entry is explained and correctable, focus remains logical, and no unintended submission or wrap occurs

  @FORM-RECOVERY-25
  Scenario: Choose and correct a colour without dragging
    Given a choice offers named swatches or a free colour input with a labelled equivalent exact-value route
    When the person chooses a valid colour, changes it through the alternate route, attempts an invalid value and cancels or applies as applicable
    Then the displayed sample, text value, exposed choice state and submitted value agree and the choice is distinguishable without relying on colour
    And invalid input remains correctable, cancellation preserves the previous confirmed value and no drag is required
```

## Retrieval pack

- [Owning guide and layout](guide.md#layout)
- [Relevant Cosmos checks](guide.md#testing-approach-and-act-scripts)
- [Forms field validation](../../practices/forms.md#validation)
- [Character and word counts](../../practices/forms.md#character-and-word-counts)
- [Specialised input formats and units](../../practices/html-form-elements.md#specialised-input-formats-and-units)
- [Name entry](../../practices/html-form-elements.md#name-entry)
- [Address entry](../../practices/html-form-elements.md#address-entry)
- [Bank detail entry](../../practices/html-form-elements.md#bank-detail-entry)
- [Payment card entry](../../practices/html-form-elements.md#payment-card-entry)
- [National Insurance number entry](../../practices/html-form-elements.md#national-insurance-number-entry)
- [NHS number entry](../../practices/html-form-elements.md#nhs-number-entry)
- [Equality information entry](../../practices/html-form-elements.md#equality-information-entry)
- [Persistent status feedback](../../patterns/notifications-and-status-messages/guide.md#persistent-inline-feedback)
- [Specialised selection controls](../../practices/html-form-elements.md#specialised-selection-controls)
- [File upload](../../practices/forms.md#file-upload)
- [File preview and management](../../practices/forms.md#file-preview-and-management)
- [Focus indication](../../practices/focus.md#focus-indication)

- [Inline editing](../../practices/forms.md#inline-editing)
- [Rich text editors](../../practices/forms.md#rich-text-editors)
- [Expression builders](../../practices/forms.md#expression-builders)

- [Numeric stepper](../../practices/html-form-elements.md#numeric-stepper)
- [Colour selection](../../practices/colour-contrast-and-meaning.md#colour-selection)

## Verification and acceptance

Use the local scenarios for summary focus and recovery. Apply the [supplied Form Validation suite](../../qa/supplied/form-validation.md) only after checking the [Form validation applicability notes](../../qa/Review.md#contradictions-and-applicability). Exclude the unrelated promotion expectation.

| Scenario | Verification and evidence |
| --- | --- |
| FORM-RECOVERY-01 | Browser and screen reader. Record focus, error wording and field associations. |
| FORM-RECOVERY-02 | Browser and screen reader. Inspect the error state before and after. |
| FORM-RECOVERY-03 | Keyboard and screen reader. Save the returned page and a trace of the correction route. |
| FORM-RECOVERY-04 | Controlled browser fixture. Record failure, preserved input and retry result. |
| FORM-RECOVERY-05 | Browser and human review. Record the confirmed result and any assistance required. |
| FORM-RECOVERY-06 | Keyboard, paste, dictation where supported and server fixture; compare accepted input, caret and displayed unit. |
| FORM-RECOVERY-07 | Exercise below/at/over-limit text including paste, composed characters and line breaks; repeat with scripts blocked. |
| FORM-RECOVERY-08 | Use synthetic names with one component, multiple components, punctuation and different scripts; inspect saved display. |
| FORM-RECOVERY-09 | Simulate no match, failure and differing regional structures; test manual editing and review. |
| FORM-RECOVERY-10 | Use provider test data, invalid format and unavailable verification fixtures; inspect redacted messages and review. |
| FORM-RECOVERY-11 | Use provider test fixtures for field correction, decline and uncertain result; review messages, retained information and authorised retry. |
| FORM-RECOVERY-12 | Use recognised synthetic formats, spacing and case variants plus missing identifier; check labels and help. |
| FORM-RECOVERY-13 | Use designated NHS test data and missing/invalid number fixtures; check alternative routing and redacted evidence. |
| FORM-RECOVERY-14 | Test skip, decline and changes to conditional answers with synthetic data; inspect validation and completion. |
| FORM-RECOVERY-15 | Test group name, focus, selection, reflow and submitted value. |
| FORM-RECOVERY-16 | Test single/multiple variants separately, keyboard navigation, filtering, refresh, unavailable items and fallback. |
| FORM-RECOVERY-17 | Transfer in both directions; test limits, failure, reflow and no dragging. |
| FORM-RECOVERY-18 | Test radio and checkbox variants, separate actions, image failure and magnification. |
| FORM-RECOVERY-19 | Use synthetic accepted/rejected files, interrupted upload, cancel and scripts blocked. |
| FORM-RECOVERY-20 | Test preview accessibility, download, replacement, removal, denied access and failed request. |
| FORM-RECOVERY-21 | Test read/edit states, field naming, keyboard, touch, multiline behaviour, failed save, concurrent change and cancellation. [Guide procedure and expected result](guide.md#form-recovery-21) |
| FORM-RECOVERY-22 | Test keyboard and screen reader editing, selection, pasted content, format state, link dialog, undo, failure and resulting semantic document; compare supported alternate route. [Guide procedure and expected result](guide.md#form-recovery-22) |
| FORM-RECOVERY-23 | Test nested groups, precedence, invalid syntax or types, stale references, accessible move controls, equivalent route, preview and explicit application with synthetic data. [Guide procedure and expected result](guide.md#form-recovery-23) |
| FORM-RECOVERY-24 | Exercise bounds, step mismatch, empty and fractional entries where applicable, typing and paste, keyboard, single tap, screen reader, narrow layout and server validation. [Guide procedure and expected result](guide.md#form-recovery-24) |
| FORM-RECOVERY-25 | Test finite palette and free-colour variants where offered, keyboard, single tap, screen reader, exact-value validity, forced colours, zoom, preview and cancellation. [Guide procedure and expected result](guide.md#form-recovery-25) |

For each applicable scenario record the host build, fixture, expected and observed outcome, and evidence. Record exclusions and incomplete checks with a reason.
