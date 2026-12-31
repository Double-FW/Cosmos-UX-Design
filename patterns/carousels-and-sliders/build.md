---
title: "Build Carousels and Sliders"
description: "Specify and verify the Carousels and Sliders pattern in the host interface."
---

# Build Carousels and Sliders

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Carousels and Sliders to paged slides, scrolling lists and value inputs. Use a carousel when people benefit from browsing a short sequence of related content at their own pace. Slides add controls and can conceal information from people who scan, search the page or navigate by headings. Keep essential information and actions where people can find them directly.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Carousels and Sliders matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Use the applicable local checks for media gallery. Distinguish passive presentation from interactive controls and apply imported suites only to their actual variants.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Carousels and Sliders

  @CAROUSELS-AND-SLIDERS-01
  Scenario: Change a carousel slide by keyboard
    Given a paged carousel has three slides and an inactive slide contains a link
    When the person activates a direction control with Enter or Space
    Then the requested slide is shown
    And focus remains visible and predictable
    And controls in inactive slides are skipped

  @CAROUSELS-AND-SLIDERS-02
  Scenario: Identify and operate a carousel
    Given a manual carousel has named collection, slides and direction controls
    When the person finds it and changes slide using keyboard or a supported voice command
    Then the names identify the collection, slides and controls
    And the current position is available without duplicate announcements
    And voice activation has the same effect as a click

  @CAROUSELS-AND-SLIDERS-03
  Scenario: Change slides without dragging
    Given a paged carousel has touch-operable controls for both directions
    When the person taps the direction controls
    Then slides change in both directions without a swipe or drag
    And the controls and visible slide remain usable

  @CAROUSELS-AND-SLIDERS-04
  Scenario: Stop optional rotation
    Given a carousel offers optional rotation and starts paused
    When the person starts rotation and then moves keyboard focus into the carousel or hovers over it
    Then rotation stops and remains stopped until the person explicitly restarts it
    And the content remains usable with reduced motion

  @CAROUSELS-AND-SLIDERS-05
  Scenario: Use a collection with changed display settings
    Given the variant has long labels and a horizontal list with focusable items
    When the person navigates the collection
    Then text and controls remain usable
    And focus is distinguishable
    And current position is distinguishable
    And a scrolling list reveals focused items

  @CAROUSELS-AND-SLIDERS-06
  Scenario: Reach carousel content without enhancement
    Given a collection has a baseline or equivalent route to all items
    When the person opens it with scripts blocked
    Then all items remain reachable through that route
    When CSS is unavailable
    Then the behaviour remains understandable and the person has a reliable way to find the items

  @CAROUSELS-AND-SLIDERS-07
  Scenario: Use multiple carousel collections
    Given a page has two named carousels alongside essential content
    When the person operates a carousel
    Then the collections are distinguishable
    And each control affects its own collection
    And essential information is available without traversing each sequence

  @CAROUSELS-AND-SLIDERS-08
  Scenario: Increase a volume range by keyboard
    Given a native volume range starts at 50 per cent with bounds of 0 and 100 and a step of 10
    When the person increases the value once by keyboard
    Then it changes to 60 per cent
    And visual and assistive technology values match


  @CAROUSELS-AND-SLIDERS-09
  Scenario: Reach the end of a finite carousel
    Given a finite carousel has three slides and an inactive slide contains a link
    When the person reaches either end
    Then the unavailable direction is identified
    And the unavailable direction does not change the slide
    And Tab and Shift+Tab can continue through the page

  @CAROUSELS-AND-SLIDERS-10
  Scenario: Decrease a volume range at its minimum
    Given the same volume range is at its minimum of 0 per cent
    When the person attempts another keyboard decrease
    Then it stays at 0 per cent
    And visual and assistive technology values match

  @CAROUSELS-AND-SLIDERS-11
  Scenario: Set a volume range with one pointer
    Given the same native volume range is available
    When the person sets a valid value such as 70 per cent by tap or another single-pointer action
    Then visual and assistive technology values match the selection

  @CAROUSELS-AND-SLIDERS-12
  Scenario: Use an alternate volume control
    Given an alternate numeric volume control is available
    When the person changes its value
    Then it changes the same volume setting

  @CAROUSELS-AND-SLIDERS-13
  Scenario: Browse a gallery and return from the viewer
    Given a gallery contains distinct images with alternatives, identified thumbnails, and an optional larger viewer
    When the person browses items without swiping, opens a later item, reads its information and returns, then encounters a failed image
    Then the current item and its meaningful information are clear and viewing is distinct from selecting
    And focus and browsing position return logically and the unavailable image has a meaningful fallback
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Carousels%20and%20Sliders.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Paged carousel](guide.md#paged-carousel)
- [Horizontal scrolling list](guide.md#horizontal-scrolling-list)
- [Automatic advance](guide.md#automatic-advance)
- [Value sliders](guide.md#value-sliders)

- [Media gallery](guide.md#media-gallery)

## Verification and acceptance

Apply the supplied carousel suite to paged slides. Use the scroll-list checks for native scrolling and the range scenario for numeric values. During optional rotation, test user-started changes separately from automatic movement and record what is announced. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Test slide boundaries, hidden controls, announcements and rotation separately from scroll lists and range inputs. Automated checks can collect Visible slide selection and focused descendant. For agent-assisted review retain before and after observations. Human judgement: Can the person find a later item, stop motion and continue reading without losing their place?

- `CAROUSELS-AND-SLIDERS-01` · Tab into the same three-slide carousel. Operate both directions with Enter and Space in separate runs, reach each end and check the unavailable direction without assuming a disabled control can receive focus. Continue through the page with Tab and Shift+Tab.  [Guide procedure and expected result](guide.md#carousels-and-sliders-01)
- `CAROUSELS-AND-SLIDERS-02` · [Guide procedure and expected result](guide.md#carousels-and-sliders-02)
- `CAROUSELS-AND-SLIDERS-03` · [Guide procedure and expected result](guide.md#carousels-and-sliders-03)
- `CAROUSELS-AND-SLIDERS-04` · [Guide procedure and expected result](guide.md#carousels-and-sliders-04)
- `CAROUSELS-AND-SLIDERS-05` · Run with text enlarged to 200 per cent, then separately narrow the viewport. Enable forced colours and check the applicable display conditions. Observe the text, controls, focus, position and focused items in each run.  [Guide procedure and expected result](guide.md#carousels-and-sliders-05)
- `CAROUSELS-AND-SLIDERS-06` · [Guide procedure and expected result](guide.md#carousels-and-sliders-06)
- `CAROUSELS-AND-SLIDERS-07` · Read and use the surrounding page and operate both carousels; inspect the effect of each control separately.  [Guide procedure and expected result](guide.md#carousels-and-sliders-07)
- `CAROUSELS-AND-SLIDERS-08` · Start at 50, increase once, then decrease to minimum and attempt another decrease. In a separate run, check that a tap or other single-pointer action can select a valid value without dragging; a missing alternative is a failure. After each selection, compare the visual value with the value read by a supported screen reader, including during the sequence of decreases. Check that any alternate numeric control changes the same setting.  [Guide procedure and expected result](guide.md#carousels-and-sliders-08)

- `CAROUSELS-AND-SLIDERS-09` · Use the verification sequence for `CAROUSELS-AND-SLIDERS-01` above.

- `CAROUSELS-AND-SLIDERS-10` · Use the verification sequence for `CAROUSELS-AND-SLIDERS-08` above.

- `CAROUSELS-AND-SLIDERS-11` · Use the verification sequence for `CAROUSELS-AND-SLIDERS-08` above.

- `CAROUSELS-AND-SLIDERS-12` · Use the verification sequence for `CAROUSELS-AND-SLIDERS-08` above.

- `CAROUSELS-AND-SLIDERS-13` · Test thumbnails, item identity, order, boundaries and alternatives, keyboard, single tap, screen reader, reflow, unavailable media and viewer dismissal/return. [Guide procedure and expected result](guide.md#carousels-and-sliders-13)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
