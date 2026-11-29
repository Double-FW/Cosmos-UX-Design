---
title: "Build Data Tables"
description: "Specify and verify the Data Tables pattern in the host interface."
---

# Build Data Tables

## Standalone build prompt

Build Data Tables to keep headers and values associated when people compare or sort data. Use a data table when people need to compare values or look up information by row and column. A value can be hard to interpret if its header is missing or if the layout moves the value under a different header at a narrow width. Preserve the relationships in the markup and on screen.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L27) to select additional checks.

```gherkin
Feature: Data Tables

  @DATA-TABLES-01
  Scenario: A descriptive caption identifies the native table
    Given the host offers the applicable Data Tables variant
    When the tester follows this procedure: Inspect the markup. Navigate directly to the table with a screen reader. Move across a row and down a column.
    Then A descriptive caption identifies the native table. Data has row headers, column headers or both as appropriate. Native header cells use `th`. The correct headers are available for each value as the user navigates.

  @DATA-TABLES-02
  Scenario: A table is exposed as data when its cell relationships are meaningful to the task
    Given the host offers the applicable Data Tables variant
    When the tester follows this procedure: Manually review the content and task supported by each `<table>`. Decide whether people need relationships across rows or columns to interpret or compare its values. Inspect the role exposed in the accessibility tree and the table’s reading order. Do not infer purpose from row, column or cell counts; width; borders or coloured rows; nested tables; embedded content; or the presence of `<caption>`, `<thead>`, `<tfoot>` or `<colgroup>` alone.
    Then A table is exposed as data when its cell relationships are meaningful to the task. If it is used only to position content, CSS layout is preferred. If a legacy layout table remains, its semantics do not create misleading table navigation and its content order remains meaningful. If purpose and exposed semantics disagree or remain unclear, record the issue for review; do not add legacy heuristic markers to force a classification.

  @DATA-TABLES-03
  Scenario: The container exposes the table role
    Given the host offers the applicable Data Tables variant
    When the tester follows this procedure: For a custom table, inspect the accessibility tree and repeat the cell navigation.
    Then The container exposes the table role. Rows expose the row role and their children expose columnheader, rowheader or cell roles as applicable. Each value has the right header context.

  @DATA-TABLES-04
  Scenario: Column headers stay above their data and row headers stay beside their data
    Given the host offers the applicable Data Tables variant
    When the tester follows this procedure: Narrow the viewport and inspect corresponding headers and cells before and after scrolling within the table.
    Then Column headers stay above their data and row headers stay beside their data. No cell wraps into another row or column. Any necessary two-dimensional scrolling stays within the table area and the surrounding page reflows.

  @DATA-TABLES-05
  Scenario: At a narrow width, Tab to an overflowing table
    Given the host offers the applicable Data Tables variant
    When the person browses or operates the applicable variant
    Then At a narrow width, Tab to an overflowing table. Scroll to its last column with the keyboard and then Tab onward. Check that the overflow cue and focus indicator are visible, that every cell can be brought into view and that focus can leave the area. If conditional focus is implemented, widen and narrow the viewport again to check that the tab stop responds to overflow.

  @DATA-TABLES-06
  Scenario: Increase text size and check that cell text remains readable without changing its header association
    Given the host offers the applicable Data Tables variant
    When the person browses or operates the applicable variant
    Then Increase text size and check that cell text remains readable without changing its header association. In a separate run, increase page zoom on a long table. Scroll down and focus a control near the sticky header if one is present. Check that the header stays aligned and leaves enough room to read and operate the table.

  @DATA-TABLES-07
  Scenario: Activate a sort button twice, then activate another column
    Given the host offers the applicable Data Tables variant
    When the person browses or operates the applicable variant
    Then Activate a sort button twice, then activate another column. Check the complete row order, the visible sort direction and the exposed sort direction. Confirm that focus stays on the activated button and that only the current header has `aria-sort`.

  @DATA-TABLES-08
  Scenario: Block scripts and reload
    Given the host offers the applicable Data Tables variant
    When the person browses or operates the applicable variant
    Then Block scripts and reload. Check that the table remains readable in its initial order and that an overflowing table still scrolls with the keyboard. Check any baseline sort offered by the service.
```

## Retrieval pack

- [Markup](../Data%20Tables.md#recommended-markup) — which structure and relationships does the variant need?
- [Layout](../Data%20Tables.md#recommended-layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Data%20Tables.md#recommended-behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Data%20Tables.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Scrolling and sticky headers](../Data%20Tables.md#scrolling-and-sticky-headers)
- [Sorting](../Data%20Tables.md#sorting)

## Verification and acceptance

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
