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
  Scenario: The trigger exposes its expanded state and shows a visible cue
    Given at least two named top-level disclosure panels are closed
    When the tester follows this procedure: Tab to each trigger and use Enter and Space in separate runs. Open a second panel after the first.
    Then The trigger exposes its expanded state and shows a visible cue. Only one panel stays open. Open links follow their trigger and closed links leave the tab order and accessibility tree.

  @MEGA-MENU-02
  Scenario: The open panel closes in both cases
    Given one panel is open and the navigation has another independently focusable control
    When the tester follows this procedure: Press Escape from a link inside the open panel. Then reopen the panel, move focus to a different navigation control without activating it and press Escape again.
    Then The open panel closes in both cases. Focus returns to the opener in the first case and stays on the other control in the second.

  @MEGA-MENU-03
  Scenario: The panel closes
    Given the open menu is beside a focusable page control and plain content
    When the tester follows this procedure: Tab or Shift+Tab out of the navigation. Repeat with an outside click on a focusable control and on plain content.
    Then The panel closes. A new focus destination stays usable. If closing would hide the focused link, focus returns to the opener.

  @MEGA-MENU-04
  Scenario: The sequence remains predictable and every group label and link stays readable and reachable when the groups stack
    Given a panel presents several visual columns of navigation links
    When the tester follows this procedure: For a multi-column panel, compare the visual, reading and focus sequences. Repeat at a narrow width and with increased text size and zoom.
    Then The sequence remains predictable and every group label and link stays readable and reachable when the groups stack.

  @MEGA-MENU-05
  Scenario: The open state, panel boundary and focus indicator are distinguishable
    Given the enhanced navigation has two panels with visible state and focus cues
    When the tester follows this procedure: Enable forced colours and operate both panels with the keyboard.
    Then The open state, panel boundary and focus indicator are distinguishable.

  @MEGA-MENU-06
  Scenario: With scripts blocked, the group labels and all destinations are available
    Given top-level destinations and panel links have working baseline routes
    When the tester follows this procedure: Block scripts and reload. In a separate run, restore scripts and disable CSS.
    Then With scripts blocked, the group labels and all destinations are available. With CSS disabled, the triggers still operate and the screen reader can identify their states.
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

Use the [manual and ACT procedures](../Mega%20Menu.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
