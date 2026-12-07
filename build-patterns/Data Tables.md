---
title: "Build Data Tables"
description: "Specify and verify the Data Tables pattern in the host interface."
---

# Build Data Tables

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Data Tables to keep headers and values associated when people compare or sort data. Use a data table when people need to compare values or look up information by row and column. A value can be hard to interpret if its header is missing or if the layout moves the value under a different header at a narrow width. Preserve the relationships in the markup and on screen.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L27) to select additional checks.

```gherkin
Feature: Data Tables

  @DATA-TABLES-01
  Scenario: A descriptive caption identifies the native table
    Given a native data table has a caption and related values across rows and columns
    When the tester follows this procedure: Inspect the markup. Navigate directly to the table with a screen reader. Move across a row and down a column.
    Then A descriptive caption identifies the native table. Data has row headers, column headers or both as appropriate. Native header cells use `th`. The correct headers are available for each value as the user navigates.

  @DATA-TABLES-02
  Scenario: A table is exposed as data when its cell relationships are meaningful to the task
    Given the fixture contains a genuine data table and a legacy layout table
    When the tester follows this procedure: Manually review the content and task supported by each `<table>`. Decide whether people need relationships across rows or columns to interpret or compare its values. Inspect the role exposed in the accessibility tree and the table’s reading order. Do not infer purpose from row, column or cell counts; width; borders or coloured rows; nested tables; embedded content; or the presence of `<caption>`, `<thead>`, `<tfoot>` or `<colgroup>` alone.
    Then A table is exposed as data when its cell relationships are meaningful to the task. If it is used only to position content, CSS layout is preferred. If a legacy layout table remains, its semantics do not create misleading table navigation and its content order remains meaningful. If purpose and exposed semantics disagree or remain unclear, record the issue for review; do not add legacy heuristic markers to force a classification.

  @DATA-TABLES-03
  Scenario: The container exposes the table role
    Given a custom non-editable table represents the same relationships as a native data table
    When the tester follows this procedure: For a custom table, inspect the accessibility tree and repeat the cell navigation.
    Then The container exposes the table role. Rows expose the row role and their children expose columnheader, rowheader or cell roles as applicable. Each value has the right header context.

  @DATA-TABLES-04
  Scenario: Column headers stay above their data and row headers stay beside their data
    Given a table with distinct row and column labels overflows its region at a narrow width
    When the tester follows this procedure: Narrow the viewport and inspect corresponding headers and cells before and after scrolling within the table.
    Then Column headers stay above their data and row headers stay beside their data. No cell wraps into another row or column. Any necessary two-dimensional scrolling stays within the table area and the surrounding page reflows.

  @DATA-TABLES-05
  Scenario: the overflow cue and focus are visible, every cell can be brought into view and focus can leave
    Given a table overflows at a narrow width
    When the person Tabs to its scroll area, scrolls to the last column and Tabs onward
    Then the overflow cue and focus are visible, every cell can be brought into view and focus can leave. Where the tab stop is conditional it tracks changes in overflow.

  @DATA-TABLES-06
  Scenario: cells stay readable and associated with their headers
    Given a long table uses associated headers and may include a sticky header
    When the person enlarges text, then separately zooms, scrolls and focuses a nearby control
    Then cells stay readable and associated with their headers. Any sticky header stays aligned and leaves controls and content readable and operable.

  @DATA-TABLES-07
  Scenario: whole rows reorder, the visible and exposed directions agree, only the current header exposes sort direction and focus stays on the activated button
    Given at least two columns offer sorting
    When the person activates one sort button twice and then activates another
    Then whole rows reorder, the visible and exposed directions agree, only the current header exposes sort direction and focus stays on the activated button.

  @DATA-TABLES-08
  Scenario: the initial table is readable, the overflow scrolls by keyboard and the baseline sort works where offered
    Given an overflowing table has an initial order
    When the person reloads with scripts blocked and tries the keyboard scroll and any baseline sort
    Then the initial table is readable, the overflow scrolls by keyboard and the baseline sort works where offered.
```

## Retrieval pack

- [Markup](../Data%20Tables.md#markup) — which structure and relationships does the variant need?
- [Layout](../Data%20Tables.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Data%20Tables.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Data%20Tables.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Scrolling and sticky headers](../Data%20Tables.md#scrolling-and-sticky-headers)
- [Sorting](../Data%20Tables.md#sorting)

## Verification and acceptance

Use the header association checks for native and custom data tables. Apply the scroll check to overflowing tables. Assess a legacy layout table separately and keep any editable grid outside these table-navigation tests. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Check actual header associations while reading and sorting and test keyboard scrolling at narrow widths. Automated checks can collect Header associations in supported fixtures and scroll position. For agent-assisted review retain before and after observations. Human judgement: Can the person compare values without losing the associated headers?

- `DATA-TABLES-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#L114)
- `DATA-TABLES-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#L115)
- `DATA-TABLES-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#L116)
- `DATA-TABLES-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#L117)
- `DATA-TABLES-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#L121)
- `DATA-TABLES-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#L122)
- `DATA-TABLES-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#L123)
- `DATA-TABLES-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#L124)

Use the [manual and ACT procedures](../Data%20Tables.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
