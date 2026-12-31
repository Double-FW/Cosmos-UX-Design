---
title: "Drag and Drop"
description: "Help people move, reorder or drop items with controls they can use without dragging."
---

# Drag and Drop

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Kanban boards](#kanban-boards)
  - [Image croppers](#image-croppers)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Offer drag and drop when direct manipulation helps people move or arrange items. Give people another way to achieve the same result. Someone using a touchscreen, a pointer with limited precision or a screen reader may be unable to hold an item and move it accurately.

| User task | Control that works without dragging |
| --- | --- |
| Reorder a short list | Use ‘Move up’ and ‘Move down’ buttons. For a long list, offer a way to choose a position directly. |
| Move a card to another group | Offer ‘Move to’ with a choice of destinations and, where order matters, a position within the destination. |
| Place or resize an object | Offer directional controls, presets or labelled fields for coordinates or dimensions, as appropriate to the task. |
| Add files | Provide a labelled native file input. Keep the same file rules for the chooser and drop area. |

WCAG 2.2 [2.5.7 Dragging Movements](https://www.w3.org/TR/WCAG22/#dragging-movements) (Level AA) requires functionality that uses dragging to be achievable with a single pointer without dragging, except when dragging is essential or when the functionality is determined by the user agent and the author has left it unchanged. Check [2.1.1 Keyboard](https://www.w3.org/TR/WCAG22/#keyboard) (Level A) separately. A button can support both routes.

<span id="recommended-markup"></span>

## Markup

Use an ordered list for a sequence and give each group a descriptive heading. Use native buttons for relative moves and a labelled select or other standard form control for named destinations. Name each action for its item, such as ‘Move Accessibility review up’. Keep the visible action words in the accessible name.

Keep the document order in step with the visual order after a move. Move the item in the DOM or re-render the list from the updated order. Use normal list, heading and control semantics. See [Layout](../../practices/layout.md#visual-order-versus-source-order).

Keep a visible status region available for brief outcomes such as ‘Accessibility review moved to position 1 of 3’. Announce the result once after the change is accepted. See [Notifications and Status Messages](../notifications-and-status-messages/guide.md#persistent-inline-feedback).

<span id="recommended-layout"></span>

## Layout

Put move controls with the item or in an obvious action menu. Give the controls enough space to be operated by touch. Keep them available without hover and at narrow widths. See [Call to Action](../call-to-action/guide.md#give-pointer-users-room-to-activate-the-action).

Use text, a border or an insertion line to show where an item will go. Distinguish the proposed destination from keyboard focus and committed selection. Check those cues in forced colours and at high zoom. Keep scrolling and page zoom usable and avoid motion that obscures the result.

<span id="recommended-behaviour"></span>

## Behaviour

### Move or reorder

Offer the same valid destinations and results through drag, keyboard and click or tap. Make currently unavailable positions clear. For a long list or a distant destination, provide a direct move so people can reach it without repeating many steps.

Keep focus on the control associated with the moved item when it remains available. Restore it after moving or re-rendering the item if the browser loses it. If the original control disappears, choose a logical visible target, such as the moved item’s action control in the new group. See [Focus](../../practices/focus.md#focus-indication).

### Cancel or recover

Show a preview while dragging and commit on a valid drop. Cancel when the pointer operation is interrupted or released outside a valid destination. If there is a keyboard pickup mode, explain how to cancel it and restore the previous order on cancellation. Provide Undo where a mistaken move would be difficult to correct.

If the move saves remotely, distinguish pending, accepted and failed states. After a failure, preserve or restore a coherent order, explain what happened and allow retry. Keep the order, permissions and destination rules the same whichever input method started the move.

### Keep a usable baseline

Use native controls as the baseline and add drag only when the enhancement is ready. Where ordering is essential to the service, provide server-backed move actions or a working alternative if JavaScript is blocked. A file chooser should remain available when a drop area cannot initialise. See [Progressive Enhancement](../../practices/progressive-enhancement.md).

### Image croppers

Use an image cropper to choose the region of an image to retain, before applying an edit. Identify the source image and crop purpose (for example, square profile picture); explain any required aspect ratio, minimum size and output dimensions. Label the crop controls by operation and direction. Show the crop boundary and preview with meaningful contrast and more than colour alone. Provide numeric or otherwise understandable values for crop position and size (with units, origin and image bounds); where zoom, rotation or flipping are offered, expose current values and the resulting orientation. Give the preview an appropriate accessible description of the image and crop geometry, without claiming that geometry alone communicates visual content.

Offer equivalent ways to move and resize the crop and select aspect ratio without dragging: keyboard-operable labelled controls and a single-pointer click or tap route such as discrete movement/resize buttons or editable position and size fields. This separates the keyboard contract from WCAG 2.2 [Dragging Movements](https://www.w3.org/TR/WCAG22/#dragging-movements) (2.5.7, Level AA, subject to its exceptions). Do not rely on pinch, precise handles or pointer-only gestures. Keep the crop region within valid image bounds; explain limits, disabled adjustments and aspect-ratio constraints. Synchronise numerical controls, visible boundary and preview after each adjustment, keeping focus visible and the current value readable without excessive announcements. At enlargement, allow controls and preview to reflow without obscuring the essential editing route.

Keep changes as a preview until Apply or Save crop is explicitly chosen. Provide Reset to the documented starting crop and Cancel without changing the accepted image. Preserve the original where supported or disclose irreversible replacement before commitment; use [Undo and redo](../../journeys/saving-and-resuming-a-task/guide.md#undo-and-redo) when reversible. Ensure the preview and actual output use the same image orientation, crop coordinates and dimensions. On failure retain the editable crop and previous accepted image; distinguish processing from completed replacement. A non-visual user may need accessible image descriptions, a meaningful preset, an uncropped option or assistance with subjective framing; validate the actual task outcome rather than assuming numeric controls provide equivalent artistic judgement. Test all offered transformations, output geometry and alternative routes with representative users.

### Kanban boards

Use a Kanban board to organise identifiable records into named meaningful workflow stages. Use headings and ordered lists (if position matters) or unordered lists within stages, and expose each card identity, state and relevant ownership. Provide independent named card actions in ordinary reading and tab order; a visual board does not itself require grid semantics. Explain the allowed stage transitions and distinguish changing stage from changing position within a stage.

For every supported drag action provide independently operable keyboard and single-pointer click or tap alternatives: a named Move to action with valid destinations, including empty groups, and position controls when order matters. Show the intended record, destination and any constraints before a significant move, with cancellation. Do not silently assign or complete work just by focusing or selecting a card. Check authority and current record version when committing. Give concise feedback about the actual recorded stage and position, distinguishing a pending move from confirmed, failed or uncertain results. Restore or reconcile state after failure and offer correction; return focus to the moved card or a logical surviving control. Keep headings, counts and card identity aligned with the actual stage; at narrow widths provide an equivalent list or stage view with the same essential moves. Test representative board operations both with and without dragging.

<span id="reference-implementation"></span>

## Build this pattern

[Build Drag and Drop from the prompt and acceptance scenarios](build.md).


### Reorder a list without dragging

This vanilla HTML and JavaScript example shows the controls that make a reorder available without dragging. The order is local and resets on reload. The list stays readable when scripts are blocked. Use a server-backed equivalent for required editing. If you add a drag handle, route a valid drop through the same ordering and feedback logic.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drag%20and%20Drop.md#L69-L138)

At a boundary, an unavailable button stays focusable and exposes `aria-disabled="true"`. The handler also guards against activation. This lets someone keep their place after a move and choose the opposite direction. A production design should give this state a clear visual treatment.

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="testing-notes"></span>

Use a list with at least three items, plus an empty destination if items can move between groups. For image croppers use the synthetic image fixture in check 08 instead. Record the browser, device, input and assistive technology used.

| Method and action | Expected result |
| --- | --- |
| <span id="drag-and-drop-01"></span> Move one item twice using a mouse click, then repeat on touch using taps. Compare with dragging if offered. | Every movement, destination and position is available without dragging. Each route leaves the same result. |
| <span id="drag-and-drop-02"></span> Tab to the item’s move control. Use Enter, then Space on a separate run. Move to each boundary and attempt another move. | Focus stays on a useful control. Unavailable actions are exposed and do nothing. Visual and reading order agree after each move. |
| <span id="drag-and-drop-03"></span> Use a supported screen reader to find a move control, move the item and navigate the resulting list. Move to an empty group where supported. | The item, action, destination and position are understandable. One concise result is announced where needed. The new order remains available to read. |
| <span id="drag-and-drop-04"></span> Start a drag and release outside a valid destination. Repeat with any keyboard pickup and cancel controls. Simulate a failed save where applicable. | An abandoned move leaves the accepted order intact. An unsuccessful save explains the outcome and the recovery route. |
| <span id="drag-and-drop-05"></span> Enlarge text, then test narrow width and forced colours separately. Block scripts in another run. | Move actions and focus remain visible. The content stays available and essential editing has a working fallback. |
| <span id="drag-and-drop-06"></span> For file upload, choose a file without dropping it. Repeat with an invalid file and remove it. | The chooser reaches the same outcome as dropping. File restrictions, errors and removal are usable without a gesture. |
| <span id="drag-and-drop-08"></span> Use a synthetic known-size image; compare input routes, geometry, orientation, reset, cancel, actual output, failure, zoom and reflow; assess subjective framing support separately. | The same supported crop can be produced without dragging, and accepted image state matches the deliberate action. |
| <span id="drag-and-drop-09"></span> Test named stage and card semantics, empty destinations, keyboard and pointer alternatives, order, permission, cancelled/failed move and reflow. | Equivalent routes reach the same permitted state; actual stage and focus remain clear. |

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Visible label is part of accessible name (2ee8b8)](../../qa/w3c-act/2ee8b8.md)

## Sources

- [W3C: Understanding Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
- [W3C: Understanding Keyboard](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- [Atlassian Design: Pragmatic drag and drop accessibility guidelines](https://atlassian.design/components/pragmatic-drag-and-drop/accessibility-guidelines/)
- [GOV.UK Design System: File upload](https://design-system.service.gov.uk/components/file-upload/)
- [ACCESSIBILITY.md: Touch and pointer accessibility guidance](https://github.com/mgifford/ACCESSIBILITY.md/blob/main/examples/TOUCH_POINTER_ACCESSIBILITY_BEST_PRACTICES.md)
- [2.5.7 Dragging Movements](https://www.w3.org/TR/WCAG22/#dragging-movements)
- [2.1.1 Keyboard](https://www.w3.org/TR/WCAG22/#keyboard)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Visible label is part of accessible name (2ee8b8)](https://www.w3.org/WAI/standards-guidelines/act/rules/2ee8b8/proposed/)
