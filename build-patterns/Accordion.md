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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Accordion matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Accordion

  @ACCORDION-01
  Scenario: Find a section in an accordion group
    Given a native or custom accordion contains at least two control and panel pairs
    When the person reads through the group
    Then each labelled control is followed in source order by its own panel or its panel content when open

  @ACCORDION-02
  Scenario: Open a panel with Enter
    Given an accordion panel is collapsed and may be closed after opening
    When the person presses Enter on its header
    Then that panel opens
    And its header exposes the expanded state
    And focus stays on the header

  @ACCORDION-03
  Scenario: Find an accordion panel
    Given an accordion has distinct labels and panels in open and closed states
    When the person encounters a header visually or with a screen reader
    Then its visible label identifies its panel
    And it looks interactive
    And its visible marker shows its open or closed state
    And it exposes its name
    And it exposes its expanded or collapsed state

  @ACCORDION-04
  Scenario: Open a custom accordion panel
    Given a custom accordion has a button associated with each panel
    When the person opens a closed panel
    Then its button references its panel and exposes aria-expanded true
    And any other affected panel and button update together

  @ACCORDION-05
  Scenario: Pass a collapsed panel
    Given a collapsed panel contains text and a focusable link
    When the person reads or tabs past its header
    Then the hidden text and link are skipped

  @ACCORDION-06
  Scenario: Open two independent panels
    Given an independent accordion has its first panel open and a second panel closed
    When the person opens the second panel
    Then both panels remain open

  @ACCORDION-07
  Scenario: Try to close the required open panel
    Given one accordion panel must remain open and its header is expanded
    When the person activates that header
    Then the panel remains open

  @ACCORDION-08
  Scenario: Expand all accordion panels
    Given an accordion offers bulk controls
    When the person activates Expand all
    Then every panel and control reflects the expanded state
    And focus stays on the control used

  @ACCORDION-09
  Scenario: Open a direct link to a closed panel
    Given a direct link targets content in a closed panel
    When the person loads that link
    Then the target becomes visible
    And reading and keyboard navigation continue from the target

  @ACCORDION-10
  Scenario: Use accordions without scripts
    Given native and enhanced accordions have baseline content
    When the person loads them with scripts blocked
    Then native accordions remain operable
    And enhanced content remains readable

  @ACCORDION-11
  Scenario: Enlarge accordion labels
    Given an accordion contains long labels
    When the person enlarges the text
    Then labels wrap and remain legible
    And indicators and controls fit without overlap
    And each panel follows its own control


  @ACCORDION-12
  Scenario: Close a panel with Space
    Given the same kind of accordion panel is open and may be closed
    When the person presses Space on its header
    Then that panel closes
    And its header exposes the collapsed state
    And focus stays on the header

  @ACCORDION-13
  Scenario: Open a panel by pointer or touch
    Given an accordion panel is collapsed and may be closed after opening
    When the person clicks or taps its header
    Then that panel opens

  @ACCORDION-14
  Scenario: Close a panel by pointer or touch
    Given the same kind of accordion panel is open and may be closed
    When the person clicks or taps its header
    Then that panel closes

  @ACCORDION-15
  Scenario: Close a custom accordion panel
    Given a custom accordion has a button associated with each panel and an open panel that may be closed
    When the person closes that panel
    Then its button references its panel and exposes aria-expanded false
    And any other affected panel and button update together

  @ACCORDION-16
  Scenario: Read an opened panel
    Given an accordion panel with text and a focusable link is collapsed
    When the person opens its header
    Then its text follows the header in reading order
    And its link can receive focus

  @ACCORDION-17
  Scenario: Close an opened panel
    Given an accordion panel with text and a focusable link is open and may be closed
    When the person closes its header
    Then its content is hidden visually
    And its content leaves reading and keyboard focus order

  @ACCORDION-18
  Scenario: Open two panels in a single-open group
    Given a single-open accordion has its first panel open and a second panel closed
    When the person opens the second panel
    Then only the second panel remains open

  @ACCORDION-19
  Scenario: Close the last open panel
    Given an accordion allows the last open panel to close
    When the person closes that panel
    Then no panels remain open

  @ACCORDION-20
  Scenario: Open another required panel
    Given one accordion panel must remain open and its header is expanded
    When the person opens another panel
    Then both headers remain reachable
    And the expanded and disabled states follow the new open panel

  @ACCORDION-21
  Scenario: Collapse all accordion panels
    Given an accordion offers bulk controls
    When the person activates Collapse all
    Then every panel and control reflects the collapsed state
    And focus stays on the control used

  @ACCORDION-22
  Scenario: Follow an in-page link to a closed panel
    Given an in-page link targets content in a closed panel
    When the person follows that link
    Then the target becomes visible
    And reading and keyboard navigation continue from the target

  @ACCORDION-23
  Scenario: Use accordions without styles
    Given native and enhanced accordions have baseline content and scripts are enabled
    When the person loads them with CSS disabled
    Then labels remain readable
    And collapsed panels remain hidden

  @ACCORDION-24
  Scenario: Narrow an accordion layout
    Given an accordion contains long labels
    When the person narrows the viewport
    Then labels wrap and remain legible
    And indicators and controls fit without overlap
    And each panel follows its own control
```

## Retrieval pack

- [Markup](../Accordion.md#markup) — which structure and relationships does the variant need?
- [Layout](../Accordion.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Accordion.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Accordion.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Accordion.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Grouped panels](../Accordion.md#grouped-panels)
- [Links to a section](../Accordion.md#links-to-a-section)

## Verification and acceptance

For native details, observe the expanded state exposed by the browser. Apply authored aria-expanded and button-to-panel checks to custom accordions. Test independent, exclusive and one-open-required groups separately where offered. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Test native and custom variants separately and verify state, associated content and exclusive behaviour where configured. Automated checks can collect Button state, native open state and reachable descendants. For agent-assisted review retain before and after observations. Human judgement: Can the person find a section and compare content where multiple panels can open?

- `ACCORDION-01` · [Guide procedure and expected result](../Accordion.md#accordion-01)
- `ACCORDION-02` · Use the same closable accordion variant. Check the keyboard open-to-close sequence and the allowed open and close transitions separately with mouse and touch. Keep existing verification and add entries for 12–14. In separate mouse and touch runs, open and then close the same panel with consecutive activations.  [Guide procedure and expected result](../Accordion.md#accordion-02)
- `ACCORDION-03` · Check both states visually and with the supported screen reader.  [Guide procedure and expected result](../Accordion.md#accordion-03)
- `ACCORDION-04` · Open and, where permitted, close the same custom panel; inspect each affected button and panel after each transition. Add an entry for `ACCORDION-15`.  [Guide procedure and expected result](../Accordion.md#accordion-04)
- `ACCORDION-05` · Follow the same panel from collapsed, past its header, back to open, and then close where allowed. Check reading and keyboard navigation in the appropriate environments. Add entries for `ACCORDION-16` and `17`.  [Guide procedure and expected result](../Accordion.md#accordion-05)
- `ACCORDION-06` · For each supported independent and single-open variant, start from a state the variant permits. Open the first panel and then the second; check both. Run 19 only where the last panel may close. Add entries for 18 and 19.  [Guide procedure and expected result](../Accordion.md#accordion-06)
- `ACCORDION-07` · In the same required-open group, activate the open header and then open another panel; check both headers and states. Add an entry for 20.  [Guide procedure and expected result](../Accordion.md#accordion-07)
- `ACCORDION-08` · Activate the two controls in turn on the same applicable group and inspect every panel and associated control. Add an entry for 21.  [Guide procedure and expected result](../Accordion.md#accordion-08)
- `ACCORDION-09` · Load a direct link and then follow an in-page link to a different closed panel. Add an entry for 22.  [Guide procedure and expected result](../Accordion.md#accordion-09)
- `ACCORDION-10` · Run scripts-blocked and CSS-disabled conditions separately for each applicable variant. Add an entry for 23.  [Guide procedure and expected result](../Accordion.md#accordion-10)
- `ACCORDION-11` · Run enlarged text and a narrow viewport separately. Add an entry for 24.  [Guide procedure and expected result](../Accordion.md#accordion-11)

- `ACCORDION-12` · Use the verification sequence for `ACCORDION-02` above.

- `ACCORDION-13` · Use the verification sequence for `ACCORDION-02` above.

- `ACCORDION-14` · Use the verification sequence for `ACCORDION-02` above.

- `ACCORDION-15` · Use the verification sequence for `ACCORDION-04` above.

- `ACCORDION-16` · Use the verification sequence for `ACCORDION-05` above.

- `ACCORDION-17` · Use the verification sequence for `ACCORDION-05` above.

- `ACCORDION-18` · Use the verification sequence for `ACCORDION-06` above.

- `ACCORDION-19` · Use the verification sequence for `ACCORDION-06` above.

- `ACCORDION-20` · Use the verification sequence for `ACCORDION-07` above.

- `ACCORDION-21` · Use the verification sequence for `ACCORDION-08` above.

- `ACCORDION-22` · Use the verification sequence for `ACCORDION-09` above.

- `ACCORDION-23` · Use the verification sequence for `ACCORDION-10` above.

- `ACCORDION-24` · Use the verification sequence for `ACCORDION-11` above.

Use the [manual and ACT procedures](../Accordion.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
