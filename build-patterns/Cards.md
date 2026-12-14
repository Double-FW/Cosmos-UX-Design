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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Cards matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Cards

  @CARDS-01
  Scenario: Browse a collection of peer cards
    Given a collection contains at least two related cards
    When the person navigates its headings and list items
    Then a descriptive collection heading precedes the unordered list
    And each card is a list item with a heading one level below the collection heading

  @CARDS-02
  Scenario: Identify a card before its content
    Given a collection includes a link-led card and a card with separate actions
    When the person reads from the start of either card
    Then its headline is marked up as a heading and precedes the media, description and actions in reading order

  @CARDS-03
  Scenario: Understand an informative card image
    Given a card has an image that contributes information needed for its purpose
    When the person encounters its text alternative
    Then the alternative conveys the relevant information and adds to the headline instead of repeating it

  @CARDS-04
  Scenario: Open a card's disclosure
    Given a collection has two cards with disclosures and the second is closed
    When the person opens the second disclosure by keyboard
    Then its label identifies its card
    And its panel follows its trigger
    And the first card keeps its state

  @CARDS-05
  Scenario: Open an item-specific card dialog
    Given two cards open item-specific modals
    When the person opens a card's dialog by keyboard
    Then its name identifies that card
    And its content identifies that card

  @CARDS-06
  Scenario: Use an action on a card
    Given two cards offer item actions
    When the person uses an item's action
    Then the action affects its own item

  @CARDS-07
  Scenario: Reach card details without scripts
    Given a card has supplementary information and scripts are blocked
    When the person looks for that information
    Then a usable route to it is available

  @CARDS-08
  Scenario Outline: Use cards with changed display settings
    Given a collection contains visible controls and images
    And <display condition> is in use
    When the person uses the collection
    Then content fits without clipping or overlap
    And controls remain reachable
    And images retain their proportions
    And essential boundaries remain visible
    And focus remains visible

    Examples:
      | display condition     |
      | enlarged text         |
      | a narrow viewport     |
      | forced colours        |


  @CARDS-09
  Scenario: Close a card's disclosure
    Given two cards have disclosures and the second card's disclosure is open
    When the person closes it by keyboard
    Then closed content is skipped by Tab and screen reader navigation
    And the first card keeps its state

  @CARDS-10
  Scenario: Dismiss a card disclosure with Escape
    Given two cards have disclosures and the second card's disclosure is open and supports Escape
    When the person presses Escape
    Then the panel closes
    And focus returns to its trigger

  @CARDS-11
  Scenario: Dismiss an item-specific card dialog
    Given an item-specific card dialog is open and the page remains active after dismissal
    When the person dismisses the dialog by keyboard
    Then focus returns to the dialog's opener

  @CARDS-12
  Scenario: Load media within a card
    Given one of two cards contains a video player
    When the card loads
    Then playback waits for activation

  @CARDS-14
  Scenario: Operate a card's video player
    Given one of two cards contains a video player
    When the person operates the player
    Then its controls are operable
    And captions are available for dialogue

  @CARDS-15
  Scenario: Use a card toggle
    Given a card has an action that is a toggle
    When the person changes the toggle
    Then its exposed pressed state matches its visible state

  @CARDS-13
  Scenario: Read a card without styles
    Given a card has supplementary information and CSS is disabled
    When the person reads the card
    Then the headline, content and actions are readable in order
```

## Retrieval pack

- [Markup](../Cards.md#markup) — which structure and relationships does the variant need?
- [Layout](../Cards.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Cards.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Cards.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Cards.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Revealing content or opening a dialog](../Cards.md#revealing-content-or-opening-a-dialog)

## Verification and acceptance

Use the supplied headline-first check on the applicable card variant. Review the meaningful image order and secondary actions against the owning guide. Test how a person reads the links, headings and actions in a representative collection. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Inspect reading order and heading and traverse primary and secondary controls through each variant. Automated checks can collect Heading order and link destinations. For agent-assisted review retain before and after observations. Human judgement: Can the person distinguish the card’s destination from other actions?

- `CARDS-01` · [Guide procedure and expected result](../Cards.md#cards-01)
- `CARDS-02` · [Guide procedure and expected result](../Cards.md#cards-02)
- `CARDS-03` · [Guide procedure and expected result](../Cards.md#cards-03)
- `CARDS-04` · Use the same two cards. Open and close the second disclosure with the keyboard; inspect the label and panel order and the first card’s state. Where Escape is supported, test dismissal and focus return, including from inside the open panel as described by the guide. [Guide procedure and expected result](../Cards.md#cards-04)
- `CARDS-05` · Open and dismiss each card's modal by keyboard. Check the name and content for each item and the focus return when the page remains active. [Guide procedure and expected result](../Cards.md#cards-05)
- `CARDS-06` · Use the same two-card fixture: exercise each item action and then operate the video player. Check a toggle where present, playback before and after activation, captions for dialogue after operating the player, and player controls. [Guide procedure and expected result](../Cards.md#cards-06)
- `CARDS-07` · Block scripts and separately disable CSS. Check the baseline details route and reading order. [Guide procedure and expected result](../Cards.md#cards-07)
- `CARDS-08` · Run each display condition separately. Observe content, images, controls, boundaries and focus in each run. [Guide procedure and expected result](../Cards.md#cards-08)

- `CARDS-09` · Use the verification sequence for `CARDS-04` above.

- `CARDS-10` · Use the verification sequence for `CARDS-04` above.

- `CARDS-11` · Use the verification sequence for `CARDS-05` above.

- `CARDS-12` · Use the verification sequence for `CARDS-06` above.

- `CARDS-13` · Use the verification sequence for `CARDS-07` above.

- `CARDS-14` · Use the verification sequence for `CARDS-06` above.

- `CARDS-15` · Use the verification sequence for `CARDS-06` above.

Use the [manual and ACT procedures](../Cards.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
