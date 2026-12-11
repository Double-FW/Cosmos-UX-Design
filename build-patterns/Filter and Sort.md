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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L8) to select additional checks.

```gherkin
Feature: Filter and Sort

  @FILTER-AND-SORT-01
  Scenario: Only the intended criteria change
    Given a submitted query has at least two sort orders and a filter with matching items
    When the tester follows this procedure: Start from a results URL with a query. Apply a filter, change the sort order and then change the filter again.
    Then Only the intended criteria change. The results, current indicators and URL agree for navigation-based controls. The other choices and search query remain in effect.

  @FILTER-AND-SORT-02
  Scenario: Labels and selection states are available
    Given the filter form offers a native radio group or checkboxes
    When the tester follows this procedure: In a form, change a radio or checkbox with the keyboard, then apply the choices.
    Then Labels and selection states are available. Where applying opens a new view, the explicit Apply action initiates navigation.

  @FILTER-AND-SORT-03
  Scenario: Focus stays on the trigger when it opens
    Given a narrow layout places some filter links behind a closed More filters control
    When the tester follows this procedure: At a narrow width, Tab to More filters and open it. Tab through the revealed links, then close the list.
    Then Focus stays on the trigger when it opens. The first revealed link follows it. Each visible choice is reachable once. Hidden links are skipped after closing.

  @FILTER-AND-SORT-04
  Scenario: The focused link stays usable, the current choice remains identifiable and the overflow control stays visible
    Given a horizontal or wrapping filter-link row has both a current item and a focused link
    When the tester follows this procedure: Increase text size, then narrow the viewport while a filter link has focus. Check the current selection and repeat with forced colours.
    Then The focused link stays usable, the current choice remains identifiable and the overflow control stays visible.

  @FILTER-AND-SORT-05
  Scenario: Every choice in the baseline can still be reached and applied
    Given the service offers working baseline filter and sort routes
    When the tester follows this procedure: Block scripts and reload, then apply a filter and sort.
    Then Every choice in the baseline can still be reached and applied. A horizontal baseline brings focused links into view.

  @FILTER-AND-SORT-06
  Scenario: The results state is clear, any waiting message is available where needed, and the person can revise or clear the choices
    Given an applied filter can produce zero results and an in-place update can be delayed
    When the tester follows this procedure: Apply a filter that produces no matches. Where results update in place, repeat with a screen reader and a slow response.
    Then The results state is clear, any waiting message is available where needed, and the person can revise or clear the choices. In-place updates leave focus usable.
```

## Retrieval pack

- [Markup](../Filter%20and%20Sort.md#markup) — which structure and relationships does the variant need?
- [Layout](../Filter%20and%20Sort.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Filter%20and%20Sort.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Filter%20and%20Sort.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Filter%20and%20Sort.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Choosing and applying options](../Filter%20and%20Sort.md#choosing-and-applying-options)
- [Revealing overflow choices](../Filter%20and%20Sort.md#revealing-overflow-choices)

## Verification and acceptance

Run the native field-state check on a filter form and the disclosure checks only on the collapsed filter-link variant. Apply paged-navigation procedures only when results have numbered pages. Record applied filters, sort and the result scope after each transition. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Apply, clear and combine filters, sort, navigate back and repeat with zero results. Automated checks can collect Filter values, URL and item count. For agent-assisted review retain before and after observations. Human judgement: Can the person tell what changed and recover their results?

- `FILTER-AND-SORT-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Filter%20and%20Sort.md#L99)
- `FILTER-AND-SORT-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Filter%20and%20Sort.md#L100)
- `FILTER-AND-SORT-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Filter%20and%20Sort.md#L101)
- `FILTER-AND-SORT-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Filter%20and%20Sort.md#L102)
- `FILTER-AND-SORT-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Filter%20and%20Sort.md#L103)
- `FILTER-AND-SORT-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Filter%20and%20Sort.md#L104)

Use the [manual and ACT procedures](../Filter%20and%20Sort.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
