---
title: "Build Badge"
description: "Specify and verify the Badge pattern in the host interface."
---

# Build Badge

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Badge to show a status, category or count alongside the item it describes. Use a badge to help people identify a status, category or count at a glance. Place it with the item it describes so the relationship also makes sense when someone reads the page with a screen reader. Use a link or button when the person needs to act, such as applying a filter.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L31) to select additional checks.

```gherkin
Feature: Badge

  @BADGE-01
  Scenario: Read a badge with its item
    Given a card or list item has an informational badge and a named action
    When the person reads the item or tabs to its action
    Then the badge meaning is associated with its item and the badge adds no separate tab stop
    And any supplementary description is available on focus
    And badge text included in a link name follows the destination label and is available in a list of links

  @BADGE-02
  Scenario: Understand a badge without its decorative treatment
    Given a badge shows a status using words and a decorative icon or dot
    When the person reads it in forced colours or without relying on colour
    Then the visible wording still conveys the status
    And assistive technology exposes the wording and skips the decorative graphic

  @BADGE-03
  Scenario: The group retains its list semantics and follows the visible sequence
    Given a group contains several badges with distinct names
    When Navigate a group of badges in reading order. Repeat with any list markers suppressed by CSS.
    Then The group retains its list semantics and follows the visible sequence.

  @BADGE-04
  Scenario: Labels wrap without clipping or overlap, groups stay readable and nearby controls remain usable
    Given a badge fixture includes a long translated label and adjacent text
    When Test a long or translated label at 200% text size. In separate checks, apply the text spacing overrides and test vertically scrolling content at 320 CSS pixels wide.
    Then Labels wrap without clipping or overlap, groups stay readable and nearby controls remain usable. Badge content and controls fit at 320 CSS pixels without introducing horizontal scrolling.

  @BADGE-05
  Scenario: Each applicable pair meets the thresholds in the colour guide
    Given the badge uses several supported surfaces and may be inside a focusable link
    When Measure text and any meaningful graphic contrast for the variants and surfaces in use, including inverse treatments. Tab to any parent control in each supported theme and in forced colours.
    Then Each applicable pair meets the thresholds in the colour guide. Keyboard focus remains visible even if the badge background disappears.

  @BADGE-06
  Scenario: Follow a changing count
    Given an unread count is present on the initial page and can update after a person's action
    When the person reads the initial count
    Then its wording identifies what is counted without an unsolicited announcement
    When the action produces a confirmed new count
    Then the displayed value and wording agree and the outcome is announced with context when it is a status message
    And focus remains where the person left it and duplicate or intermediate announcements are avoided

  @BADGE-07
  Scenario: Notice a changed or removed badge
    Given a badge can change category or disappear while its item remains on the page
    When its category changes
    Then the new category is available in reading order
    When the badge disappears and that change matters
    Then the new state is clear in the page content and is announced when it is a status message

  @BADGE-08
  Scenario: Read initial badge information without enhancement
    Given a page provides initial badge labels and values in its baseline content
    When the person opens it with scripts blocked
    Then the labels and values remain readable
    And any enhanced update has the fallback provided by the host feature
```

## Retrieval pack

- [Markup](../Badge.md#markup) — which structure and relationships does the variant need?
- [Layout](../Badge.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Badge.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Badge.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Apply live announcement checks only to user-relevant changes that need feedback. Verify the initial badge and what it describes separately. Use the count fixture to check that the same update is not announced twice. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Inspect badge meaning and association by colour, text and accessibility tree and test announcements only if it changes and matters. Automated checks can collect Badge text and owning item association. For agent-assisted review retain before and after observations. Human judgement: Can the person tell what the badge describes and whether action is needed?

- `BADGE-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L129)
- `BADGE-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L130)
- `BADGE-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L131)
- `BADGE-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L132)
- `BADGE-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L133)
- `BADGE-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L134)
- `BADGE-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L135)
- `BADGE-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L136)

Use the [manual and ACT procedures](../Badge.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
