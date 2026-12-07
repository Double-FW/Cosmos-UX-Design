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
  Scenario: The group and links have clear names
    Given a group has two service links with distinct destinations
    When the tester follows this procedure: Use a supported screen reader and keyboard to reach the group and move through each service link. Activate each link.
    Then The group and links have clear names. Any new tab is identified before activation. The destination receives the intended page address.

  @SHARE-TOOLS-02
  Scenario: The link is visible on focus
    Given a group is followed by a usable control and has a working skip link
    When the tester follows this procedure: Tab to ‘Skip sharing’, activate it and press Tab again. Repeat for each group if there are several.
    Then The link is visible on focus. It moves focus past its own group, and the next Tab reaches the next control after it.

  @SHARE-TOOLS-03
  Scenario: The expanded state and visible contents agree
    Given share controls are hidden in a closed enhanced panel
    When the tester follows this procedure: Open the sharing panel from its button. Close it with Close and Escape in separate runs. Reopen and Tab onward.
    Then The expanded state and visible contents agree. Closing from inside restores focus to the opener. Closed controls are skipped and Tab can continue beyond the panel.

  @SHARE-TOOLS-04
  Scenario: Focusing the field leaves the clipboard alone
    Given a group exposes its address in a selectable field
    When the tester follows this procedure: Tab into the address field, then select all and copy using the platform shortcut. Repeat using touch selection on a supported device. Paste into a text editor.
    Then Focusing the field leaves the clipboard alone. Manual copying gives the full address from the field.

  @SHARE-TOOLS-05
  Scenario: Focus stays on the button
    Given an enhanced group has a working clipboard action that can be blocked
    When the tester follows this procedure: Activate ‘Copy link’ with the keyboard. Paste into a text editor. Then repeat with clipboard access blocked.
    Then Focus stays on the button. The success message follows a successful copy. On failure, visible and announced instructions explain how to copy manually.

  @SHARE-TOOLS-06
  Scenario: The baseline sharing options are usable
    Given the baseline offers an ordinary service link and the shareable address
    When the tester follows this procedure: Block scripts and reload. Try the service link and copy the address manually.
    Then The baseline sharing options are usable. Enhancement controls that cannot work are unavailable.

  @SHARE-TOOLS-07
  Scenario: Labels, controls and focus remain visible
    Given the group includes adjacent controls and visible keyboard focus styles
    When the tester follows this procedure: Enable forced colours. Tab through the tools. Increase text size, then separately narrow the viewport.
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
