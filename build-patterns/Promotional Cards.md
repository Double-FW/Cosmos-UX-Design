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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L20) to select additional checks.

```gherkin
Feature: Promotional Cards

  @PROMOTIONAL-CARDS-01
  Scenario: its text identifies the same content as the destination title and main heading
    Given the card has a headline link
    When the person reads and follows it
    Then its text identifies the same content as the destination title and main heading.

  @PROMOTIONAL-CARDS-02
  Scenario: only the optional image and media indicator precede the headline and the description precedes the metadata
    Given the card contains an image, headline, description and metadata
    When the person reads it in source order
    Then only the optional image and media indicator precede the headline and the description precedes the metadata.

  @PROMOTIONAL-CARDS-03
  Scenario: a decorative image is skipped and a meaningful image is described before the headline
    Given the card includes an image
    When the person reads the card with a screen reader and navigates its links
    Then a decorative image is skipped and a meaningful image is described before the headline. The image adds no separate link.

  @PROMOTIONAL-CARDS-04
  Scenario: the name conveys the format and displayed duration once and the decorative icon is hidden from assistive technology
    Given the card shows a media format and duration
    When the person reads its headline link on its own with a screen reader
    Then the name conveys the format and displayed duration once and the decorative icon is hidden from assistive technology.

  @PROMOTIONAL-CARDS-05
  Scenario: the primary destination has one tab stop and each focused link is apparent
    Given the card contains primary and secondary links
    When the person Tabs through it in normal and forced colours
    Then the primary destination has one tab stop and each focused link is apparent. Any boundary needed to distinguish the card remains visible.

  @PROMOTIONAL-CARDS-06
  Scenario: each activation reaches its own destination
    Given the card contains a headline link and a secondary link
    When the person opens the headline in a new tab, uses any extended pointer target and follows the secondary link
    Then each activation reaches its own destination.

  @PROMOTIONAL-CARDS-07
  Scenario: reading order is preserved, images keep their proportions and all content stays readable
    Given the card uses a wide layout
    When the person narrows the viewport until it stacks
    Then reading order is preserved, images keep their proportions and all content stays readable.

  @PROMOTIONAL-CARDS-08
  Scenario: the named destination opens, the format is conveyed and the still image and indicator add no tab stop
    Given the headline leads to a video
    When the person follows it and checks the link name and tab sequence
    Then the named destination opens, the format is conveyed and the still image and indicator add no tab stop.

  @PROMOTIONAL-CARDS-09
  Scenario: playback starts on request, the action remains available before, during and after playback, neither control triggers the other and focus stays visible
    Given the card includes an embedded video and a separate call to action
    When the person operates them separately by keyboard and pointer
    Then playback starts on request, the action remains available before, during and after playback, neither control triggers the other and focus stays visible.

  @PROMOTIONAL-CARDS-10
  Scenario: its role matches its behaviour, its name identifies the action or destination and relevant conditions are available before activation
    Given the card offers a call to action
    When the person reads the action independently with a screen reader
    Then its role matches its behaviour, its name identifies the action or destination and relevant conditions are available before activation.
```

## Retrieval pack

- [Markup](../Promotional%20Cards.md#markup) — which structure and relationships does the variant need?
- [Layout](../Promotional%20Cards.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Promotional%20Cards.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Promotional%20Cards.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Check linked headline and media information for link-led promos and separately exercise play and secondary actions. Automated checks can collect Primary destination, play state and second action. For agent-assisted review retain before and after observations. Human judgement: Can the person tell whether activation plays a preview or takes them elsewhere?

- `PROMOTIONAL-CARDS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#L92)
- `PROMOTIONAL-CARDS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#L93)
- `PROMOTIONAL-CARDS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#L94)
- `PROMOTIONAL-CARDS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#L95)
- `PROMOTIONAL-CARDS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#L99)
- `PROMOTIONAL-CARDS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#L100)
- `PROMOTIONAL-CARDS-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#L101)
- `PROMOTIONAL-CARDS-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#L103)
- `PROMOTIONAL-CARDS-09` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#L104)
- `PROMOTIONAL-CARDS-10` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Promotional%20Cards.md#L105)

Use the [manual and ACT procedures](../Promotional%20Cards.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
