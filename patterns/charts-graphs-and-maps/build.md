---
title: "Build Charts, Graphs and Maps"
description: "Specify and verify accessible charts, location maps and route maps in the host interface."
---

# Build Charts, Graphs and Maps

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build the views people need to understand a finding, compare values, find a place or follow a route. Confirm the task, variants, authoritative data source, supported browsers, input methods and assistive technology. Agree what people should still be able to do when scripts, map tiles, an embedded provider or location permission are unavailable.

- **Charts and graphs.** Pair the graphic with its finding, units, qualifications and exact values in a labelled, structured alternative. Derive the graphic, summary, tables and any export from the same applied data and filters. Keep scales comparable across views and identify missing, estimated or suppressed values. Provide an initial table that stays readable when scripts fail.
- **Location maps.** Provide a searchable list on the host page with the same details and actions as the map. Search by name or area. Where clustering is useful, name each cluster button with its area and result count. Selecting a cluster narrows the list to that area, and clearing the area filter keeps the search text. Derive markers, counts and links to location details from the same records. Keep manual search available when location permission is unavailable.
- **Route maps.** Give people ordered directions alongside the map. Include the start, destination, relevant turns, landmarks, distances and access conditions. For indoor routes, include entrances and floors. Keep both views in step when conditions change and show a verified alternative when available. Give enough context for people to judge uncertainty.
- **Shared interaction.** Use labelled native controls where possible. Keep details and actions available without hover or dragging. Preserve useful focus during updates and provide persistent feedback for loading, empty and failed states. Keep controls, focus and labels usable at narrow widths, with enlarged text and in forced colours.

Record the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template) for the interactive variants. Deliver the rendered interface, the contract checked against it and evidence for each applicable scenario.

Use the applicable owning practice and local checks for embedded content. The general embedding contract applies to other embedded experiences as well as charts and maps. Apply map-specific and comparative-data checks only to those actual variants. Test actual task outcomes and distinguish planned acceptance from executed results.

Apply the applicable specialist contract and local verification for dashboard, trace waterfall. Distinguish observed outcomes from planned acceptance and keep product-specific permissions and dependencies explicit.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Charts, graphs and maps support equivalent tasks through structured alternatives

  @CGM-01
  Scenario: Filter related chart views
    Given a chart and table show data with an explicitly missing value
    When the person changes the applied filter
    Then chart, summary, table and any export reflect the same filter scope and values
    And the missing value remains distinguishable from zero

  @CGM-02
  Scenario: Search locations and select an area
    Given a searchable map and list show locations grouped into named areas
    When the person searches for a location, selects a matching cluster and then resets the area
    Then the markers, counts and list reflect the current search and area
    And the list offers the same location details and actions as the map

  @CGM-03
  Scenario: Follow a route when an access condition changes
    Given a route map and ordered directions show an indoor route that uses a lift
    When the relevant lift becomes unavailable
    Then both views identify the affected route and access condition
    And people can follow a verified alternative when one is available

  @CGM-04
  Scenario: Find the same information without the enhanced view
    Given the host exposes a baseline table, location list or ordered directions
    When scripts, map tiles, the embed or location permission are unavailable as applicable
    Then the baseline still supports the intended value, location or route task
    And the interface makes any remaining limitation or next action clear

  @CGM-05
  Scenario: Reach details and recover after an update
    Given a filter or location control changes the content it presents
    When the person operates it without hover or dragging and the update returns no results or fails
    Then the scope, outcome and available recovery are clear
    And focus remains on a meaningful control or result heading

  @CGM-06
  Scenario: Enter, use and leave an embedded map with a keyboard
    Given a host page offers a working embedded map and an independent location list
    When the person enters the map, uses its zoom or location controls, dismisses any popup and continues to the next host control
    Then the frame and its controls are identifiable, keyboard focus stays visible and the person can leave the map
    And the location list remains usable if the embed is blocked

  @CGM-07
  Scenario: Compare chart scales after filtering
    Given filtered chart views are intended for comparison
    When the person compares those views
    Then the scale stays consistent

  @CGM-08
  Scenario: Use embedded content and an equivalent alternative
    Given a host contains a titled embedded experience, controls before and after it, and an independent accessible task route
    When the person enters, operates and exits the embed, uses its supported full-screen or dialog controls and repeats the task with the dependency blocked
    Then the embed and provider context are identifiable, focus and reading order remain usable and actual loading or failure is clear
    And the alternative achieves the same essential task without requiring the unavailable embed or unrelated permission

  @CGM-09
  Scenario: Monitor and investigate a dashboard with partial failure
    Given a dashboard shows multiple labelled measures, a global date filter and a configurable panel where supported, and one data source can fail
    When the person changes the filter, compares values using structured alternatives, opens detail, then encounters a failed refresh and reorders a panel where offered
    Then filter scope, timestamps, units, visible and structured values and authorised detail remain consistent, with stale or unavailable data identified
    And focus, valid selections and confirmed layout remain recoverable, and any layout change is possible without dragging

  @CGM-10
  Scenario: Inspect overlapping and nested timed spans
    Given a synthetic trace includes concurrent operations, a nested failed span and an incomplete interval
    When the person expands a parent, locates the failed span, changes the time window without dragging, then collapses or filters the parent
    Then span identity, parent relationship, timings, units, missing values and error remain understandable in visual and structured views
    And focus and selection remain logical and hidden spans do not retain focusable descendants
```

## Retrieval pack

- [Charts, Graphs and Maps guide](guide.md) for variant decisions, including dense maps and indoor directions.
- [Data Tables build companion](../data-tables/build.md) for associated table headers and values.
- [Filter and Sort build companion](../filter-and-sort/build.md) for applying, updating and clearing filters.
- [Functional Alternative Text](../../practices/functional-alternative-text.md#complex-graphics-and-inline-svg) for describing informative graphics.
- [Design practices testing matrix](../../testing-matrix/Design%20Practices.md) for applicable canonical tests and evidence.

- [Embedded content](../../practices/layout.md#embedded-content)

- [Dashboard](guide.md#dashboard)
- [Trace waterfall](guide.md#trace-waterfall)

## Verification and acceptance

Apply the embedded-map check only where the provider map is interactive. Evaluate the location list as its own route and verify the supported provider build separately from a simulated failure.

| Scenario | Check and evidence |
| --- | --- |
| CGM-01 | In the same fixture, filter and compare the chart, summary, table and any export; check any intended comparison views use consistent scales. Include an explicitly missing value.  Compare the rendered values, units and filter state across views against a fixture. Ask a tester to answer the same comparison question from the chart and the structured alternative. |
| CGM-07 | Use the verification sequence for CGM-01 above. |
| CGM-02 | Record the search, selected area, visible locations and cluster counts at each step. Verify keyboard and touch operation and follow a location action from the list. |
| CGM-03 | Compare the route and directions before and after a simulated lift closure. Ask a tester to find the affected step and a usable alternative where one is available. |
| CGM-04 | Block the applicable dependency in separate runs. Record the fallback content and whether someone can still complete the original task. |
| CGM-05 | Record focus, status and recovery in empty and failed states. Repeat with supported keyboard, screen reader and touch combinations. Check enlarged text and forced colours separately. |
| CGM-06 | Record how keyboard focus enters, operates and leaves the provider frame. Check popups and any full-screen or consent controls present in the host. Repeat the location task with the embed blocked. |
| CGM-08 | Test distinctive frame and document titles, keyboard entry/exit, internal controls, provider popup/full-screen and consent where offered, reflow, blocked dependency and actual alternative outcome. [Guide procedure and expected result](guide.md#cgm-08) |
| CGM-09 | Use synthetic multi-panel data, compare filter scope and values, test partial failure, obsolete responses, detail navigation, reflow, keyboard and screen reader, and add/reorder/cancel where supported. [Guide procedure and expected result](guide.md#cgm-09) |
| CGM-10 | Compare timeline, structured rows and detail against a controlled trace; use keyboard, single tap, screen reader, zoom, time-range changes, filtering and collapse. [Guide procedure and expected result](guide.md#cgm-10) |

Use the [owning guide’s testing approach](guide.md#testing-approach-and-act-scripts) for further checks. Record the build, fixture, environment, expected and observed results, and evidence for each applicable scenario.
