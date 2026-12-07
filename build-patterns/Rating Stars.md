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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L29) to select additional checks.

```gherkin
Feature: Rating Stars

  @RATING-STARS-01
  Scenario: The current score and maximum are understandable in text
    Given a read-only scale includes a fractional rating and an unrated item
    When the tester follows this procedure: Read a published rating with a screen reader and compare it with the graphic. Include a fractional rating and an unrated item.
    Then The current score and maximum are understandable in text. Decorative stars add no speech, and an unrated item does not appear to have received a low score.

  @RATING-STARS-02
  Scenario: The question, scale, focused option and checked state are available
    Given an interactive rating uses a named native radio group
    When the tester follows this procedure: Tab into the group, move with the arrow keys, select with Space and Tab onward. Read the group with a screen reader.
    Then The question, scale, focused option and checked state are available. Focus stays visible. Selection can change before submission and Tab can leave the group.

  @RATING-STARS-03
  Scenario: Each option is independently operable and its target meets the documented size
    Given an interactive group offers adjacent ratings with visible labels
    When the tester follows this procedure: Use a pointer or touch to select adjacent values. Measure the clickable labels.
    Then Each option is independently operable and its target meets the documented size.

  @RATING-STARS-04
  Scenario: The selected value stays identifiable throughout
    Given a rating can be selected before submission and uses a visible focus and selection treatment
    When the tester follows this procedure: Change themes and enable forced colours separately. Select a value, Tab to the submit button and Shift+Tab back to the group.
    Then The selected value stays identifiable throughout. The focus indicator identifies the focused control separately, without depending on colour alone.

  @RATING-STARS-05
  Scenario: The display stays readable and the form remains usable
    Given a baseline rating form can submit or validate without enhancement
    When the tester follows this procedure: Block scripts, then test with CSS disabled separately. Submit no rating, then select and submit a value.
    Then The display stays readable and the form remains usable. For the required example, a missing value can be corrected. The submitted value and confirmation agree.

  @RATING-STARS-06
  Scenario: Labels stay legible, groups can wrap and reading, visual and focus order remain meaningful
    Given a rating fixture has meaningful labels and supports the locale’s text direction
    When the tester follows this procedure: Increase text size to 200%, then test a narrow width and a right-to-left locale separately.
    Then Labels stay legible, groups can wrap and reading, visual and focus order remain meaningful.
```

## Retrieval pack

- [Markup](../Rating%20Stars.md#markup) — which structure and relationships does the variant need?
- [Layout](../Rating%20Stars.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Rating%20Stars.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Rating%20Stars.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Rating%20Stars.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Interactive star rating](../Rating%20Stars.md#interactive-star-rating)
- [Use web form elements](../Rating%20Stars.md#use-web-form-elements)
- [Avoid background images](../Rating%20Stars.md#avoid-background-images)

## Verification and acceptance

Read-only ratings need a name, value and scale. Apply input, keyboard selection and submission checks only to interactive ratings. Observe the checked state, submitted value and focus in the host. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Test read-only value and scale separately from interactive rating, keyboard selection and submission. Automated checks can collect Displayed value, checked state and group name. For agent-assisted review retain before and after observations. Human judgement: Can the person interpret the scale and correct an accidental rating?

- `RATING-STARS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Rating%20Stars.md#L120)
- `RATING-STARS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Rating%20Stars.md#L121)
- `RATING-STARS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Rating%20Stars.md#L122)
- `RATING-STARS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Rating%20Stars.md#L123)
- `RATING-STARS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Rating%20Stars.md#L124)
- `RATING-STARS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Rating%20Stars.md#L125)

Use the [manual and ACT procedures](../Rating%20Stars.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
