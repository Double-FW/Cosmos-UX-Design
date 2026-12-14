---
title: "Build Drawer"
description: "Specify and verify the Drawer pattern in the host interface."
---

# Build Drawer

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Drawer to non-modal side panels and modal drawers. Use a drawer to give people room for a short related task or supporting content at the edge of the page. Choose whether people need to use the page while the drawer is open before deciding where to place the panel or how it appears.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Drawer matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Drawer

  @DRAWER-01
  Scenario: Open a named drawer
    Given a drawer is closed and its opener identifies the task
    When the person activates the opener with keyboard or touch
    Then the drawer opens and its name or visible heading is available
    And any disclosure state reflects the open drawer
    And while closed, its controls are absent from keyboard and screen reader navigation

  @DRAWER-02
  Scenario: Open an in-flow drawer
    Given a closed in-flow non-modal drawer has focus on its opener and contains a link
    When the person presses Enter
    Then the drawer opens
    And it exposes its expanded state
    And focus stays on the opener

  @DRAWER-03
  Scenario: Use a modal drawer
    Given a closed modal drawer has a meaningful initial focus target and the underlying page has an action
    When the person opens the drawer
    Then the named dialog opens and focus moves to its useful starting point
    When the person tabs or shift-tabs through the drawer
    Then focus stays inside and the underlying page is inactive to keyboard, pointer and screen reader interaction

  @DRAWER-04
  Scenario: Close a drawer using its control
    Given a drawer is open and focus is inside it
    When the person uses its visible Close control
    Then the drawer closes without a gesture or backdrop click
    And focus returns to the opener or a logical visible control if the opener is gone

  @DRAWER-05
  Scenario: Apply or cancel drawer edits
    Given an editing drawer has unsaved changes and offers Apply and Cancel
    When the person activates Apply
    Then the stated changes are applied
    When the person makes another change and activates Cancel or another dismissal
    Then dismissal does not unexpectedly apply or lose changes and any retention or discard choice is clear

  @DRAWER-06
  Scenario: Reach drawer actions after resizing
    Given an open drawer contains entered information and enough content to scroll to a final action
    When the person enlarges text, narrows the viewport or crosses a layout breakpoint
    Then the entered information remains available and the final action is reachable by keyboard
    And fixed content does not obscure focus and the resulting variant follows its focus and page-availability rules

  @DRAWER-07
  Scenario: Use the drawer with display preferences or without enhancement
    Given a drawer has a working baseline route and visible state cues
    When the person uses it in forced colours or with reduced motion
    Then boundaries and focus remain identifiable and non-essential motion is not needed
    When scripts or enhancement are unavailable
    Then the task remains reachable through the baseline route

  @DRAWER-08
  Scenario: Enter an opened in-flow drawer
    Given an in-flow non-modal drawer is open with focus on its opener and contains a link
    When the person presses Tab
    Then focus reaches the link in the drawer
    And the person can continue to the page action without focused controls being obscured

  @DRAWER-09
  Scenario: Dismiss a modal drawer with Escape
    Given a modal drawer is open and focus is inside it
    When the person presses Escape
    Then it closes
    And focus returns to an appropriate visible target
```

## Retrieval pack

- [Markup](../Drawer.md#markup) — which structure and relationships does the variant need?
- [Layout](../Drawer.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Drawer.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drawer.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Drawer.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Non-modal drawer](../Drawer.md#non-modal-drawer)
- [Modal drawer](../Drawer.md#modal-drawer)
- [Resizing, motion and fallback](../Drawer.md#resizing-motion-and-fallback)

## Verification and acceptance

Use the supplied modal suite for modal drawers. For a non-modal drawer, check that the rest of the page stays operable. Test unsaved changes only for the editing variant and record the result of every supported dismissal. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Check modal and non-modal variants separately and verify background access and return focus. Automated checks can collect Background operability and focus destination. For agent-assisted review retain before and after observations. Human judgement: Can the person close the drawer and continue their original task?

- `DRAWER-01` · [Guide procedure and expected result](../Drawer.md#drawer-01)
- `DRAWER-02` · Press Enter and then Tab in the same drawer, then continue to the page action.  [Guide procedure and expected result](../Drawer.md#drawer-02)
- `DRAWER-03` · [Guide procedure and expected result](../Drawer.md#drawer-03)
- `DRAWER-04` · Test the visible control and modal Escape in separate runs; include the removed-opener case.  [Guide procedure and expected result](../Drawer.md#drawer-04)
- `DRAWER-05` · [Guide procedure and expected result](../Drawer.md#drawer-05)
- `DRAWER-06` · [Guide procedure and expected result](../Drawer.md#drawer-06)
- `DRAWER-07` · [Guide procedure and expected result](../Drawer.md#drawer-07)

- `DRAWER-08` · Use the verification sequence for `DRAWER-02` above.

- `DRAWER-09` · Use the verification sequence for `DRAWER-04` above.

Use the [manual and ACT procedures](../Drawer.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
