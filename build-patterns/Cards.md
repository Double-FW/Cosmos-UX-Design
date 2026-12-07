---
title: "Build Cards"
description: "Specify and verify the Cards pattern in the host interface."
---

# Build Cards

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Cards to group related content and actions into items people can browse. Use cards when people need to scan a collection and preview, play, save or share an item without leaving the page. Put each card’s headline first in the reading order so people navigating by headings or using a screen reader can identify the item before they encounter its contents. Use Promotional Cards when the main purpose is to link to featured content elsewhere.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L15) to select additional checks.

```gherkin
Feature: Cards

  @CARDS-01
  Scenario: A descriptive collection heading precedes a `ul`
    Given a grouped collection has at least two cards with headings and list relationships where appropriate
    When the tester follows this procedure: Inspect the collection structure. Navigate by headings and list items with a screen reader.
    Then A descriptive collection heading precedes a `ul`. Each peer card is a `li`. Card headings share a level one below the collection heading.

  @CARDS-02
  Scenario: Each card has a headline marked up as a heading
    Given a link-led card and a card with independent actions appear in the collection
    When the tester follows this procedure: Inspect the markup and read from the start of each card with a screen reader.
    Then Each card has a headline marked up as a heading. It is the first text encountered in the card, including text alternatives for media.

  @CARDS-03
  Scenario: The alternative conveys the relevant information from the image without just repeating the headline
    Given a card has an informative image whose content contributes to its purpose
    When the tester follows this procedure: Read the alternative text of an image that is central to the card. Compare it with the image and headline.
    Then The alternative conveys the relevant information from the image without just repeating the headline.

  @CARDS-04
  Scenario: the label identifies its card and the panel follows its trigger
    Given a collection has two cards with disclosures
    When the person opens and closes the second disclosure by keyboard
    Then the label identifies its card and the panel follows its trigger. The first card keeps its state. Closed content is skipped by Tab and screen reader navigation. If Escape is supported, it closes the panel and returns focus to its trigger.

  @CARDS-05
  Scenario: each dialog name and content identify its card and dismissal restores focus to its opener when the page remains active
    Given two cards open item-specific modals
    When the person opens and dismisses each modal by keyboard
    Then each dialog name and content identify its card and dismissal restores focus to its opener when the page remains active.

  @CARDS-06
  Scenario: each action affects its own item
    Given two cards offer item actions and one includes a video
    When the person uses each action and then operates the player
    Then each action affects its own item. A toggle exposes the visible pressed state. Playback waits for activation, captions are available for dialogue and controls are operable.

  @CARDS-07
  Scenario: there is a usable route to the supplementary information without scripts
    Given a card has supplementary information
    When the person blocks scripts and then separately disables CSS
    Then there is a usable route to the supplementary information without scripts. Without CSS the headline, content and actions are readable in order.

  @CARDS-08
  Scenario: content fits without clipping or overlap, controls remain reachable, images retain their proportions and essential boundaries and focus remain visible
    Given the collection contains visible controls and images
    When the person enlarges text, narrows the viewport and enables forced colours in separate runs
    Then content fits without clipping or overlap, controls remain reachable, images retain their proportions and essential boundaries and focus remain visible.
```

## Retrieval pack

- [Markup](../Cards.md#markup) — which structure and relationships does the variant need?
- [Layout](../Cards.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Cards.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Cards.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Revealing content or opening a dialog](../Cards.md#revealing-content-or-opening-a-dialog)

## Verification and acceptance

Use the supplied headline-first check on the applicable card variant. Review the meaningful image order and secondary actions against the owning guide. Test how a person reads the links, headings and actions in a representative collection. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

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
