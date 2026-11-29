---
title: "Build Accordion"
description: "Specify and verify the Accordion pattern in the host interface."
---

# Build Accordion

## Standalone build prompt

Build Accordion to let people expand and scan related sections. Use an accordion to help people scan two or more related sections and open the ones they need. Collapsing sections can reduce scrolling, but it can also hide information people need to finish a task. Keep essential instructions visible. Use a single Disclosure for one section. For cross-cutting guidance on hidden states, focus and accessibility-tree exposure, see Visually Hidden Content and ARIA and Screen Reader Usability.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L14) to select additional checks.

```gherkin
Feature: Accordion

  @ACCORDION-01
  Scenario: The group has at least two control–panel pairs
    Given the host offers the applicable Accordion variant
    When the tester follows this procedure: Inspect the document structure. Find each control and its panel.
    Then The group has at least two control–panel pairs. Each panel follows its control or enclosing heading in source order.

  @ACCORDION-02
  Scenario: Each input opens or closes the correct panel
    Given the host offers the applicable Accordion variant
    When the tester follows this procedure: Tab to each header. Press Enter to open a closed panel and Space to close an open panel where closing is allowed. Repeat the allowed transitions with a mouse and touch.
    Then Each input opens or closes the correct panel. During keyboard activation, focus stays on the header.

  @ACCORDION-03
  Scenario: The control stays visible, looks interactive and has a label that identifies its panel
    Given the host offers the applicable Accordion variant
    When the tester follows this procedure: Inspect each header when open and closed, including in forced colours. Read the label and listen to its accessible name and state with a screen reader.
    Then The control stays visible, looks interactive and has a label that identifies its panel. A visible marker communicates the state. The screen reader exposes the control, its name and state.

  @ACCORDION-04
  Scenario: The button references the correct panel
    Given the host offers the applicable Accordion variant
    When the tester follows this procedure: Inspect each custom button and panel before and after activation.
    Then The button references the correct panel. `aria-expanded` is `true` when open and `false` when closed. Every affected button updates when the visible panel changes.

  @ACCORDION-05
  Scenario: The closed content is invisible, absent from screen reader navigation and skipped by Tab
    Given the host offers the applicable Accordion variant
    When the tester follows this procedure: Start with a collapsed panel. Read past the control with a screen reader and Tab past it. Return to the control, open the panel and repeat. Close it again where allowed.
    Then The closed content is invisible, absent from screen reader navigation and skipped by Tab. Once open, it follows its control in reading order and its interactive elements are reachable. After closing, the content leaves reading and focus order again.

  @ACCORDION-06
  Scenario: Open two panels in sequence
    Given the host offers the applicable Accordion variant
    When the person browses or operates the applicable variant
    Then Open two panels in sequence. In an independent group, both stay open. In a single-open group, the first closes. If the last panel may close, activate its header again and check that the group can have no open panels.

  @ACCORDION-07
  Scenario: If one panel must stay open, Tab to its button and listen for the expanded and disabled states
    Given the host offers the applicable Accordion variant
    When the person browses or operates the applicable variant
    Then If one panel must stay open, Tab to its button and listen for the expanded and disabled states. Activate it and confirm that the panel stays open. Open another panel and verify that the disabled state moves to its button while both controls remain reachable.

  @ACCORDION-08
  Scenario: If bulk controls are provided, activate Expand all and then Collapse all
    Given the host offers the applicable Accordion variant
    When the person browses or operates the applicable variant
    Then If bulk controls are provided, activate Expand all and then Collapse all. Check every panel and control state after each action. Focus stays on the bulk control used.

  @ACCORDION-09
  Scenario: Where the guide supports links into panels, open a direct URL targeting a collapsed panel, then follow an in-page link to a differ
    Given the host offers the applicable Accordion variant
    When the person browses or operates the applicable variant
    Then Where the guide supports links into panels, open a direct URL targeting a collapsed panel, then follow an in-page link to a different collapsed panel. Check that the target becomes visible and that reading and keyboard navigation can continue from it.

  @ACCORDION-10
  Scenario: Block JavaScript and reload
    Given the host offers the applicable Accordion variant
    When the person browses or operates the applicable variant
    Then Block JavaScript and reload. Check that native panels can be opened and that custom panels remain readable as baseline content. In a separate run, disable CSS with scripts enabled. Check that the labels and content remain readable, the controls still operate and collapsed panels stay hidden.

  @ACCORDION-11
  Scenario: Increase text size and check that labels wrap and remain legible
    Given the host offers the applicable Accordion variant
    When the person browses or operates the applicable variant
    Then Increase text size and check that labels wrap and remain legible. In a separate check, narrow the viewport and confirm the labels, indicators and controls fit without overlap and the panel still follows its own control.
```

## Retrieval pack

- [Markup](../Accordion.md#recommended-markup) — which structure and relationships does the variant need?
- [Layout](../Accordion.md#recommended-layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Accordion.md#recommended-behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Accordion.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Grouped panels](../Accordion.md#grouped-panels)
- [Links to a section](../Accordion.md#links-to-a-section)

## Verification and acceptance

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
