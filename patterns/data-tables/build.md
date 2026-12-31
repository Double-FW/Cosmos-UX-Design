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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Data Tables matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

For lists and collections, trees, tree grids, interactive grids, record management, spreadsheets, apply the corresponding owning guidance and variant checks below; test actual navigation, state and task outcomes, not merely markup.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Data Tables

  @DATA-TABLES-01
  Scenario: Read a native data table
    Given a native data table has related values across rows and columns
    When the person reaches it and navigates across a row or down a column with a screen reader
    Then a descriptive caption identifies the table
    And appropriate row and column headers are available for each value
    And native header cells use th markup

  @DATA-TABLES-02
    Scenario: Interpret relationships in a data table
      Given a table contains relationships needed to interpret or compare its values
      When the person navigates the table
      Then the table is exposed as data

  @DATA-TABLES-03
  Scenario: Navigate a custom data table
    Given a custom non-editable table represents meaningful row and column relationships
    When the person navigates its cells with assistive technology
    Then the container exposes the table role, rows expose the row role and children expose appropriate cell or header roles
    And each value has the correct header context

  @DATA-TABLES-04
  Scenario: Read a table that overflows
    Given a table with distinct row and column labels overflows at a narrow width
    When the person scrolls within the table
    Then column headers stay above their data
    And row headers stay beside their data
    And cells do not wrap into another row or column

  @DATA-TABLES-05
  Scenario: Scroll an overflowing table with a keyboard
    Given a table overflows at a narrow width
    When the person scrolls its focused area to the last column
    Then the overflow cue is visible
    And focus is visible
    And every cell can be brought into view

  @DATA-TABLES-06
  Scenario: Read enlarged table cells
    Given a long table uses associated headers and may include a sticky header
    When the person enlarges text
    Then cells stay readable
    And cells remain associated with their headers

  @DATA-TABLES-07
  Scenario: Sort rows by a column
    Given at least two columns offer sorting
    When the person activates one column's sort button
    Then whole rows reorder
    And visible and exposed directions agree
    And only the current header exposes sort direction
    And focus stays on the activated button

  @DATA-TABLES-08
  Scenario: Read a table without scripts
    Given an overflowing table has an initial order and scripts are blocked
    When the person reloads the page
    Then the initial table is readable


  @DATA-TABLES-09
    Scenario: Read content arranged with a legacy layout table
      Given a legacy table is used only to position content
      When the person reads its content
      Then it does not create misleading table navigation
      And its content order remains meaningful

  @DATA-TABLES-10
  Scenario: Reflow a page around an overflowing table
    Given a table with distinct row and column labels overflows at a narrow width
    When the page is displayed at that width
    Then necessary two-dimensional scrolling stays within the table area
    And the surrounding page reflows

  @DATA-TABLES-11
  Scenario: Leave an overflowing table
    Given the table's scroll area has keyboard focus
    When the person presses Tab
    Then focus can leave the area

  @DATA-TABLES-12
  Scenario: Change a table's overflow
    Given the table uses a conditional scroll-area tab stop
    When its overflow changes
    Then the tab stop tracks whether the table overflows

  @DATA-TABLES-13
  Scenario: Read a zoomed table while scrolling
    Given a long table uses associated headers and may include a sticky header
    And page zoom is increased
    When the person scrolls the table
    Then cells stay readable
    And cells remain associated with their headers

  @DATA-TABLES-17
  Scenario: Focus a control near a sticky header
    Given a long zoomed table has associated headers and a sticky header
    When the person focuses a nearby control
    Then the sticky header stays aligned
    And it leaves controls and content readable and operable

  @DATA-TABLES-14
  Scenario: Change the sorted column
    Given at least two columns offer sorting and one is sorted
    When the person activates another column's sort button
    Then whole rows reorder
    And visible and exposed directions agree
    And only the current header exposes sort direction
    And focus stays on the activated button

  @DATA-TABLES-15
  Scenario: Scroll a baseline table by keyboard
    Given an overflowing baseline table is displayed without scripts
    When the person scrolls it with the keyboard
    Then the table scrolls

  @DATA-TABLES-16
  Scenario: Sort a baseline table without scripts
    Given an overflowing table has an initial order and offers baseline sorting
    And scripts are blocked
    When the person activates the baseline sort
    Then the sort works

  @DATA-TABLES-18
  Scenario: Read and act on a collection
    Given a labelled list contains distinct items and offers filtering and item actions
    When the person reads the list, uses an item action, filters and encounters an empty or failed load
    Then the item identity, order, action and current scope remain clear and keyboard focus has a useful destination
    And the result reflects the actual collection and the person can retry or leave it

  @DATA-TABLES-19
  Scenario: Navigate and select within a hierarchy
    Given a named tree has expanded and collapsed branches, leaves and a delayed child load
    When the person uses directional navigation, expands and collapses branches, selects an item and encounters a failed child load
    Then focus, hierarchy, expansion and selection reflect the visible accessible items
    And only the deliberate selection or activation occurs and recovery retains a meaningful location

  @DATA-TABLES-20
  Scenario: Navigate hierarchical tabular records
    Given a treegrid contains expandable parent rows and child rows with headers
    When the person navigates rows and cells, expands a branch, edits a supported cell and collapses or reloads the branch
    Then accessible hierarchy and header context agree and ordinary text editing is available while editing
    And focus remains logical after collapse and the accepted record value is correct

  @DATA-TABLES-21
  Scenario: Navigate and edit an interactive grid
    Given a labelled grid offers cell navigation, selection, an editor and partially rendered rows
    When the person navigates across cells, enters and exits editing, selects cells and sorts or filters records
    Then focus, selection and editing mode are distinct, keyboard entry and exit work and headers and positions remain truthful
    And only the deliberate operation changes the intended data and failures are recoverable

  @DATA-TABLES-22
  Scenario: Review and manage the intended records
    Given a record collection supports individual and bulk operations across pages and permissions
    When the person creates and edits a record, changes a filter, reviews a bulk action and encounters a partial failure
    Then the target scope, actual accepted versions and per-record results remain identifiable
    And no unselected or unauthorised record changes and the failed subset can be corrected without repeating completed work

  @DATA-TABLES-23
  Scenario: Edit and calculate a spreadsheet range
    Given a workbook contains labelled sheets, editable values, formulas and protected cells
    When the person navigates to a cell, edits a formula, applies a range or paste operation, corrects an error and undoes an edit
    Then the sheet, coordinate, range, formula and displayed result are distinguishable and correct
    And protected or unrelated values stay unchanged and saved/exported data preserves promised relationships
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Data%20Tables.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Scrolling and sticky headers](guide.md#scrolling-and-sticky-headers)
- [Sorting](guide.md#sorting)

- [Lists and collections](../../practices/page-structure.md#lists-and-collections)
- [Trees](guide.md#trees)
- [Tree grids](guide.md#tree-grids)
- [Interactive grids](guide.md#interactive-grids)
- [Record management](guide.md#record-management)
- [Spreadsheets](guide.md#spreadsheets)

## Verification and acceptance

Use the header association checks for native and custom data tables. Apply the scroll check to overflowing tables. Assess a legacy layout table separately and keep editable grids outside these original table-navigation tests; use the new local workspace checks for the applicable interactive variants. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Check actual header associations while reading and sorting and test keyboard scrolling at narrow widths. Automated checks can collect Header associations in supported fixtures and scroll position. For agent-assisted review retain before and after observations. Human judgement: Can the person compare values without losing the associated headers?

- `DATA-TABLES-01` · [Guide procedure and expected result](guide.md#data-tables-01)
- `DATA-TABLES-02` · Use one fixture containing both a genuine data table and a legacy layout table; assess each separately. Manually determine purpose from the content and task, considering whether row or column relationships are needed to interpret or compare values. Inspect the role exposed in the accessibility tree and the reading order. Prefer CSS layout when content only needs positioning. If purpose and exposed semantics disagree or are unclear, record the issue for review. Do not add legacy heuristic markers to force classification. Do not infer purpose from row, column or cell counts; width; borders or coloured rows; nested tables; embedded content; or the presence of `<caption>`, `<thead>`, `<tfoot>` or `<colgroup>` alone.  [Guide procedure and expected result](guide.md#data-tables-02)
- `DATA-TABLES-03` · [Guide procedure and expected result](guide.md#data-tables-03)
- `DATA-TABLES-04` · Scroll the same table at narrow width and compare headers and cells; assess surrounding page reflow separately.  [Guide procedure and expected result](guide.md#data-tables-04)
- `DATA-TABLES-05` · Tab to the area, scroll to the last column and Tab onward in the same fixture. Where the tab stop is conditional, widen and narrow the table again.  [Guide procedure and expected result](guide.md#data-tables-05)
- `DATA-TABLES-06` · Use a long table with associated headers. Enlarge text, then in a separate run increase page zoom, scroll and focus a nearby control. Check cell readability and header associations with or without a sticky header. Where a sticky header exists, check alignment and that content and controls remain readable and operable during text enlargement and throughout zooming, scrolling and focus.  [Guide procedure and expected result](guide.md#data-tables-06)
- `DATA-TABLES-07` · Activate one sort button twice and then a different column's button on the same table, checking each resulting state.  [Guide procedure and expected result](guide.md#data-tables-07)
- `DATA-TABLES-08` · Establish whether baseline sorting is offered before blocking scripts. Reload with scripts blocked, then try keyboard scrolling and any offered baseline sort in the same fixture. Apply 16 only where baseline sort is offered.  [Guide procedure and expected result](guide.md#data-tables-08)

- `DATA-TABLES-09` · Use the verification sequence for `DATA-TABLES-02` above.

- `DATA-TABLES-10` · Use the verification sequence for `DATA-TABLES-04` above.

- `DATA-TABLES-11` · Use the verification sequence for `DATA-TABLES-05` above.

- `DATA-TABLES-12` · Use the verification sequence for `DATA-TABLES-05` above.

- `DATA-TABLES-13` · Use the verification sequence for `DATA-TABLES-06` above.

- `DATA-TABLES-14` · Use the verification sequence for `DATA-TABLES-07` above.

- `DATA-TABLES-15` · Use the verification sequence for `DATA-TABLES-08` above.

- `DATA-TABLES-16` · Use the verification sequence for `DATA-TABLES-08` above.

- `DATA-TABLES-17` · Use the verification sequence for `DATA-TABLES-06` above.

- `DATA-TABLES-18` · Test list semantics, reading order, separate actions, filtering, loading, selection scope, reflow and focus after removal. [Guide procedure and expected result](guide.md#data-tables-18)
- `DATA-TABLES-19` · Test hierarchy and states, arrow keys, Home/End, typeahead, selection, pending and failed children, collapse and removal of focused descendants. [Guide procedure and expected result](guide.md#data-tables-19)
- `DATA-TABLES-20` · Test chosen keyboard model, hierarchy and headers, row and cell focus, editing and exit, sparse data, child failure and fallback. [Guide procedure and expected result](guide.md#data-tables-20)
- `DATA-TABLES-21` · Test directional navigation, boundaries, entry/exit, cell controls, editing, virtualisation, selection scope, sort/filter, reflow and failed save. [Guide procedure and expected result](guide.md#data-tables-21)
- `DATA-TABLES-22` · Test create/read/update/delete, validation, stale updates, authorisation, selection across pages, destructive review, partial failure, focus and alternate route. [Guide procedure and expected result](guide.md#data-tables-22)
- `DATA-TABLES-23` · Test known calculations, formula errors, edit/navigation modes, range controls, paste, protected cells, undo, sheet navigation, import/export and failures. [Guide procedure and expected result](guide.md#data-tables-23)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
