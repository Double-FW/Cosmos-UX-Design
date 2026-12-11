---
title: "Build Mega Menu"
description: "Specify and verify the Mega Menu pattern in the host interface."
---

# Build Mega Menu

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Mega Menu to organise groups of navigation links in expandable panels. Use a mega menu when people need to browse several groups of destinations from a site’s main navigation. A panel can show multiple groups at once, provided people can follow their order with a keyboard or screen reader. For a simpler site hierarchy, see Site Menus.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L11) to select additional checks.

```gherkin
Feature: Mega Menu

  @MEGA-MENU-01
  Scenario: Open one navigation group at a time
    Given two named navigation groups are closed and each has a disclosure button
    When the person focuses the first button and presses Enter or Space
    Then its panel opens, the button exposes its expanded state and a visible cue indicates that it is open
    And its links follow the trigger in keyboard order
    When the person opens the second group
    Then the first panel closes and its links leave the keyboard and screen reader navigation order
    And only the second panel is open

  @MEGA-MENU-02
  Scenario: The open panel closes in both cases
    Given one panel is open and the navigation has another independently focusable control
    When the person presses Escape while focus is on a link inside the panel
    Then the panel closes and focus returns to its opener

  @MEGA-MENU-07
  Scenario: Preserve focus on another navigation control when dismissing
    Given a panel is open and focus has moved to another usable navigation control
    When the person presses Escape
    Then the panel closes and focus stays on that navigation control.

  @MEGA-MENU-03
  Scenario: Leave an open menu
    Given a menu panel is open and the page has other focusable controls
    When the person tabs out of the navigation or clicks a control outside it
    Then the panel closes and the person's new focus destination remains usable
    When a supported dismissal would hide the currently focused link
    Then focus returns to the panel's opener

  @MEGA-MENU-04
  Scenario: The sequence remains predictable and every group label and link stays readable and reachable when the groups stack
    Given a panel presents several visual columns of navigation links
    When For a multi-column panel, compare the visual, reading and focus sequences. Repeat at a narrow width and with increased text size and zoom.
    Then The sequence remains predictable and every group label and link stays readable and reachable when the groups stack.

  @MEGA-MENU-05
  Scenario: The open state, panel boundary and focus indicator are distinguishable
    Given the enhanced navigation has two panels with visible state and focus cues
    When Enable forced colours and operate both panels with the keyboard.
    Then The open state, panel boundary and focus indicator are distinguishable.

  @MEGA-MENU-06
  Scenario: Reach destinations without enhancement
    Given the navigation has working baseline routes for its groups and destinations
    When the person opens the page with scripts unavailable
    Then the group labels and all destination links are available and operable
    When the enhancement runs without CSS
    Then its controls still operate and expose their expanded or collapsed states
```

## Retrieval pack

- [Markup](../Mega%20Menu.md#markup) — which structure and relationships does the variant need?
- [Layout](../Mega%20Menu.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Mega%20Menu.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Mega%20Menu.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Mega%20Menu.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Behaviour](../Mega%20Menu.md#behaviour)

## Verification and acceptance

Use the expanded-panel focus contract when applying the supplied menu suite. After Escape, distinguish focus inside the panel from focus on another top-level control. Browser assertions can capture focus and state in both runs. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Open panels and test Escape inside and outside, Tab out and outside click. Automated checks can collect Open panel count and active element. For agent-assisted review retain before and after observations. Human judgement: Can the person move between sections without losing their place?

- `MEGA-MENU-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Mega%20Menu.md#L152)
- `MEGA-MENU-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Mega%20Menu.md#L153)
- `MEGA-MENU-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Mega%20Menu.md#L154)
- `MEGA-MENU-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Mega%20Menu.md#L155)
- `MEGA-MENU-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Mega%20Menu.md#L156)
- `MEGA-MENU-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Mega%20Menu.md#L157)

- `MEGA-MENU-07` · Open a panel, move focus to another navigation control and press Escape. Check that the panel closes without moving focus from that control.

Use the [manual and ACT procedures](../Mega%20Menu.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
