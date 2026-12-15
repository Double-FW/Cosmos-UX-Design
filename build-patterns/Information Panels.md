---
title: "Build Information Panels"
description: "Specify and verify the Information Panels pattern in the host interface."
---

# Build Information Panels

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Information Panels to open and dismiss supplementary information without leaving the task. Use a non-modal information panel for short, contextual content people can choose to open, such as delivery details or sharing tools. Keep essential instructions available in the main content. Use Disclosure when supplementary information can expand in place and focus can stay on its trigger. Use Modal Dialogs when the underlying page needs to be inactive.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Information Panels matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Information Panels

  @INFORMATION-PANELS-01
  Scenario: Open an information panel
    Given a non-modal information panel is closed and its named trigger is in page order
    When the person tabs to the trigger and presses Enter or Space
    Then the panel opens and the trigger exposes its expanded state
    And focus moves to Close and the panel name and content are available

  @INFORMATION-PANELS-02
  Scenario: The panel is hidden, its contents leave tab and reading order, and focus is on the opener
    Given an open non-modal panel can be dismissed by its documented controls
    When the person activates the Close button while focus is inside the panel
    Then the panel closes, its contents leave the tab and reading order, and focus returns to the opener

  @INFORMATION-PANELS-07
  Scenario: Dismiss the panel after focus has moved elsewhere
    Given an open non-modal panel and focus on an unrelated page control
    When the person dismisses the panel using its supported outside-click behaviour
    Then the panel closes without moving focus away from the usable page control.

  @INFORMATION-PANELS-03
  Scenario: Leave a non-modal panel
    Given an information panel is open and the page has another usable control
    When the person tabs beyond the panel or clicks the other control
    Then focus can leave the panel and the rest of the page remains operable
    And dismissal preserves the new focus destination
    When an outside click dismisses the panel without leaving a usable focus target
    Then focus returns to the opener

  @INFORMATION-PANELS-04
  Scenario: Use an information panel near a viewport edge
    Given an overlay panel opens near a viewport edge and contains readable text
    When the person uses the open panel
    Then the panel and all controls remain visible and usable
    And the title, boundary and focus indication remain clear

  @INFORMATION-PANELS-05
  Scenario: Dismiss a native information popover
    Given a native popover has a documented light-dismiss policy
    When the person requests dismissal
    Then dismissal follows the configured policy
    And focus remains usable
    And dismissal does not interrupt or lose the person's task

  @INFORMATION-PANELS-06
  Scenario: Reach supplementary information without scripts
    Given supplementary information has a baseline route
    When the person opens the page with scripts blocked
    Then the information or its working destination remains available
    And enhancement controls that cannot work are not shown as usable
```

## Retrieval pack

- [Markup](../Information%20Panels.md#markup) — which structure and relationships does the variant need?
- [Layout](../Information%20Panels.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Information%20Panels.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Information%20Panels.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Information%20Panels.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Apply the modal suite only when the host actually uses a modal dialog. Test non-modal and native popover focus, dismissal and baseline content using their own configurations. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Test configured dismissal, reading order, normal page access and return only when needed. Automated checks can collect Visibility and focus after close routes. For agent-assisted review retain before and after observations. Human judgement: Can the person find the detail and resume their task?

- `INFORMATION-PANELS-01` · [Guide procedure and expected result](../Information%20Panels.md#information-panels-01)
- `INFORMATION-PANELS-02` · [Guide procedure and expected result](../Information%20Panels.md#information-panels-02)
- `INFORMATION-PANELS-03` · [Guide procedure and expected result](../Information%20Panels.md#information-panels-03)
- `INFORMATION-PANELS-04` · Test the overlay near both viewport edges. Increase text size; separately narrow the viewport and repeat in forced colours. Check panel, controls, title, boundary and focus indication in each applicable run.  [Guide procedure and expected result](../Information%20Panels.md#information-panels-04)
- `INFORMATION-PANELS-05` · For a native Popover API variant, test its configured Escape and outside-click behaviour with keyboard, pointer and touch. Record which Escape and outside-click cases are intended for the chosen configuration; a human tester judges whether focus and the ongoing task remain usable.  [Guide procedure and expected result](../Information%20Panels.md#information-panels-05)
- `INFORMATION-PANELS-06` · [Guide procedure and expected result](../Information%20Panels.md#information-panels-06)

- `INFORMATION-PANELS-07` · With outside-click dismissal enabled, move focus to another usable page control and dismiss the open panel. Check that focus remains on that control.

Use the [manual and ACT procedures](../Information%20Panels.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
