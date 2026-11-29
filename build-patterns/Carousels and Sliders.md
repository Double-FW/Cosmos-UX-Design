---
title: "Build Carousels and Sliders"
description: "Specify and verify the Carousels and Sliders pattern in the host interface."
---

# Build Carousels and Sliders

## Standalone build prompt

Build Carousels and Sliders to paged slides, scrolling lists and value inputs. Use a carousel when people benefit from browsing a short sequence of related content at their own pace. Slides add controls and can conceal information from people who scan, search the page or navigate by headings. Keep essential information and actions where people can find them directly.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L16) to select additional checks.

```gherkin
Feature: Carousels and Sliders

  @CAROUSELS-AND-SLIDERS-01
  Scenario: Focus stays visible and moves predictably
    Given the host offers the applicable Carousels and Sliders variant
    When the tester follows this procedure: Tab into the carousel. Activate both directions with Enter and Space in separate runs. Reach both ends, then Tab and Shift+Tab through the page.
    Then Focus stays visible and moves predictably. Inactive slide controls are skipped. Unavailable actions are identified and do nothing.

  @CAROUSELS-AND-SLIDERS-02
  Scenario: Names identify the collection, slides and buttons
    Given the host offers the applicable Carousels and Sliders variant
    When the tester follows this procedure: With a supported screen reader, find the collection, change slides and browse the result. Try each button by its visible label using supported voice control.
    Then Names identify the collection, slides and buttons. Position is available without duplicate announcements. Voice activation has the same effect as a click.

  @CAROUSELS-AND-SLIDERS-03
  Scenario: Both directions work without dragging
    Given the host offers the applicable Carousels and Sliders variant
    When the tester follows this procedure: Repeat by touch. If a swipe or drag is available, also change slides by tapping the controls without a gesture.
    Then Both directions work without dragging. Controls and visible slide content are usable.

  @CAROUSELS-AND-SLIDERS-04
  Scenario: Rotation is off initially and stops on focus entry or hover
    Given the host offers the applicable Carousels and Sliders variant
    When the tester follows this procedure: If rotation is offered, start it, enter by keyboard and repeat by hovering. Leave, then restart explicitly. Repeat with reduced motion enabled.
    Then Rotation is off initially and stops on focus entry or hover. It stays stopped until requested. The content remains usable without non-essential motion.

  @CAROUSELS-AND-SLIDERS-05
  Scenario: Text and controls remain usable
    Given the host offers the applicable Carousels and Sliders variant
    When the tester follows this procedure: Enlarge text to 200%, then separately narrow the viewport. Enable forced colours.
    Then Text and controls remain usable. Focus and current position are distinguishable. A scrolling list reveals focused items.

  @CAROUSELS-AND-SLIDERS-06
  Scenario: All content is reachable through the baseline or equivalent route
    Given the host offers the applicable Carousels and Sliders variant
    When the tester follows this procedure: Block scripts and reload. In a separate run, restore scripts and disable CSS. Test find-in-page and any ‘View all’ route.
    Then All content is reachable through the baseline or equivalent route. Behaviour remains understandable without styling and people have a reliable way to find the items.

  @CAROUSELS-AND-SLIDERS-07
  Scenario: The collections are distinguishable
    Given the host offers the applicable Carousels and Sliders variant
    When the tester follows this procedure: Where several carousels are present, read and use the surrounding page, then operate each carousel.
    Then The collections are distinguishable. Each control affects its own collection. Essential information stays available without traversing each sequence.

  @CAROUSELS-AND-SLIDERS-08
  Scenario: Value, units and limits make sense
    Given the host offers the applicable Carousels and Sliders variant
    When the tester follows this procedure: For a value slider, use the keyboard, tap without dragging and check the output with a supported screen reader, including touch where relevant.
    Then Value, units and limits make sense. The displayed value follows the control, and any alternative input changes the same setting.
```

## Retrieval pack

- [Markup](../Carousels%20and%20Sliders.md#recommended-markup) — which structure and relationships does the variant need?
- [Layout](../Carousels%20and%20Sliders.md#recommended-layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Carousels%20and%20Sliders.md#recommended-behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Carousels%20and%20Sliders.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Carousels%20and%20Sliders.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Paged carousel](../Carousels%20and%20Sliders.md#paged-carousel)
- [Horizontal scrolling list](../Carousels%20and%20Sliders.md#horizontal-scrolling-list)
- [Automatic advance](../Carousels%20and%20Sliders.md#automatic-advance)

## Verification and acceptance

Test slide boundaries, hidden controls, announcements and rotation separately from scroll lists and range inputs. Automated checks can collect Visible slide selection and focused descendant. For agent-assisted review retain before and after observations. Human judgement: Can the person find a later item, stop motion and continue reading without losing their place?

- `CAROUSELS-AND-SLIDERS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Carousels%20and%20Sliders.md#L151)
- `CAROUSELS-AND-SLIDERS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Carousels%20and%20Sliders.md#L152)
- `CAROUSELS-AND-SLIDERS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Carousels%20and%20Sliders.md#L153)
- `CAROUSELS-AND-SLIDERS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Carousels%20and%20Sliders.md#L154)
- `CAROUSELS-AND-SLIDERS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Carousels%20and%20Sliders.md#L155)
- `CAROUSELS-AND-SLIDERS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Carousels%20and%20Sliders.md#L156)
- `CAROUSELS-AND-SLIDERS-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Carousels%20and%20Sliders.md#L157)
- `CAROUSELS-AND-SLIDERS-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Carousels%20and%20Sliders.md#L158)

Use the [manual and ACT procedures](../Carousels%20and%20Sliders.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
