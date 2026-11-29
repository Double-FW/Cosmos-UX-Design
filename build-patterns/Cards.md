---
title: "Build Cards"
description: "Specify and verify the Cards pattern in the host interface."
---

# Build Cards

## Standalone build prompt

Build Cards to group related content and actions into items people can browse. Use cards when people need to scan a collection and preview, play, save or share an item without leaving the page. Put each card’s headline first in the reading order so people navigating by headings or using a screen reader can identify the item before they encounter its contents. Use Promotional Cards when the main purpose is to link to featured content elsewhere.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L15) to select additional checks.

```gherkin
Feature: Cards

  @CARDS-01
  Scenario: A descriptive collection heading precedes a `ul`
    Given the host offers the applicable Cards variant
    When the tester follows this procedure: Inspect the collection structure. Navigate by headings and list items with a screen reader.
    Then A descriptive collection heading precedes a `ul`. Each peer card is a `li`. Card headings share a level one below the collection heading.

  @CARDS-02
  Scenario: Each card has a headline marked up as a heading
    Given the host offers the applicable Cards variant
    When the tester follows this procedure: Inspect the markup and read from the start of each card with a screen reader.
    Then Each card has a headline marked up as a heading. It is the first text encountered in the card, including text alternatives for media.

  @CARDS-03
  Scenario: The alternative conveys the relevant information from the image without just repeating the headline
    Given the host offers the applicable Cards variant
    When the tester follows this procedure: Read the alternative text of an image that is central to the card. Compare it with the image and headline.
    Then The alternative conveys the relevant information from the image without just repeating the headline.

  @CARDS-04
  Scenario: In a collection, use the keyboard to open and close the second card’s disclosure
    Given the host offers the applicable Cards variant
    When the person browses or operates the applicable variant
    Then In a collection, use the keyboard to open and close the second card’s disclosure. Check that the label identifies the card, its panel is next in reading order and the other cards keep their state. When closed, the panel’s links and controls are skipped by Tab and screen reader navigation. If Escape is supported, press it from inside the open panel and check that focus returns to its trigger.

  @CARDS-05
  Scenario: Open a modal from one card using the keyboard
    Given the host offers the applicable Cards variant
    When the person browses or operates the applicable variant
    Then Open a modal from one card using the keyboard. Check that the content and accessible name identify the selected item. Dismiss it and check that focus returns to the opener, unless the action takes the user to a new page or step. Repeat from a different card.

  @CARDS-06
  Scenario: Operate any save or share actions from two different cards
    Given the host offers the applicable Cards variant
    When the person browses or operates the applicable variant
    Then Operate any save or share actions from two different cards. Verify that each action affects the intended item and that a toggle’s exposed pressed state matches its visible state. For cards with video, verify that playback waits for activation, captions are available for dialogue and the player controls can be reached and operated.

  @CARDS-07
  Scenario: Block scripts and verify that readers can reach supplementary information
    Given the host offers the applicable Cards variant
    When the person browses or operates the applicable variant
    Then Block scripts and verify that readers can reach supplementary information. In a separate run with CSS disabled, verify that each headline, its content and its actions can still be read in order.

  @CARDS-08
  Scenario: Increase text size and check for clipping or overlap
    Given the host offers the applicable Cards variant
    When the person browses or operates the applicable variant
    Then Increase text size and check for clipping or overlap. In a separate run, narrow the viewport. Check that cards fit, controls remain reachable and images retain their proportions. With forced colours enabled, check the focus indicator and any borders needed to distinguish cards or controls.
```

## Retrieval pack

- [Markup](../Cards.md#recommended-markup) — which structure and relationships does the variant need?
- [Layout](../Cards.md#recommended-layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Cards.md#recommended-behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Cards.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Revealing content or opening a dialog](../Cards.md#revealing-content-or-opening-a-dialog)

## Verification and acceptance

Inspect reading order and heading and traverse primary and secondary controls through each variant. Automated checks can collect Heading order and link destinations. For agent-assisted review retain before and after observations. Human judgement: Can the person distinguish the card’s destination from other actions?

- `CARDS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#L108)
- `CARDS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#L109)
- `CARDS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#L110)
- `CARDS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#L114)
- `CARDS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#L115)
- `CARDS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#L116)
- `CARDS-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#L117)
- `CARDS-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#L118)

Use the [manual and ACT procedures](../Cards.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
