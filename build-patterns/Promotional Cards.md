---
title: "Build Promotional Cards"
description: "Specify and verify the Promotional Cards pattern in the host interface."
---

# Build Promotional Cards

## Standalone build prompt

Build Promotional Cards to present featured content, a preview or a clear next action. Use a promotional card (promo) to help people decide whether to explore featured content, play a preview or take an action. Give the card one clear primary next step. If it also offers playback or a secondary action, make the choices easy to tell apart.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L20) to select additional checks.

```gherkin
Feature: Promotional Cards

  @PROMOTIONAL-CARDS-01
  Scenario: Follow the headline link
    Given the host offers the applicable Promotional Cards variant
    When the person browses or operates the applicable variant
    Then Follow the headline link. Check that it contains text and that its wording identifies the same content as the destination page title and main heading.

  @PROMOTIONAL-CARDS-02
  Scenario: Inspect the source order
    Given the host offers the applicable Promotional Cards variant
    When the person browses or operates the applicable variant
    Then Inspect the source order. Only the optional image and its media indicator may precede the headline link. Check that any description follows the headline and precedes any metadata.

  @PROMOTIONAL-CARDS-03
  Scenario: Check the image alternative against the information the image adds
    Given the host offers the applicable Promotional Cards variant
    When the person browses or operates the applicable variant
    Then Check the image alternative against the information the image adds. Read the promo with a screen reader. A decorative image is skipped. A meaningful image before the headline is described before the link. Check that the image has no separate link.

  @PROMOTIONAL-CARDS-04
  Scenario: For a media indicator, check that the icon is hidden from assistive technology and that the headline link conveys the same format
    Given the host offers the applicable Promotional Cards variant
    When the person browses or operates the applicable variant
    Then For a media indicator, check that the icon is hidden from assistive technology and that the headline link conveys the same format and any displayed duration. Listen to the link on its own to confirm the information is available once.

  @PROMOTIONAL-CARDS-05
  Scenario: Tab through the promo
    Given the host offers the applicable Promotional Cards variant
    When the person browses or operates the applicable variant
    Then Tab through the promo. Check that the primary destination has one tab stop, that focus is visible and that any secondary link has its own visible focus indicator. Repeat with forced colours enabled and check that the card boundary remains visible.

  @PROMOTIONAL-CARDS-06
  Scenario: Use the headline link’s browser menu to open the destination in a new tab
    Given the host offers the applicable Promotional Cards variant
    When the person browses or operates the applicable variant
    Then Use the headline link’s browser menu to open the destination in a new tab. If the pointer target extends across the card, activate its surface. Then activate any secondary link. Check that each opens its intended destination.

  @PROMOTIONAL-CARDS-07
  Scenario: Narrow the viewport until the promo stacks
    Given the host offers the applicable Promotional Cards variant
    When the person browses or operates the applicable variant
    Then Narrow the viewport until the promo stacks. Read it again and check that the sequence is unchanged, the image keeps its proportions and the content remains readable.

  @PROMOTIONAL-CARDS-08
  Scenario: For a card linking to a video, activate its headline and check that it opens the named destination
    Given the host offers the applicable Promotional Cards variant
    When the person browses or operates the applicable variant
    Then For a card linking to a video, activate its headline and check that it opens the named destination. Confirm that the still image or media indicator adds no separate tab stop and that the link name conveys the format.

  @PROMOTIONAL-CARDS-09
  Scenario: For a card with a video and CTA, Tab through the player and activate the CTA separately
    Given the host offers the applicable Promotional Cards variant
    When the person browses or operates the applicable variant
    Then For a card with a video and CTA, Tab through the player and activate the CTA separately. Repeat with a pointer. Playback starts only when requested. The CTA remains available while the video is paused, playing and finished. Neither action triggers the other, and focus stays visible.

  @PROMOTIONAL-CARDS-10
  Scenario: Read the CTA on its own with a screen reader
    Given the host offers the applicable Promotional Cards variant
    When the person browses or operates the applicable variant
    Then Read the CTA on its own with a screen reader. Check that the role matches its behaviour, the name identifies the action or destination, and any conditions needed to decide are available before activation.
```

## Retrieval pack

- [Markup](../Promotional%20Cards.md#recommended-markup) — which structure and relationships does the variant need?
- [Layout](../Promotional%20Cards.md#recommended-layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Promotional%20Cards.md#recommended-behaviour) — which transitions apply to this host?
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
