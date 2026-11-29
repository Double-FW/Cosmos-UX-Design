---
title: "Build Tooltips"
description: "Specify and verify the Tooltips pattern in the host interface."
---

# Build Tooltips

## Standalone build prompt

Build Tooltips to provide brief, non-interactive supplementary information without hiding labels. A tooltip is a brief, non-interactive text description associated with a trigger. It can appear when a person points to the trigger or moves keyboard focus to it. It does not take focus and cannot contain controls, links, forms or other content that a person needs to operate.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L22) to select additional checks.

```gherkin
Feature: Tooltips

  @TOOLTIPS-01
  Scenario: Neither tooltip is visible or encountered as a separate item
    Given the host offers the applicable Tooltips variant
    When the tester follows this procedure: Load the page with the pointer and keyboard focus away from both triggers. Browse the page with a screen reader and check its separate reading order.
    Then Neither tooltip is visible or encountered as a separate item. Trigger names and essential information remain available.

  @TOOLTIPS-02
  Scenario: The trigger keeps its own name and is associated with the supplemental description
    Given the host offers the applicable Tooltips variant
    When the tester follows this procedure: In separate runs, Tab to the trigger and reach it with the screen reader’s browse cursor if supported. Listen and inspect the trigger’s computed name and description.
    Then The trigger keeps its own name and is associated with the supplemental description. Verify that the description is available using the supported screen reader’s normal reading or focus commands. Browse-cursor navigation may expose the description without opening the visual tooltip.

  @TOOLTIPS-03
  Scenario: The tooltip opens, stays visible over either area without timing out, and closes when the pointer leaves both
    Given the host offers the applicable Tooltips variant
    When the tester follows this procedure: With focus elsewhere, hover the trigger. Move the pointer onto the tooltip and back, pause to read it, then move away from both.
    Then The tooltip opens, stays visible over either area without timing out, and closes when the pointer leaves both.

  @TOOLTIPS-04
  Scenario: The tooltip opens on focus
    Given the host offers the applicable Tooltips variant
    When the tester follows this procedure: With the pointer away, Tab to the trigger. Press Escape while it has focus, wait, then Tab away. Repeat without pressing Escape.
    Then The tooltip opens on focus. Escape closes it without moving focus or reopening it while focus stays put. Moving focus away closes an open tooltip. Tab does not stop on the tooltip or its contents.

  @TOOLTIPS-05
  Scenario: The tooltip stays visible while focus still calls for it
    Given the host offers the applicable Tooltips variant
    When the tester follows this procedure: Focus a trigger and then hover it. Move the pointer away while keeping focus there. In a separate run, hover the trigger with focus elsewhere and press Escape without moving the pointer.
    Then The tooltip stays visible while focus still calls for it. Escape dismisses the hovered tooltip without moving the pointer or focus, and the tooltip stays closed until the opening condition changes.

  @TOOLTIPS-06
  Scenario: When the second tooltip opens, it replaces the first
    Given the host offers the applicable Tooltips variant
    When the tester follows this procedure: Keep focus on the first trigger while hovering the second. Repeat by hovering the first trigger and using the keyboard to focus the second.
    Then When the second tooltip opens, it replaces the first. Keyboard focus remains where the person put it.

  @TOOLTIPS-07
  Scenario: The primary action works without an extra tap or gesture
    Given the host offers the applicable Tooltips variant
    When the tester follows this procedure: On a touchscreen, tap a trigger with a primary action. If the product also shows a tooltip on touch, open it and tap outside, then repeat by activating another element. Test voice activation where supported.
    Then The primary action works without an extra tap or gesture. Any touch tooltip closes on outside tap or activation of another element. Supplemental information that matters has a usable route.

  @TOOLTIPS-08
  Scenario: While its opening condition holds, the tooltip stays associated with its trigger and its text remains readable without clipping or
    Given the host offers the applicable Tooltips variant
    When the tester follows this procedure: Open a tooltip and check it after scrolling, zooming, resizing and rotating the supported viewport. Check enlarged text and line spacing separately.
    Then While its opening condition holds, the tooltip stays associated with its trigger and its text remains readable without clipping or overlap.

  @TOOLTIPS-09
  Scenario: Text meets the contrast thresholds in Recommended layout
    Given the host offers the applicable Tooltips variant
    When the tester follows this procedure: Measure text contrast in the default theme and other supported themes. Repeat the visual checks in forced colours and with reduced motion.
    Then Text meets the contrast thresholds in Recommended layout. Text and any essential boundary remain distinguishable in forced colours, and the tooltip works without non-essential animation.

  @TOOLTIPS-10
  Scenario: The control’s name and all essential task information remain available
    Given the host offers the applicable Tooltips variant
    When the tester follows this procedure: Disable scripts or the enhancement where feasible.
    Then The control’s name and all essential task information remain available.

  @TOOLTIPS-11
  Scenario: **Using a screen reader, navigate through the page without interacting with the trigger element to ensure the tooltip content is n
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Using a screen reader, navigate through the page without interacting with the trigger element to ensure the tooltip content is not announced in its default state.**

  @TOOLTIPS-12
  Scenario: **Focus on the trigger element using the keyboard or the screen reader’s virtual cursor.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Focus on the trigger element using the keyboard or the screen reader’s virtual cursor.**

  @TOOLTIPS-13
  Scenario: **Confirm that the screen reader announces the tooltip’s presence and content.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Confirm that the screen reader announces the tooltip’s presence and content.**

  @TOOLTIPS-14
  Scenario: **Hover the mouse over the trigger element and verify that the tooltip becomes visible.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Hover the mouse over the trigger element and verify that the tooltip becomes visible.**

  @TOOLTIPS-15
  Scenario: **Move the cursor from the trigger element to the tooltip and back without the tooltip hiding.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Move the cursor from the trigger element to the tooltip and back without the tooltip hiding.**

  @TOOLTIPS-16
  Scenario: **Move the cursor away from both the trigger element and the tooltip, ensuring the tooltip hides.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Move the cursor away from both the trigger element and the tooltip, ensuring the tooltip hides.**

  @TOOLTIPS-17
  Scenario: **Tab to focus the trigger element and verify that the tooltip becomes visible.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Tab to focus the trigger element and verify that the tooltip becomes visible.**

  @TOOLTIPS-18
  Scenario: **While the tooltip is visible, press the escape key and check that it hides.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **While the tooltip is visible, press the escape key and check that it hides.**

  @TOOLTIPS-19
  Scenario: **Tab away from the trigger element to another focusable element and ensure the tooltip hides.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Tab away from the trigger element to another focusable element and ensure the tooltip hides.**

  @TOOLTIPS-20
  Scenario: **Activate a tooltip by hovering or focusing on a trigger element.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Activate a tooltip by hovering or focusing on a trigger element.**

  @TOOLTIPS-21
  Scenario: **Without dismissing the first tooltip, activate another tooltip by hovering or focusing on a different trigger element.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Without dismissing the first tooltip, activate another tooltip by hovering or focusing on a different trigger element.**

  @TOOLTIPS-22
  Scenario: **Verify that the first tooltip hides when the second tooltip becomes visible.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Verify that the first tooltip hides when the second tooltip becomes visible.**

  @TOOLTIPS-23
  Scenario: **On a touchscreen device, tap on an element with an attached tooltip to verify the primary action of the element is executed with
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **On a touchscreen device, tap on an element with an attached tooltip to verify the primary action of the element is executed without displaying the tooltip.**

  @TOOLTIPS-24
  Scenario: **If a tooltip is displayed (e.g., after a long press), tapping outside the tooltip or on another element hides the tooltip.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **If a tooltip is displayed (e.g., after a long press), tapping outside the tooltip or on another element hides the tooltip.**

  @TOOLTIPS-25
  Scenario: **Verify the tooltip content meets the minimum contrast ratio requirements against its background.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Verify the tooltip content meets the minimum contrast ratio requirements against its background.**

  @TOOLTIPS-26
  Scenario: **Test the tooltip’s visibility and readability during scrolling, zooming in, resizing the window, or rotating the device.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Test the tooltip’s visibility and readability during scrolling, zooming in, resizing the window, or rotating the device.**

  @TOOLTIPS-27
  Scenario: **Enable high contrast mode and ensure the tooltip content remains visible and readable.**
    Given the host offers the applicable Tooltips variant
    When the person browses or operates the applicable variant
    Then **Enable high contrast mode and ensure the tooltip content remains visible and readable.**
```

## Retrieval pack

- [Markup](../Tooltips.md#recommended-markup) — which structure and relationships does the variant need?
- [Layout](../Tooltips.md#recommended-layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Tooltips.md#recommended-behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Tooltips.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Run Cosmos hover/focus, Escape, description, touch and layout cases and apply field-label checks only to a relevant field trigger. Automated checks can collect Computed description, focus, Escape and visibility. For agent-assisted review retain before and after observations. Human judgement: Can a participant discover supplemental information and use the trigger without needing the tooltip?

- `TOOLTIPS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L82)
- `TOOLTIPS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L83)
- `TOOLTIPS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L84)
- `TOOLTIPS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L85)
- `TOOLTIPS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L86)
- `TOOLTIPS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L87)
- `TOOLTIPS-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L88)
- `TOOLTIPS-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L89)
- `TOOLTIPS-09` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L90)
- `TOOLTIPS-10` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L91)
- `TOOLTIPS-11` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L123)
- `TOOLTIPS-12` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L124)
- `TOOLTIPS-13` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L125)
- `TOOLTIPS-14` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L140)
- `TOOLTIPS-15` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L141)
- `TOOLTIPS-16` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L142)
- `TOOLTIPS-17` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L156)
- `TOOLTIPS-18` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L157)
- `TOOLTIPS-19` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L158)
- `TOOLTIPS-20` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L172)
- `TOOLTIPS-21` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L173)
- `TOOLTIPS-22` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L174)
- `TOOLTIPS-23` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L188)
- `TOOLTIPS-24` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L189)
- `TOOLTIPS-25` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L203)
- `TOOLTIPS-26` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L204)
- `TOOLTIPS-27` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#L205)

Use the [manual and ACT procedures](../Tooltips.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
