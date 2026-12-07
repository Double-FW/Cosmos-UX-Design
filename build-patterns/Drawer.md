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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L23) to select additional checks.

```gherkin
Feature: Drawer

  @DRAWER-01
  Scenario: The opener identifies the task and any disclosure state matches visibility
    Given a closed drawer has a named opener and the variant under test is identified
    When the tester follows this procedure: Starting closed, find and activate the opener with Enter, Space and touch in separate runs. Inspect the accessibility tree before and after opening.
    Then The opener identifies the task and any disclosure state matches visibility. Closed controls are absent from the tab order and reading order. Opening exposes the drawer name or visible heading.

  @DRAWER-02
  Scenario: Focus follows the documented order
    Given a non-modal drawer is open beside an independently usable page action
    When the tester follows this procedure: For a non-modal drawer, open it and Tab and Shift+Tab between drawer and page. Browse both with a screen reader and use a page control with a pointer.
    Then Focus follows the documented order. The page remains available and no focused control is obscured by the drawer.

  @DRAWER-03
  Scenario: Focus starts at a useful place in the named dialog
    Given a modal drawer has a meaningful initial target and the page behind it has an action
    When the tester follows this procedure: For a modal drawer, open it and check initial focus and announcement. Tab and Shift+Tab through the drawer. Attempt to use the underlying page with a screen reader and pointer.
    Then Focus starts at a useful place in the named dialog. Page content is inactive across input methods.

  @DRAWER-04
  Scenario: Dismissal is available without a gesture or backdrop click
    Given the drawer can reopen after closing and the modal fixture can remove its opener
    When the tester follows this procedure: Close via the visible control. For a modal drawer, repeat with Escape and check the result when the opener is removed. For a custom non-modal drawer, test any additional dismissal it offers.
    Then Dismissal is available without a gesture or backdrop click. Focus returns to an appropriate visible target when the focused content is removed.

  @DRAWER-05
  Scenario: Each action has the stated effect
    Given an editing drawer has unsaved changes and offers Apply and Cancel
    When the tester follows this procedure: If the drawer edits information, try Apply, Cancel and any other dismissal separately with unsaved changes.
    Then Each action has the stated effect. No dismissal unexpectedly applies or loses changes.

  @DRAWER-06
  Scenario: Drawer content and controls remain reachable
    Given an open drawer contains enough content to scroll to a final action
    When the tester follows this procedure: Increase text size, then separately test reflow at a width equivalent to 320 CSS pixels for vertically scrolling content. Scroll to the last action with the keyboard and cross any layout breakpoint with the drawer open.
    Then Drawer content and controls remain reachable. Fixed content does not obscure focus. The layout preserves entered information and uses the correct focus and page-availability rules.

  @DRAWER-07
  Scenario: Boundaries and focus remain identifiable, the drawer works without non-essential motion, and a usable baseline remains
    Given a drawer has a working baseline route and uses state cues in the enhanced view
    When the tester follows this procedure: Repeat with forced colours and reduced motion, then block scripts and reload.
    Then Boundaries and focus remain identifiable, the drawer works without non-essential motion, and a usable baseline remains.
```

## Retrieval pack

- [Markup](../Drawer.md#markup) — which structure and relationships does the variant need?
- [Layout](../Drawer.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Drawer.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drawer.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Drawer.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Non-modal drawer](../Drawer.md#non-modal-drawer)
- [Modal drawer](../Drawer.md#modal-drawer)
- [Resizing, motion and fallback](../Drawer.md#resizing-motion-and-fallback)

## Verification and acceptance

Use the supplied modal suite for modal drawers. For a non-modal drawer, check that the rest of the page stays operable. Test unsaved changes only for the editing variant and record the result of every supported dismissal. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Check modal and non-modal variants separately and verify background access and return focus. Automated checks can collect Background operability and focus destination. For agent-assisted review retain before and after observations. Human judgement: Can the person close the drawer and continue their original task?

- `DRAWER-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drawer.md#L126)
- `DRAWER-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drawer.md#L127)
- `DRAWER-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drawer.md#L128)
- `DRAWER-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drawer.md#L129)
- `DRAWER-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drawer.md#L130)
- `DRAWER-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drawer.md#L131)
- `DRAWER-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drawer.md#L132)

Use the [manual and ACT procedures](../Drawer.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
