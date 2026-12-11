---
title: "Build Site Menus"
description: "Specify and verify the Site Menus pattern in the host interface."
---

# Build Site Menus

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Site Menus to help people find pages within a site or service. Use a site menu to help people find pages within the current site or service and see where they are in its hierarchy. Use Global Navigation for destinations and actions shared across the wider service. Use Mega Menu when one top-level destination needs a panel with several groups of links.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L13) to select additional checks.

```gherkin
Feature: Site Menus

  @SITE-MENUS-01
  Scenario: The site navigation has a distinct name and the child links are nested under the correct parent
    Given multiple navigation landmarks include a site menu with grouped links
    When the tester follows this procedure: Use a screen reader to list the navigation landmarks and browse the site menu’s lists.
    Then The site navigation has a distinct name and the child links are nested under the correct parent. The parent link and submenu button have distinct purposes.

  @SITE-MENUS-02
  Scenario: Focus stays on the button on opening
    Given an enhanced submenu is collapsed and an item follows its links in the page order
    When the tester follows this procedure: Start with a collapsed submenu. Open with Enter and then Space in separate runs. Tab through its links and onward.
    Then Focus stays on the button on opening. The state changes and the first child link is next. Focus continues through the menu and into the page.

  @SITE-MENUS-03
  Scenario: Focus returns to the controlling button after Escape
    Given a submenu is open and one child link has focus
    When the tester follows this procedure: From a child link, press Escape. Reopen and close with the button.
    Then Focus returns to the controlling button after Escape. Closing updates the state and removes the links from keyboard and screen reader navigation.

  @SITE-MENUS-04
  Scenario: The current destination is indicated visually and programmatically
    Given a representative route can open from each of the top and child levels
    When the tester follows this procedure: Load a page linked inside a submenu, then load a top-level destination.
    Then The current destination is indicated visually and programmatically. Its containing submenu starts open when applicable. A parent link does not take the child’s current-page state.

  @SITE-MENUS-05
  Scenario: The menu remains operable
    Given a responsive fixture has an optional whole-menu disclosure and initially visible links
    When the tester follows this procedure: At a narrow width, test the whole-menu button if provided. Change width or zoom while a menu link has focus.
    Then The menu remains operable. Focus stays on a visible target or moves to the control that can reveal it. Visual order matches tab order.

  @SITE-MENUS-06
  Scenario: Current page, keyboard focus and expanded state are distinguishable
    Given the menu shows a current link and an adjacent expandable submenu
    When the tester follows this procedure: Enable forced colours and tab from the current link to another link and a submenu button.
    Then Current page, keyboard focus and expanded state are distinguishable.

  @SITE-MENUS-07
  Scenario: With scripts blocked, the destination links work and disclosure buttons remain hidden
    Given the site exposes primary and nested destinations in its baseline markup
    When the tester follows this procedure: Block scripts and reload. In a separate run, restore scripts and disable CSS.
    Then With scripts blocked, the destination links work and disclosure buttons remain hidden. With CSS disabled, the nesting and disclosure behaviour remain available.
```

## Retrieval pack

- [Markup](../Site%20Menus.md#markup) — which structure and relationships does the variant need?
- [Layout](../Site%20Menus.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Site%20Menus.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Site%20Menus.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Site%20Menus.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Open and close a submenu](../Site%20Menus.md#open-and-close-a-submenu)
- [Show the current page](../Site%20Menus.md#show-the-current-page)
- [Adapt the whole menu at narrow widths](../Site%20Menus.md#adapt-the-whole-menu-at-narrow-widths)

## Verification and acceptance

Run disclosure state and Escape checks only for an expandable menu. Check destination, current state and navigation name in the baseline as well. Capture focus after dismissal and after the viewport changes. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Check nested links, disclosure state, current branch, Escape and script fallback. Automated checks can collect Expanded state and current link. For agent-assisted review retain before and after observations. Human judgement: Can the person identify the current branch and reach a neighbouring page?

- `SITE-MENUS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Site%20Menus.md#L127)
- `SITE-MENUS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Site%20Menus.md#L128)
- `SITE-MENUS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Site%20Menus.md#L129)
- `SITE-MENUS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Site%20Menus.md#L130)
- `SITE-MENUS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Site%20Menus.md#L131)
- `SITE-MENUS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Site%20Menus.md#L132)
- `SITE-MENUS-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Site%20Menus.md#L133)

Use the [manual and ACT procedures](../Site%20Menus.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
