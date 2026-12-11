---
title: "Build Share Tools"
description: "Specify and verify the Share Tools pattern in the host interface."
---

# Build Share Tools

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Share Tools to let people share a page or copy its link. Help people pass on a page using a service they choose or by copying its link. A long row of sharing controls can slow someone navigating by keyboard, and an icon alone can be hard to identify. Keep the options easy to find and easy to bypass. A selectable page link is enough if people only need the address.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L36) to select additional checks.

```gherkin
Feature: Share Tools

  @SHARE-TOOLS-01
  Scenario: Choose a sharing destination
    Given a sharing group offers links to two distinct services
    When the person reads the group and chooses a service by keyboard, pointer or touch
    Then the group and links have clear names and any new tab is identified before activation
    And the chosen destination receives the intended page address

  @SHARE-TOOLS-02
  Scenario: Skip a sharing group
    Given a sharing group has a skip link and a usable control follows the group
    When the person tabs to Skip sharing and activates it
    Then the link is visible on focus and focus moves past that group
    When the person presses Tab again
    Then focus reaches the next control after the group

  @SHARE-TOOLS-03
  Scenario: Open and close sharing options
    Given an enhanced sharing panel is closed and its controls are hidden
    When the person activates its button
    Then the panel opens and the button exposes the expanded state
    When the person closes it from within using Close or Escape where supported
    Then focus returns to the opener, its state is collapsed and the hidden controls leave keyboard and screen reader navigation
    And the person can reopen the panel or continue beyond it

  @SHARE-TOOLS-04
  Scenario: Copy an address manually
    Given a sharing group displays the page address in a selectable field
    When the person focuses the field
    Then the clipboard is unchanged
    When the person selects and copies the field value using a keyboard shortcut or touch selection
    Then the full displayed address is available to paste

  @SHARE-TOOLS-05
  Scenario: Copy an address with the enhanced button
    Given a sharing group has a Copy link button and a manual copy route
    When the person activates Copy link and the clipboard write succeeds
    Then focus stays on the button and a success message confirms the copy
    When clipboard access is blocked and the person tries again
    Then visible and announced instructions explain how to copy the address manually

  @SHARE-TOOLS-06
  Scenario: Share without enhancement
    Given the baseline provides an ordinary service link and the shareable address
    When the person opens the page with scripts blocked
    Then the service link works and the address can be selected and copied manually
    And enhancement controls that cannot work are unavailable

  @SHARE-TOOLS-07
  Scenario: Labels, controls and focus remain visible
    Given the group includes adjacent controls and visible keyboard focus styles
    When Enable forced colours. Tab through the tools. Increase text size, then separately narrow the viewport.
    Then Labels, controls and focus remain visible. Tools wrap without hiding content or changing the tab order.
```

## Retrieval pack

- [Markup](../Share%20Tools.md#markup) — which structure and relationships does the variant need?
- [Layout](../Share%20Tools.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Share%20Tools.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Share%20Tools.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Share%20Tools.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Bypass the tools](../Share%20Tools.md#bypass-the-tools)
- [Open a service or show more options](../Share%20Tools.md#open-a-service-or-show-more-options)
- [Copy the link](../Share%20Tools.md#copy-the-link)

## Verification and acceptance

Run clipboard assertions only for the copy enhancement and exercise the ordinary link and manual copy baseline independently. With assistive technology, check that names identify the destination and feedback reports the actual result. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Test share and copy paths including cancelled sharing and blocked clipboard. Automated checks can collect Copied value and simulated clipboard rejection. For agent-assisted review retain before and after observations. Human judgement: Can the person distinguish share destinations and confirm the intended link was copied?

- `SHARE-TOOLS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Share%20Tools.md#L95)
- `SHARE-TOOLS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Share%20Tools.md#L96)
- `SHARE-TOOLS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Share%20Tools.md#L97)
- `SHARE-TOOLS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Share%20Tools.md#L98)
- `SHARE-TOOLS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Share%20Tools.md#L99)
- `SHARE-TOOLS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Share%20Tools.md#L100)
- `SHARE-TOOLS-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Share%20Tools.md#L101)

Use the [manual and ACT procedures](../Share%20Tools.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
