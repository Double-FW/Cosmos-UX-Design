---
title: "Build Modal Dialogs"
description: "Specify and verify the Modal Dialogs pattern in the host interface."
---

# Build Modal Dialogs

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Modal Dialogs to manage focus, dismissal and return when a task requires a dialog. <span id="modal-dialog"></span>

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Modal Dialogs matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

For an explicitly non-modal dialog use the native non-modal show method or equivalent named dialog role. Do not set modal state, inert the page or trap focus. Keep the page and dialog available, choose useful initial focus and a visible dismissal control, preserve focus outside the dialog when closing, and avoid silent apply/discard. Test the non-modal variant separately from the existing modal scenarios.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Modal Dialogs

  @MODAL-DIALOGS-01
  Scenario: Before opening, the dialog is hidden visually and from assistive technology
    Given a page has a closed modal and a separate primary task
    When the page loads
    Then the dialog is absent visually and from the accessibility tree.

  @MODAL-DIALOGS-02
  Scenario: Open a named modal
    Given a closed modal has a named opener, visible title and defined initial focus target
    When the person activates the opener with keyboard, pointer or touch
    Then the dialog opens with its name and role exposed and focus moves to a useful element inside

  @MODAL-DIALOGS-03
  Scenario: Navigate the modal without reaching the inactive page
    Given an open modal contains at least two controls and separate background actions
    When the person uses Tab and Shift+Tab through the dialog
    Then focus remains within the modal rather than reaching the underlying page
    And the underlying page is inactive to pointer and screen reader interaction

  @MODAL-DIALOGS-04
  Scenario: A visible backdrop or equivalent treatment indicates that the underlying page is inactive
    Given a modal has scrollable content and a final action below the initial viewport
    When the person scrolls within the dialog
    Then the underlying page remains visibly inactive and scrolling keeps the dialog usable.

  @MODAL-DIALOGS-05
  Scenario: The content and controls remain usable when text is resized and at narrow widths
    Given the open modal contains long labels and several actions
    When the person enlarges the text
    Then the content and controls remain reachable at the supported text sizes and widths.

  @MODAL-DIALOGS-06
  Scenario: Dismiss a modal
    Given an open modal offers a visible Close or Cancel control and a documented Escape policy
    When the person activates the visible control
    Then the modal closes
    When the person requests dismissal with Escape or outside activation
    Then the result follows the documented policy and outside activation is not the only way to close

  @MODAL-DIALOGS-07
  Scenario: After closing, the underlying page is usable again and focus returns to the trigger or the next logical location
    Given an open modal was launched by an identifiable control or has a documented fallback focus target
    When the dialog closes
    Then the underlying page is usable and focus returns to the trigger or the documented continuation.

  @MODAL-DIALOGS-08
  Scenario: With the enhancement script blocked, verify that the user can reach any essential information or action by the documented fallback
    Given the task offers a working baseline route when the modal cannot initialise
    When the person blocks scripts
    Then the essential information or action remains reachable through the fallback.

  @MODAL-DIALOGS-09
  Scenario: Open the dialog from a control midway through a page
    Given the caller is partway through a task and opens a decision modal
    When the person opens the dialog midway through a task
    Then focus enters the dialog and the person can identify the decision.

  @MODAL-DIALOGS-10
  Scenario: Cancel a decision and return to the task
    Given a person has opened a decision modal from an unfinished task
    When they read the heading and choices and activate Cancel
    Then the dialog closes and focus returns to the trigger or a logical continuation
    And the original task and its entered values remain available

  @MODAL-DIALOGS-11
  Scenario: Choose a destination or in-place action
    Given a modal offers a destination link and an in-place action
    When the person follows the link
    Then its named destination opens
    When the person activates the in-place action in a separate run
    Then its stated operation occurs

  @MODAL-DIALOGS-12
  Scenario: Work with a named non-modal dialog and the page
    Given a closed named non-modal secondary dialog and operable page controls
    When the person opens it and navigates between dialog and page by keyboard, screen reader and pointer
    Then its role and name are available and focus starts in a useful place
    And focus is not contained, page content remains usable and focused controls are not obscured at supported layouts

  @MODAL-DIALOGS-13
  Scenario: Dismiss a non-modal dialog without losing task context
    Given an open non-modal dialog offers a visible Close control and documented Escape route and contains recoverable input
    When the person dismisses it with focus inside and in a separate run after moving focus to an available page control
    Then focus returns to a useful target only if dismissal removes the focused element
    And dismissal does not silently apply or discard input
    And the equivalent task route remains available when enhancement fails
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Modal%20Dialogs.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Non-modal dialogs](guide.md#non-modal-dialogs)
- [Managing focus](guide.md#managing-focus)
- [Dismissal](guide.md#dismissal)
- [Interrupting a task](guide.md#interrupting-a-task)

## Verification and acceptance

Apply stacked-dialog checks only to a host that offers a modal chain. For one modal, check initial focus, background inertness, dismissal and return. Use the rendered task to verify whether the decision and its consequence are understandable. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Verify naming, initial focus, background inertness, Escape, close and return. Use CHAIN-01 only for an existing chain. Automated checks can collect Inert state and keyboard focus boundaries. For agent-assisted review retain before and after observations. Human judgement: Can the person understand the decision, cancel or complete it, and resume?

- `MODAL-DIALOGS-01` · [Guide procedure and expected result](guide.md#modal-dialogs-01)
- `MODAL-DIALOGS-02` · [Guide procedure and expected result](guide.md#modal-dialogs-02)
- `MODAL-DIALOGS-03` · [Guide procedure and expected result](guide.md#modal-dialogs-03)
- `MODAL-DIALOGS-04` · [Guide procedure and expected result](guide.md#modal-dialogs-04)
- `MODAL-DIALOGS-05` · [Guide procedure and expected result](guide.md#modal-dialogs-05)
- `MODAL-DIALOGS-06` · [Guide procedure and expected result](guide.md#modal-dialogs-06)
- `MODAL-DIALOGS-07` · [Guide procedure and expected result](guide.md#modal-dialogs-07)
- `MODAL-DIALOGS-08` · [Guide procedure and expected result](guide.md#modal-dialogs-08)
- `MODAL-DIALOGS-09` · [Guide procedure and expected result](guide.md#modal-dialogs-09)
- `MODAL-DIALOGS-10` · [Guide procedure and expected result](guide.md#modal-dialogs-10)
- `MODAL-DIALOGS-11` · [Guide procedure and expected result](guide.md#modal-dialogs-11)

- `MODAL-DIALOGS-12` · [Guide procedure and expected result](guide.md#modal-dialogs-12)
- `MODAL-DIALOGS-13` · [Guide procedure and expected result](guide.md#modal-dialogs-13)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
