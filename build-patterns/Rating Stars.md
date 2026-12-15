---
title: "Build Rating Stars"
description: "Specify and verify the Rating Stars pattern in the host interface."
---

# Build Rating Stars

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Rating Stars to show the score and scale, or let people choose a rating. Use a star rating when people need to read an existing rating or give one of their own. In both cases, make the value and scale clear in text. If stars are the only cue, someone who cannot see or distinguish the filled shapes may miss the score or the value they selected.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Rating Stars matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Rating Stars

  @RATING-STARS-01
  Scenario: Read a rating or an unrated item
    Given a read-only scale includes a fractional rating and an unrated item
    When the person reads each item visually or with a screen reader
    Then the rating and maximum are understandable in text and decorative stars add no extra speech
    And the unrated item is distinguishable from an item with a low score

  @RATING-STARS-02
  Scenario: Choose a rating by keyboard
    Given an interactive rating uses a named native radio group
    When the person tabs into the group and moves between options with the arrow keys
    Then the question, scale, focused option and checked state are available and focus is visible
    When the person selects or changes a value and presses Tab
    Then the chosen value remains selected and focus can leave the group

  @RATING-STARS-03
  Scenario: Choose an adjacent rating by touch or pointer
    Given an interactive group offers adjacent rating options with visible labels
    When the person selects one value and then an adjacent value by touch or pointer
    Then each option can be selected independently without accidentally choosing its neighbour
    And each target meets the size documented in the guide

  @RATING-STARS-04
  Scenario: Return focus to a selected rating
    Given a rating can be selected before submission and has visible focus and selection treatments
    When the person returns focus to the group
    Then the selected value stays identifiable
    And focus identifies the focused control separately without depending on colour alone

  @RATING-STARS-05
  Scenario: Submit a missing rating without scripts
    Given a required baseline rating form can submit and validate without scripts
    When the person submits without choosing a rating
    Then the error identifies the missing value
    And the form remains available for correction

  @RATING-STARS-06
  Scenario: Read ratings in a changed layout
    Given a rating fixture has meaningful labels and supports the locale's text direction
    When the person navigates the rating group
    Then labels stay legible and groups can wrap
    And reading, visual and focus order remain meaningful


  @RATING-STARS-07
  Scenario: Submit a corrected rating without scripts
    Given the required rating form reported a missing value and the person selected a rating without scripts
    When the person submits the form again
    Then the form can be submitted
    And confirmation agrees with the selected value

  @RATING-STARS-08
  Scenario: Use the rating form without CSS
    Given a baseline rating form is displayed without CSS
    When the person uses the form
    Then the display and form remain usable
```

## Retrieval pack

- [Markup](../Rating%20Stars.md#markup) — which structure and relationships does the variant need?
- [Layout](../Rating%20Stars.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Rating%20Stars.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Rating%20Stars.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Rating%20Stars.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Interactive star rating](../Rating%20Stars.md#interactive-star-rating)
- [Use web form elements](../Rating%20Stars.md#use-web-form-elements)
- [Avoid background images](../Rating%20Stars.md#avoid-background-images)

## Verification and acceptance

Read-only ratings need a name, value and scale. Apply input, keyboard selection and submission checks only to interactive ratings. Observe the checked state, submitted value and focus in the host. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Test read-only value and scale separately from interactive rating, keyboard selection and submission. Automated checks can collect Displayed value, checked state and group name. For agent-assisted review retain before and after observations. Human judgement: Can the person interpret the scale and correct an accidental rating?

- `RATING-STARS-01` · [Guide procedure and expected result](../Rating%20Stars.md#rating-stars-01)
- `RATING-STARS-02` · [Guide procedure and expected result](../Rating%20Stars.md#rating-stars-02)
- `RATING-STARS-03` · [Guide procedure and expected result](../Rating%20Stars.md#rating-stars-03)
- `RATING-STARS-04` · Change themes and enable forced colours separately. Select a value, Tab to the submit button and Shift+Tab back to the group. Check that the selected value stays identifiable at each stage, including while focus is on Submit.  [Guide procedure and expected result](../Rating%20Stars.md#rating-stars-04)
- `RATING-STARS-05` · Block scripts, submit no rating, correct and resubmit. Test CSS disabled in a separate run.  [Guide procedure and expected result](../Rating%20Stars.md#rating-stars-05)
- `RATING-STARS-06` · Increase text size to 200 per cent, then separately test a narrow width and a right-to-left locale.  [Guide procedure and expected result](../Rating%20Stars.md#rating-stars-06)

- `RATING-STARS-07` · Use the verification sequence for `RATING-STARS-05` above.

- `RATING-STARS-08` · Use the verification sequence for `RATING-STARS-05` above.

Use the [manual and ACT procedures](../Rating%20Stars.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
