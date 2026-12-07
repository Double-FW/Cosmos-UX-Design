---
title: "Build Tooltips"
description: "Specify and verify the Tooltips pattern in the host interface."
---

# Build Tooltips

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Tooltips to provide brief, non-interactive supplementary information without hiding labels. A tooltip is a brief, non-interactive text description associated with a trigger. It can appear when a person points to the trigger or moves keyboard focus to it. It does not take focus and cannot contain controls, links, forms or other content that a person needs to operate.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L22) to select additional checks.

```gherkin
Feature: Tooltips

  @TOOLTIPS-01
  Scenario: Neither tooltip is visible or encountered as a separate item
    Given two independent tooltip triggers are present with focus and pointer elsewhere
    When the tester follows this procedure: Load the page with the pointer and keyboard focus away from both triggers. Browse the page with a screen reader and check its separate reading order.
    Then Neither tooltip is visible or encountered as a separate item. Trigger names and essential information remain available.

  @TOOLTIPS-02
  Scenario: The trigger keeps its own name and is associated with the supplemental description
    Given a named trigger has a supplemental accessible description
    When the tester follows this procedure: In separate runs, Tab to the trigger and reach it with the screen reader’s browse cursor if supported. Listen and inspect the trigger’s computed name and description.
    Then The trigger keeps its own name and is associated with the supplemental description. Verify that the description is available using the supported screen reader’s normal reading or focus commands. Browse-cursor navigation may expose the description without opening the visual tooltip.

  @TOOLTIPS-03
  Scenario: The tooltip opens, stays visible over either area without timing out, and closes when the pointer leaves both
    Given a tooltip trigger can be hovered with keyboard focus elsewhere
    When the tester follows this procedure: With focus elsewhere, hover the trigger. Move the pointer onto the tooltip and back, pause to read it, then move away from both.
    Then The tooltip opens, stays visible over either area without timing out, and closes when the pointer leaves both.

  @TOOLTIPS-04
  Scenario: The tooltip opens on focus
    Given a named tooltip trigger is reachable by Tab and the pointer is elsewhere
    When the tester follows this procedure: With the pointer away, Tab to the trigger. Press Escape while it has focus, wait, then Tab away. Repeat without pressing Escape.
    Then The tooltip opens on focus. Escape closes it without moving focus or reopening it while focus stays put. Moving focus away closes an open tooltip. Tab does not stop on the tooltip or its contents.

  @TOOLTIPS-05
  Scenario: The tooltip stays visible while focus still calls for it
    Given the same trigger can be hovered and focused independently
    When the tester follows this procedure: Focus a trigger and then hover it. Move the pointer away while keeping focus there. In a separate run, hover the trigger with focus elsewhere and press Escape without moving the pointer.
    Then The tooltip stays visible while focus still calls for it. Escape dismisses the hovered tooltip without moving the pointer or focus, and the tooltip stays closed until the opening condition changes.

  @TOOLTIPS-06
  Scenario: When the second tooltip opens, it replaces the first
    Given two triggers can be activated in either keyboard or pointer order
    When the tester follows this procedure: Keep focus on the first trigger while hovering the second. Repeat by hovering the first trigger and using the keyboard to focus the second.
    Then When the second tooltip opens, it replaces the first. Keyboard focus remains where the person put it.

  @TOOLTIPS-07
  Scenario: The primary action works without an extra tap or gesture
    Given a trigger has a primary action usable on a touchscreen
    When the tester follows this procedure: On a touchscreen, tap a trigger with a primary action. If the product also shows a tooltip on touch, open it and tap outside, then repeat by activating another element. Test voice activation where supported.
    Then The primary action works without an extra tap or gesture. Any touch tooltip closes on outside tap or activation of another element. Supplemental information that matters has a usable route.

  @TOOLTIPS-08
  Scenario: While its opening condition holds, the tooltip stays associated with its trigger and its text remains readable without clipping or
    Given an open tooltip is near a viewport edge and contains enough text to wrap
    When the tester follows this procedure: Open a tooltip and check it after scrolling, zooming, resizing and rotating the supported viewport. Check enlarged text and line spacing separately.
    Then While its opening condition holds, the tooltip stays associated with its trigger and its text remains readable without clipping or overlap.

  @TOOLTIPS-09
  Scenario: Text meets the contrast thresholds in Layout
    Given a tooltip is shown in each supported theme and uses any optional animation
    When the tester follows this procedure: Measure text contrast in the default theme and other supported themes. Repeat the visual checks in forced colours and with reduced motion.
    Then Text meets the contrast thresholds in Layout. Text and any essential boundary remain distinguishable in forced colours, and the tooltip works without non-essential animation.

  @TOOLTIPS-10
  Scenario: The control’s name and all essential task information remain available
    Given the primary label and action are available in the baseline
    When the tester follows this procedure: Disable scripts or the enhancement where feasible.
    Then The control’s name and all essential task information remain available.
```

## Retrieval pack

- [Markup](../Tooltips.md#markup) — which structure and relationships does the variant need?
- [Layout](../Tooltips.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Tooltips.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Tooltips.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Tooltips.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Use the Cosmos pointer, keyboard and description cases. Check the trigger’s computed description separately from whether an independently navigable tooltip appears in the reading order, then verify the interaction on supported screen readers. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Run Cosmos hover/focus, Escape, description, touch and layout cases and apply field-label checks only to a relevant field trigger. Automated checks can collect Computed description, focus, Escape and visibility. For agent-assisted review retain before and after observations. Human judgement: Can a participant discover supplemental information and use the trigger without needing the tooltip?

- `TOOLTIPS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/a1597c4e14cb8bac2755e6ab122f51c410f2620b/Tooltips.md#L87)
- `TOOLTIPS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/a1597c4e14cb8bac2755e6ab122f51c410f2620b/Tooltips.md#L88)
- `TOOLTIPS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/a1597c4e14cb8bac2755e6ab122f51c410f2620b/Tooltips.md#L89)
- `TOOLTIPS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/a1597c4e14cb8bac2755e6ab122f51c410f2620b/Tooltips.md#L90)
- `TOOLTIPS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/a1597c4e14cb8bac2755e6ab122f51c410f2620b/Tooltips.md#L91)
- `TOOLTIPS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/a1597c4e14cb8bac2755e6ab122f51c410f2620b/Tooltips.md#L92)
- `TOOLTIPS-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/a1597c4e14cb8bac2755e6ab122f51c410f2620b/Tooltips.md#L93)
- `TOOLTIPS-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/a1597c4e14cb8bac2755e6ab122f51c410f2620b/Tooltips.md#L94)
- `TOOLTIPS-09` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/a1597c4e14cb8bac2755e6ab122f51c410f2620b/Tooltips.md#L95)
- `TOOLTIPS-10` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/a1597c4e14cb8bac2755e6ab122f51c410f2620b/Tooltips.md#L96)

The imported procedures are preserved in the owning guide. Use this crosswalk when reading older trial records. Imported keyboard-focus and screen-reader browse commands have distinct expectations. The guide’s focus scenario governs visual opening.

| Imported case | Build scenarios | Former step IDs |
| --- | --- | --- |
| 1 · Screen reader and hidden state | 01, 02 | 11–13 |
| 2 · Mouse visibility | 03 | 14–16 |
| 3 · Keyboard and Escape | 04, 05 | 17–19 |
| 4 · Single tooltip | 06 | 20–22 |
| 5 · Touch | 07 | 23–24 |
| 6 · Contrast and visibility | 08, 09 | 25–27 |

Use the [manual and ACT procedures](../Tooltips.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
