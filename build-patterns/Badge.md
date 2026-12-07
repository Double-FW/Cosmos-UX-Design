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
  Scenario: The badge and its item are clear in reading order
    Given a card or list item owns a badge and contains a named action
    When the tester follows this procedure: Read a card or list item with a screen reader, Tab to its control and, for links, open the screen reader’s list of links.
    Then The badge and its item are clear in reading order. The badge adds no tab stop. A supplementary description is available on focus. Text included in a link’s name follows its destination label and is available in the list of links.

  @BADGE-02
  Scenario: Visible wording still conveys the meaning if the icon, dot or background changes or disappears
    Given a set of badges includes status conveyed with an icon or dot and text
    When the tester follows this procedure: Inspect badges with icons or dots. Repeat in greyscale and with forced colours.
    Then Visible wording still conveys the meaning if the icon, dot or background changes or disappears. Assistive technology reads the text and skips decorative graphics.

  @BADGE-03
  Scenario: The group retains its list semantics and follows the visible sequence
    Given a group contains several badges with distinct names
    When the tester follows this procedure: Navigate a group of badges in reading order. Repeat with any list markers suppressed by CSS.
    Then The group retains its list semantics and follows the visible sequence.

  @BADGE-04
  Scenario: Labels wrap without clipping or overlap, groups stay readable and nearby controls remain usable
    Given a badge fixture includes a long translated label and adjacent text
    When the tester follows this procedure: Test a long or translated label at 200% text size. In separate checks, apply the text spacing overrides and test vertically scrolling content at 320 CSS pixels wide.
    Then Labels wrap without clipping or overlap, groups stay readable and nearby controls remain usable. Badge content and controls fit at 320 CSS pixels without introducing horizontal scrolling.

  @BADGE-05
  Scenario: Each applicable pair meets the thresholds in the colour guide
    Given the badge uses several supported surfaces and may be inside a focusable link
    When the tester follows this procedure: Measure text and any meaningful graphic contrast for the variants and surfaces in use, including inverse treatments. Tab to any parent control in each supported theme and in forced colours.
    Then Each applicable pair meets the thresholds in the colour guide. Keyboard focus remains visible even if the badge background disappears.

  @BADGE-06
  Scenario: The initial count is readable without an unsolicited announcement
    Given an unread count can update from zero to one and several items
    When the tester follows this procedure: Load the count variant with a screen reader. Trigger updates across zero, one and multiple items, where supported. Repeat with rapid updates and with an existing confirmation for the same action.
    Then The initial count is readable without an unsolicited announcement. Wording agrees with the count. Each meaningful action outcome is conveyed with context and without duplicate or intermediate announcements. Focus stays with the user.

  @BADGE-07
  Scenario: The changed category is available in the reading order
    Given a badge can change category or disappear while the owning item stays in place
    When the tester follows this procedure: Trigger a routine category change and, where supported, remove a badge that indicated a change in state.
    Then The changed category is available in the reading order. If a removal matters, the new state is clear in the page content and is announced when it is a status message.

  @BADGE-08
  Scenario: The initial labels and values remain readable
    Given initial badge information is available with enhancements disabled
    When the tester follows this procedure: Block scripts and reload a page with badges.
    Then The initial labels and values remain readable. Any enhanced update has the fallback provided by the host feature.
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
