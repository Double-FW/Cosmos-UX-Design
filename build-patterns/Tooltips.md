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
  Scenario: Keep tooltips closed until requested
    Given two tooltip triggers are present with keyboard focus and pointer elsewhere
    When the page loads and the person reads through it
    Then neither tooltip is visible or encountered as a separate item
    And trigger names and essential information remain available

  @TOOLTIPS-02
  Scenario: Read a trigger and its description
    Given a named trigger has a supplemental accessible description
    When the person reaches the trigger by keyboard or supported screen reader navigation
    Then its own name remains distinct from its associated description
    And the description is available using the supported screen reader's normal commands
    And reading by browse cursor may expose the description without opening the visual tooltip

  @TOOLTIPS-03
  Scenario: Read a tooltip with a pointer
    Given a tooltip trigger can be hovered and keyboard focus is elsewhere
    When the person moves the pointer onto the trigger and then onto the tooltip
    Then the tooltip opens and stays visible over either area without timing out
    When the person moves the pointer away from both areas
    Then the tooltip closes

  @TOOLTIPS-04
  Scenario: Open and dismiss a tooltip with a keyboard
    Given a tooltip trigger is reachable by Tab and the pointer is elsewhere
    When the person tabs to the trigger
    Then the tooltip opens without moving focus
    When the person presses Escape
    Then the tooltip closes and stays closed while the same focus condition remains
    When the person moves focus away without dismissing an open tooltip
    Then it closes and Tab does not stop on the tooltip or its contents

  @TOOLTIPS-05
  Scenario: Resolve overlapping hover and focus
    Given the same trigger can be hovered and focused independently
    When the person focuses it, hovers over it and then moves the pointer away while retaining focus
    Then the tooltip remains visible while focus still calls for it
    When the tooltip is open on hover with focus elsewhere and the person presses Escape
    Then it closes without moving pointer or focus and stays closed until the opening condition changes

  @TOOLTIPS-06
  Scenario: Open a second tooltip
    Given two tooltip triggers can be reached by keyboard or pointer
    When the person opens the second tooltip while the first is visible
    Then the second replaces the first and keyboard focus stays where the person placed it

  @TOOLTIPS-07
  Scenario: Use a tooltip trigger on touch
    Given a trigger has a primary action usable on a touchscreen
    When the person taps the trigger
    Then the primary action works without an extra tap or gesture
    And important supplemental information has a usable touch-accessible route
    When a supported touch tooltip is shown and the person taps outside or activates another element
    Then the tooltip closes

  @TOOLTIPS-08
  Scenario: Keep an open tooltip readable
    Given an open tooltip is near a viewport edge and its text wraps
    When the person scrolls, zooms, resizes or rotates the supported viewport while its opening condition holds
    Then the tooltip remains associated with its trigger and its text is readable without clipping or overlap

  @TOOLTIPS-09
  Scenario: Read a tooltip with display preferences
    Given a tooltip is available in supported themes and may use optional animation
    When the person views it in forced colours or with reduced motion
    Then text and any essential boundary remain distinguishable and the tooltip works without non-essential animation
    And text meets the contrast thresholds in the layout guidance

  @TOOLTIPS-10
  Scenario: Use the trigger without enhancement
    Given the primary label and action are available in the baseline
    When the person opens the page without scripts or tooltip enhancement
    Then the control's name and all essential task information remain available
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
