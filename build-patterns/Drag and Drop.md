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
  Scenario: Every movement, destination and position is available without dragging
    Given an ordered collection offers move controls as well as any pointer dragging
    When the tester follows this procedure: Move one item twice using a mouse click, then repeat on touch using taps. Compare with dragging if offered.
    Then Every movement, destination and position is available without dragging. Each route leaves the same result.

  @DRAG-AND-DROP-02
  Scenario: Focus stays on a useful control
    Given a reorderable list has a focused move control and known first and last positions
    When the tester follows this procedure: Tab to the item’s move control. Use Enter, then Space on a separate run. Move to each boundary and attempt another move.
    Then Focus stays on a useful control. Unavailable actions are exposed and do nothing. Visual and reading order agree after each move.

  @DRAG-AND-DROP-03
  Scenario: The item, action, destination and position are understandable
    Given a move can change an item’s position or group and the destination can be identified
    When the tester follows this procedure: Use a supported screen reader to find a move control, move the item and navigate the resulting list. Move to an empty group where supported.
    Then The item, action, destination and position are understandable. One concise result is announced where needed. The new order remains available to read.

  @DRAG-AND-DROP-04
  Scenario: An abandoned move leaves the accepted order intact
    Given the movement fixture can reject a drop or cancel a keyboard move before saving
    When the tester follows this procedure: Start a drag and release outside a valid destination. Repeat with any keyboard pickup and cancel controls. Simulate a failed save where applicable.
    Then An abandoned move leaves the accepted order intact. An unsuccessful save explains the outcome and the recovery route.

  @DRAG-AND-DROP-05
  Scenario: Move actions and focus remain visible
    Given the move controls remain available in layout alternatives and a baseline route exists
    When the tester follows this procedure: Enlarge text, then test narrow width and forced colours separately. Block scripts in another run.
    Then Move actions and focus remain visible. The content stays available and essential editing has a working fallback.

  @DRAG-AND-DROP-06
  Scenario: The chooser reaches the same outcome as dropping
    Given the upload variant offers a file picker and can reject an unsupported file
    When the tester follows this procedure: For file upload, choose a file without dropping it. Repeat with an invalid file and remove it.
    Then The chooser reaches the same outcome as dropping. File restrictions, errors and removal are usable without a gesture.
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
