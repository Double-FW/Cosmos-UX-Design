---
title: "Build Accordion"
description: "Specify and verify the Accordion pattern in the host interface."
---

# Build Accordion

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Accordion to let people expand and scan related sections. Use an accordion to help people scan two or more related sections and open the ones they need. Collapsing sections can reduce scrolling, but it can also hide information people need to finish a task. Keep essential instructions visible. Use a single Disclosure for one section. For cross-cutting guidance on hidden states, focus and accessibility-tree exposure, see Visually Hidden Content and ARIA and Screen Reader Usability.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L14) to select additional checks.

```gherkin
Feature: Accordion

  @ACCORDION-01
  Scenario: The group has at least two control–panel pairs
    Given a native or custom accordion contains at least two control–panel pairs
    When the tester follows this procedure: Inspect the document structure. Find each control and its panel.
    Then The group has at least two control–panel pairs. Each panel follows its control or enclosing heading in source order.

  @ACCORDION-02
  Scenario: Each input opens or closes the correct panel
    Given an accordion has one collapsed panel and another panel that can close
    When the tester follows this procedure: Tab to each header. Press Enter to open a closed panel and Space to close an open panel where closing is allowed. Repeat the allowed transitions with a mouse and touch.
    Then Each input opens or closes the correct panel. During keyboard activation, focus stays on the header.

  @ACCORDION-03
  Scenario: The control stays visible, looks interactive and has a label that identifies its panel
    Given an accordion contains short, distinct panel labels and can be inspected in both states
    When the tester follows this procedure: Inspect each header when open and closed, including in forced colours. Read the label and listen to its accessible name and state with a screen reader.
    Then The control stays visible, looks interactive and has a label that identifies its panel. A visible marker communicates the state. The screen reader exposes the control, its name and state.

  @ACCORDION-04
  Scenario: The button references the correct panel
    Given a custom accordion uses a button associated with each panel
    When the tester follows this procedure: Inspect each custom button and panel before and after activation.
    Then The button references the correct panel. `aria-expanded` is `true` when open and `false` when closed. Every affected button updates when the visible panel changes.

  @ACCORDION-05
  Scenario: The closed content is invisible, absent from screen reader navigation and skipped by Tab
    Given a closable panel contains both readable text and a focusable control
    When the tester follows this procedure: Start with a collapsed panel. Read past the control with a screen reader and Tab past it. Return to the control, open the panel and repeat. Close it again where allowed.
    Then The closed content is invisible, absent from screen reader navigation and skipped by Tab. Once open, it follows its control in reading order and its interactive elements are reachable. After closing, the content leaves reading and focus order again.

  @ACCORDION-06
  Scenario: both remain open in an independent group and only the second stays open in a single-open group
    Given two panels can be opened
    When the person opens them in sequence
    Then both remain open in an independent group and only the second stays open in a single-open group. Closing the last panel leaves none open where allowed.

  @ACCORDION-07
  Scenario: the first activation leaves the panel open
    Given one panel must remain open
    When the person activates its expanded header and then opens another panel
    Then the first activation leaves the panel open. Both headers remain reachable and the expanded and disabled states follow the new open panel.

  @ACCORDION-08
  Scenario: every panel and control reflects the action and focus stays on the control used
    Given bulk controls are available
    When the person uses Expand all and Collapse all in turn
    Then every panel and control reflects the action and focus stays on the control used.

  @ACCORDION-09
  Scenario: each target becomes visible and reading and keyboard navigation continue from it
    Given links can target content within closed panels
    When the person loads a direct link and then follows an in-page link to a different closed panel
    Then each target becomes visible and reading and keyboard navigation continue from it.

  @ACCORDION-10
  Scenario: native accordions remain operable without scripts and enhanced content is readable
    Given native and enhanced accordions have baseline content
    When the person loads each with scripts blocked and repeats with CSS disabled and scripts enabled
    Then native accordions remain operable without scripts and enhanced content is readable. Without CSS the labels remain readable and collapsed panels remain hidden.

  @ACCORDION-11
  Scenario: labels wrap and remain legible
    Given the accordion contains long labels
    When the person enlarges the text and separately narrows the viewport
    Then labels wrap and remain legible. Indicators and controls fit without overlap and each panel follows its own control.
```

## Retrieval pack

- [Markup](../Accordion.md#markup) — which structure and relationships does the variant need?
- [Layout](../Accordion.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Accordion.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Accordion.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Grouped panels](../Accordion.md#grouped-panels)
- [Links to a section](../Accordion.md#links-to-a-section)

## Verification and acceptance

For native details, observe the expanded state exposed by the browser. Apply authored aria-expanded and button-to-panel checks to custom accordions. Test independent, exclusive and one-open-required groups separately where offered. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Test native and custom variants separately and verify state, associated content and exclusive behaviour where configured. Automated checks can collect Button state, native open state and reachable descendants. For agent-assisted review retain before and after observations. Human judgement: Can the person find a section and compare content where multiple panels can open?

- `ACCORDION-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L96)
- `ACCORDION-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L97)
- `ACCORDION-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L98)
- `ACCORDION-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L99)
- `ACCORDION-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L100)
- `ACCORDION-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L104)
- `ACCORDION-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L105)
- `ACCORDION-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L106)
- `ACCORDION-09` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L107)
- `ACCORDION-10` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L108)
- `ACCORDION-11` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#L109)

Use the [manual and ACT procedures](../Accordion.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
