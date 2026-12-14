---
title: "Build Filter and Sort"
description: "Specify and verify the Filter and Sort pattern in the host interface."
---

# Build Filter and Sort

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Filter and Sort to help people narrow results and change their order. Use filters to help people narrow results to what matters to them. Use sorting to change the order of those results. Show the current choices and make it clear which results they affect, including when some choices move behind an overflow control.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Filter and Sort matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Filter and Sort

  @FILTER-AND-SORT-01
  Scenario: Change the sort of filtered results
    Given filtered results have a submitted query and at least two sort orders
    When the person changes the sort order
    Then results reflect the filter and sort
    And current indicators reflect the filter and sort
    And the query remains in effect

  @FILTER-AND-SORT-02
  Scenario: Choose and apply form filters
    Given a filter form has labelled radio buttons or checkboxes and an Apply button
    When the person changes a selection with the keyboard
    Then the control exposes its label and selected state without opening a new view
    When the person activates Apply
    Then the selected choices are applied and any intended navigation occurs

  @FILTER-AND-SORT-03
  Scenario: Open overflow filters
    Given a narrow layout has closed More filters with hidden links
    And focus is on the More filters control
    When the person activates More filters
    Then it exposes its expanded state
    And focus remains on the control

  @FILTER-AND-SORT-04
  Scenario: Keep a filter link usable during resizing
    Given a horizontal or wrapping filter-link row has a current item and a focused link
    And text size has been increased
    When the person narrows the viewport while the link has focus
    Then the focused link stays usable
    And the current choice remains identifiable
    And the overflow control stays visible

  @FILTER-AND-SORT-05
  Scenario: Use the baseline choices
    Given the service provides baseline filter and sort routes
    When the person opens results with scripts blocked and applies a filter and sort order
    Then the available baseline choices can be reached and applied
    And a focused link in a horizontal strip is brought into view

  @FILTER-AND-SORT-06
  Scenario: Recover from no matching results
    Given an in-place filter update can be delayed and a choice can produce no matches
    When the person applies that filter
    Then a waiting message is available where needed without moving focus
    When the update finishes with no matches
    Then the result is clear and the person can revise or clear the filter

  @FILTER-AND-SORT-08
  Scenario: Change an applied filter
    Given filtered results have a submitted query and selected sort order
    When the person changes the filter
    Then the selected sort remains in effect
    And the query remains in effect
    And navigation-based controls produce a URL agreeing with displayed results

  @FILTER-AND-SORT-09
  Scenario: Enter overflow filters
    Given More filters is open and focus is on its control
    When the person presses Tab
    Then focus reaches the first revealed filter link

  @FILTER-AND-SORT-10
  Scenario: Close overflow filters
    Given More filters is open and focus is on its control
    When the person activates More filters
    Then it exposes its collapsed state
    And the hidden links are skipped by Tab
```

## Retrieval pack

- [Markup](../Filter%20and%20Sort.md#markup) — which structure and relationships does the variant need?
- [Layout](../Filter%20and%20Sort.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Filter%20and%20Sort.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Filter%20and%20Sort.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Filter%20and%20Sort.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Choosing and applying options](../Filter%20and%20Sort.md#choosing-and-applying-options)
- [Revealing overflow choices](../Filter%20and%20Sort.md#revealing-overflow-choices)

## Verification and acceptance

Run the native field-state check on a filter form and the disclosure checks only on the collapsed filter-link variant. Apply paged-navigation procedures only when results have numbered pages. Record applied filters, sort and the result scope after each transition. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Apply, clear and combine filters, sort, navigate back and repeat with zero results. Automated checks can collect Filter values, URL and item count. For agent-assisted review retain before and after observations. Human judgement: Can the person tell what changed and recover their results?

- `FILTER-AND-SORT-01` · In the same results journey, apply a filter, change the sort, then change the filter again. Check results and current indicators against both choices and the retained query after the sort change. After the final filter change, check the sort, query and, for navigation-based controls, that the URL agrees with the results. URL checks at earlier transitions are supplementary.  [Guide procedure and expected result](../Filter%20and%20Sort.md#filter-and-sort-01)
- `FILTER-AND-SORT-02` · [Guide procedure and expected result](../Filter%20and%20Sort.md#filter-and-sort-02)
- `FILTER-AND-SORT-03` · At a narrow width, focus and open More filters, Tab to the first revealed link, return to the same control and close it. Check the state and Tab order after each transition in the same fixture.  [Guide procedure and expected result](../Filter%20and%20Sort.md#filter-and-sort-03)
- `FILTER-AND-SORT-04` · Increase text size, then narrow the viewport while the same filter link has focus. Check the current selection and repeat with forced colours. Exercise both horizontal and wrapping variants where offered.  [Guide procedure and expected result](../Filter%20and%20Sort.md#filter-and-sort-04)
- `FILTER-AND-SORT-05` · [Guide procedure and expected result](../Filter%20and%20Sort.md#filter-and-sort-05)
- `FILTER-AND-SORT-06` · [Guide procedure and expected result](../Filter%20and%20Sort.md#filter-and-sort-06)

- `FILTER-AND-SORT-08` · Use the verification sequence for `FILTER-AND-SORT-01` above.

- `FILTER-AND-SORT-09` · Use the verification sequence for `FILTER-AND-SORT-03` above.

- `FILTER-AND-SORT-10` · Use the verification sequence for `FILTER-AND-SORT-03` above.

Use the [manual and ACT procedures](../Filter%20and%20Sort.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
