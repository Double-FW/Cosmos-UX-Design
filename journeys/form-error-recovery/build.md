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
```

## Retrieval pack

- [Owning guide and layout](guide.md#layout)
- [Relevant Cosmos checks](guide.md#testing-approach-and-act-scripts)
- [Forms field validation](../../practices/forms.md#validation)
- [Persistent status feedback](../../patterns/notifications-and-status-messages/guide.md#persistent-inline-feedback)
- [Focus indication](../../practices/focus.md#focus-indication)

## Verification and acceptance

Use the local scenarios for summary focus and recovery. Apply the [supplied Form Validation suite](../../qa/supplied/form-validation.md) only after checking the [Form validation applicability notes](../../qa/Review.md#contradictions-and-applicability). Exclude the unrelated promotion expectation.

| Scenario | Verification and evidence |
| --- | --- |
| FORM-RECOVERY-01 | Browser and screen reader. Record focus, error wording and field associations. |
| FORM-RECOVERY-02 | Browser and screen reader. Inspect the error state before and after. |
| FORM-RECOVERY-03 | Keyboard and screen reader. Save the returned page and a trace of the correction route. |
| FORM-RECOVERY-04 | Controlled browser fixture. Record failure, preserved input and retry result. |
| FORM-RECOVERY-05 | Browser and human review. Record the confirmed result and any assistance required. |

For each applicable scenario record the host build, fixture, expected and observed outcome, and evidence. Record exclusions and incomplete checks with a reason.
