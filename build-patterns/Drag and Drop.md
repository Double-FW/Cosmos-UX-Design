---
title: "Build Drag and Drop"
description: "Specify and verify the Drag and Drop pattern in the host interface."
---

# Build Drag and Drop

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Drag and Drop to accessible moves, reordering and alternatives to dragging. Offer drag and drop when direct manipulation helps people move or arrange items. Give people another way to achieve the same result. Someone using a touchscreen, a pointer with limited precision or a screen reader may be unable to hold an item and move it accurately.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L28) to select additional checks.

```gherkin
Feature: Drag and Drop

  @DRAG-AND-DROP-01
  Scenario: Move an item without dragging
    Given an ordered collection offers move controls as an alternative to pointer dragging
    When the person moves an item twice using clicks or taps on those controls
    Then every supported destination and position is available without dragging
    And the resulting order matches the equivalent drag operation

  @DRAG-AND-DROP-02
  Scenario Outline: Move an item up and continue from its control
    Given Accessibility review is third in a four-item list
    And focus is on the Move Accessibility review up button
    When the person presses <key>
    Then Accessibility review is second in the visual and document order
    And focus remains on that item's Move up button
    And a visible status identifies the item and its new position of 2 of 4
    And the status update is available to assistive technology

    Examples:
      | key   |
      | Enter |
      | Space |

  @DRAG-AND-DROP-03
  Scenario: Understand a move and its result
    Given an item can move to another position or group, including an empty group where supported
    When the person finds and activates its move control
    Then the control identifies the item and action and the destination is understandable
    And the resulting position is available in the list and announced concisely where needed

  @DRAG-AND-DROP-04
  Scenario: Cancel or recover from a move
    Given an item has an accepted position and a move can be cancelled or fail to save
    When the person drops it outside a valid destination or cancels a supported keyboard move
    Then the accepted order remains intact
    When saving a move fails
    Then feedback explains the outcome and how to recover

  @DRAG-AND-DROP-05
  Scenario: Move actions and focus remain visible
    Given the move controls remain available in layout alternatives and a baseline route exists
    When Enlarge text, then test narrow width and forced colours separately. Block scripts in another run.
    Then Move actions and focus remain visible. The content stays available and essential editing has a working fallback.

  @DRAG-AND-DROP-06
  Scenario: Choose a file without dropping it
    Given an upload offers both a file picker and drag and drop and states its file restrictions
    When the person chooses a supported file using the picker
    Then the upload reaches the same outcome as dropping that file
    When the person chooses an unsupported file
    Then the error and a way to remove the file are usable without a dragging gesture
```

## Retrieval pack

- [Markup](../Drag%20and%20Drop.md#markup) — which structure and relationships does the variant need?
- [Layout](../Drag%20and%20Drop.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Drag%20and%20Drop.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drag%20and%20Drop.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Drag%20and%20Drop.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Move or reorder](../Drag%20and%20Drop.md#move-or-reorder)
- [Cancel or recover](../Drag%20and%20Drop.md#cancel-or-recover)
- [Keep a usable baseline](../Drag%20and%20Drop.md#keep-a-usable-baseline)

## Verification and acceptance

Run the click or tap alternative independently from keyboard operation. Apply the file-picker case only to file-drop variants. Record the source, destination, order and resulting state after cancel or retry. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Move, reorder, cancel and undo using keyboard and a single pointer without dragging and check resulting order and feedback. Automated checks can collect Item order and status after move or cancel. For agent-assisted review retain before and after observations. Human judgement: Can the person predict the destination and recover from a wrong move?

- `DRAG-AND-DROP-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drag%20and%20Drop.md#L152)
- `DRAG-AND-DROP-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drag%20and%20Drop.md#L153)
- `DRAG-AND-DROP-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drag%20and%20Drop.md#L154)
- `DRAG-AND-DROP-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drag%20and%20Drop.md#L155)
- `DRAG-AND-DROP-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drag%20and%20Drop.md#L156)
- `DRAG-AND-DROP-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drag%20and%20Drop.md#L157)

Use the [manual and ACT procedures](../Drag%20and%20Drop.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
