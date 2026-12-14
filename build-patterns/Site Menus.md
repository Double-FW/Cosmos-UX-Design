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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Site Menus matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Site Menus

  @SITE-MENUS-01
  Scenario: Find the site menu and its groups
    Given a page has several navigation landmarks and a site menu with nested destinations
    When the person navigates by landmark and reads the menu
    Then the site navigation has a distinct name and child links are grouped under the correct parent
    And each parent link and submenu button has a distinct purpose

  @SITE-MENUS-02
  Scenario: Open and navigate a submenu
    Given an enhanced submenu is collapsed and another item follows its links
    When the person focuses its button and presses Enter or Space
    Then the button exposes the expanded state and focus stays on it
    When the person presses Tab
    Then focus reaches the first child link and can continue through the links and onward into the page

  @SITE-MENUS-03
  Scenario: Dismiss a submenu with Escape
    Given a submenu is open and one child link has keyboard focus
    When the person presses Escape
    Then the submenu closes
    And focus returns to its button
    And the button exposes the collapsed state
    And child links leave keyboard and screen reader navigation

  @SITE-MENUS-04
  Scenario: Open a child destination
    Given a site menu has top-level and child destinations
    When the person opens a page linked inside a submenu
    Then the current destination is indicated visually and programmatically
    And its containing submenu starts open when applicable
    And the parent link does not take the child's current-page state

  @SITE-MENUS-05
  Scenario: Use a menu at a narrow width
    Given a responsive menu has initially visible links and an optional whole-menu disclosure
    When the person uses the menu at a narrow width
    Then the menu remains operable
    And visual order matches tab order

  @SITE-MENUS-06
  Scenario: Navigate a site menu in forced colours
    Given a menu shows a current link and an adjacent expandable submenu
    When the person tabs through the site menu in forced colours
    Then current page, keyboard focus and expanded state are distinguishable

  @SITE-MENUS-07
  Scenario: Reach site destinations without scripts
    Given the site has baseline links to its primary and nested destinations
    When the person opens the page with scripts blocked
    Then those links work and unavailable disclosure buttons are hidden
    When the enhancement runs without CSS
    Then the menu nesting and working disclosure controls remain available

  @SITE-MENUS-08
  Scenario: Close a submenu with its button
    Given a submenu has been reopened
    When the person activates its controlling button
    Then the state and hidden links update again

  @SITE-MENUS-09
  Scenario: Open a top-level destination
    Given a site menu has top-level and child destinations
    When the person opens a top-level destination
    Then the current destination is indicated visually and programmatically

  @SITE-MENUS-10
  Scenario: Resize while a menu link has focus
    Given a responsive menu link has focus
    When the person changes width or zoom
    Then the menu remains operable
    And focus stays on a visible target or moves to the control that can reveal it
    And visual order matches tab order
```

## Retrieval pack

- [Markup](../Site%20Menus.md#markup) — which structure and relationships does the variant need?
- [Layout](../Site%20Menus.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Site%20Menus.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Site%20Menus.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Site%20Menus.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Open and close a submenu](../Site%20Menus.md#open-and-close-a-submenu)
- [Show the current page](../Site%20Menus.md#show-the-current-page)
- [Adapt the whole menu at narrow widths](../Site%20Menus.md#adapt-the-whole-menu-at-narrow-widths)

## Verification and acceptance

Run disclosure state and Escape checks only for an expandable menu. Check destination, current state and navigation name in the baseline as well. Capture focus after dismissal and after the viewport changes. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Check nested links, disclosure state, current branch, Escape and script fallback. Automated checks can collect Expanded state and current link. For agent-assisted review retain before and after observations. Human judgement: Can the person identify the current branch and reach a neighbouring page?

- `SITE-MENUS-01` · [Guide procedure and expected result](../Site%20Menus.md#site-menus-01)
- `SITE-MENUS-02` · [Guide procedure and expected result](../Site%20Menus.md#site-menus-02)
- `SITE-MENUS-03` · From a child link press Escape, reopen and close with the button in the same menu. Inspect state and keyboard and screen reader navigation.  [Guide procedure and expected result](../Site%20Menus.md#site-menus-03)
- `SITE-MENUS-04` · Load a child destination and then a top-level destination, checking current-page state and submenu state.  [Guide procedure and expected result](../Site%20Menus.md#site-menus-04)
- `SITE-MENUS-05` · At narrow width test the whole-menu button if provided; change width or zoom while a menu link has focus.  [Guide procedure and expected result](../Site%20Menus.md#site-menus-05)
- `SITE-MENUS-06` · Enable forced colours and follow the specified keyboard sequence.  [Guide procedure and expected result](../Site%20Menus.md#site-menus-06)
- `SITE-MENUS-07` · [Guide procedure and expected result](../Site%20Menus.md#site-menus-07)

- `SITE-MENUS-08` · Use the verification sequence for `SITE-MENUS-03` above.

- `SITE-MENUS-09` · Use the verification sequence for `SITE-MENUS-04` above.

- `SITE-MENUS-10` · Use the verification sequence for `SITE-MENUS-05` above.

Use the [manual and ACT procedures](../Site%20Menus.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
