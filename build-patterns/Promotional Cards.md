---
title: "Build Promotional Cards"
description: "Specify and verify the Promotional Cards pattern in the host interface."
---

# Build Promotional Cards

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Promotional Cards to present featured content, a preview or a clear next action. Use a promotional card (promo) to help people decide whether to explore featured content, play a preview or take an action. Give the card one clear primary next step. If it also offers playback or a secondary action, make the choices easy to tell apart.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Promotional Cards matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Promotional Cards

  @PROMOTIONAL-CARDS-01
  Scenario: Follow a promotional headline
    Given a card has a headline link
    When the person follows the link
    Then its text identifies the same content as the destination title and main heading

  @PROMOTIONAL-CARDS-02
  Scenario: Read promotional content in source order
    Given a card contains an image, headline, description and metadata
    When the person reads the card in source order
    Then only the optional image and media indicator precede the headline
    And the description precedes the metadata

  @PROMOTIONAL-CARDS-03
  Scenario: Read a decorative promotional image
    Given a promotional card includes a decorative image
    When the person reads the card with a screen reader
    Then the image is skipped

  @PROMOTIONAL-CARDS-04
  Scenario: Read a media headline independently
    Given a card shows a media format and duration
    When the person reads its headline link on its own with a screen reader
    Then the name conveys the format and displayed duration once
    And the decorative icon is hidden from assistive technology

  @PROMOTIONAL-CARDS-05
  Scenario: Tab through promotional links
    Given a card contains primary and secondary links
    When the person tabs through the card
    Then the primary destination has one tab stop
    And each focused link is apparent
    And any boundary needed to distinguish the card remains visible

  @PROMOTIONAL-CARDS-06
  Scenario: Open a promotional headline in a new tab
    Given a card has a headline link and a secondary link
    When the person opens the headline in a new tab
    Then its intended destination opens

  @PROMOTIONAL-CARDS-07
  Scenario: Stack a promotional card
    Given the card uses a wide layout
    When the person narrows the viewport until it stacks
    Then reading order is preserved
    And images keep their proportions
    And all content stays readable

  @PROMOTIONAL-CARDS-08
  Scenario: Follow a promotional video headline
    Given the headline leads to a video
    When the person follows the headline link
    Then the named destination opens
    And the link name conveys the format

  @PROMOTIONAL-CARDS-09
  Scenario: Start a promotional video
    Given a card includes an embedded video and a separate call to action
    When the person activates Play by keyboard or pointer
    Then playback starts on request
    And the call to action is not triggered
    And focus stays visible

  @PROMOTIONAL-CARDS-10
  Scenario: Read a promotional action on its own
    Given the card offers a call to action
    When the person reads the action independently with a screen reader
    Then its role matches its behaviour
    And its name identifies the action or destination
    And relevant conditions are available before activation


  @PROMOTIONAL-CARDS-11
  Scenario: Read an informative promotional image
    Given a promotional card includes a meaningful image
    When the person reads the card with a screen reader
    Then the image is described before the headline

  @PROMOTIONAL-CARDS-12
  Scenario: Navigate promotional card links
    Given a promotional card includes an image
    When the person navigates its links
    Then the image adds no separate link

  @PROMOTIONAL-CARDS-13
  Scenario: Use an extended headline target
    Given a card has a headline link with an extended pointer target
    When the person activates that target
    Then the headline's intended destination opens

  @PROMOTIONAL-CARDS-14
  Scenario: Follow a secondary promotional link
    Given a card has a headline link and a secondary link
    When the person follows the secondary link
    Then the secondary link's intended destination opens

  @PROMOTIONAL-CARDS-15
  Scenario: Tab past a promotional video image
    Given a promotional headline leads to a video
    When the person tabs through the card
    Then any still image or indicator adds no tab stop

  @PROMOTIONAL-CARDS-16
  Scenario: Activate a promotional call to action
    Given a card includes an embedded video and a separate call to action
    When the person activates the call to action by keyboard or pointer
    Then the call to action does not trigger playback
    And focus stays visible

  @PROMOTIONAL-CARDS-17
  Scenario Outline: Find the call to action during playback
    Given a card includes an embedded video and a separate call to action
    And playback is <state>
    When the person reads the card controls
    Then the action is available

    Examples:
      | state       |
      | not started |
      | playing     |
      | finished    |
```

## Retrieval pack

- [Markup](../Promotional%20Cards.md#markup) — which structure and relationships does the variant need?
- [Layout](../Promotional%20Cards.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Promotional%20Cards.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Promotional%20Cards.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Check linked headline and media information for link-led promos and separately exercise play and secondary actions. Automated checks can collect Primary destination, play state and second action. For agent-assisted review retain before and after observations. Human judgement: Can the person tell whether activation plays a preview or takes them elsewhere?

- `PROMOTIONAL-CARDS-01` · Read the headline, follow it, then compare its meaning with the destination title and main heading.  [Guide procedure and expected result](../Promotional%20Cards.md#promotional-cards-01)
- `PROMOTIONAL-CARDS-02` · Inspect source and reading order for the applicable image and media-indicator variants.  [Guide procedure and expected result](../Promotional%20Cards.md#promotional-cards-02)
- `PROMOTIONAL-CARDS-03` · Use decorative and meaningful image fixtures and a supported screen reader; navigate links separately.  [Guide procedure and expected result](../Promotional%20Cards.md#promotional-cards-03)
- `PROMOTIONAL-CARDS-04` · Listen to the link on its own and inspect the decorative icon's exposure.  [Guide procedure and expected result](../Promotional%20Cards.md#promotional-cards-04)
- `PROMOTIONAL-CARDS-05` · Repeat in normal and forced colours; check each link and any required boundary.  [Guide procedure and expected result](../Promotional%20Cards.md#promotional-cards-05)
- `PROMOTIONAL-CARDS-06` · Exercise the extended target only where provided; use the same card to compare all destinations.  [Guide procedure and expected result](../Promotional%20Cards.md#promotional-cards-06)
- `PROMOTIONAL-CARDS-07` · Compare order, image proportions and readability before and after the card stacks.  [Guide procedure and expected result](../Promotional%20Cards.md#promotional-cards-07)
- `PROMOTIONAL-CARDS-08` · Check the link name, destination and tab sequence using the same card.  [Guide procedure and expected result](../Promotional%20Cards.md#promotional-cards-08)
- `PROMOTIONAL-CARDS-09` · Use the same card to operate Play and the separate action by keyboard and pointer in separate runs. Observe the action before, during and after playback, including when stopped or interrupted where supported; check that neither control triggers the other and focus remains visible.  [Guide procedure and expected result](../Promotional%20Cards.md#promotional-cards-09)
- `PROMOTIONAL-CARDS-10` · Check the appropriate link or button role, independent name and placement of material conditions.  [Guide procedure and expected result](../Promotional%20Cards.md#promotional-cards-10)

- `PROMOTIONAL-CARDS-11` · Use the verification sequence for `PROMOTIONAL-CARDS-03` above.

- `PROMOTIONAL-CARDS-12` · Use the verification sequence for `PROMOTIONAL-CARDS-03` above.

- `PROMOTIONAL-CARDS-13` · Use the verification sequence for `PROMOTIONAL-CARDS-06` above.

- `PROMOTIONAL-CARDS-14` · Use the verification sequence for `PROMOTIONAL-CARDS-06` above.

- `PROMOTIONAL-CARDS-15` · Use the verification sequence for `PROMOTIONAL-CARDS-08` above.

- `PROMOTIONAL-CARDS-16` · Use the verification sequence for `PROMOTIONAL-CARDS-09` above.

- `PROMOTIONAL-CARDS-17` · Use the verification sequence for `PROMOTIONAL-CARDS-09` above.

Use the [manual and ACT procedures](../Promotional%20Cards.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
