---
title: Charts, Graphs and Maps
description: Help people find, compare and act on information presented in charts, graphs and maps.
---

# Charts, Graphs and Maps

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [General embedded content](#general-embedded-content)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Start with what someone needs to find out or do. Use a chart to show a pattern, a table to compare exact values and a map to show where things are or how they relate in space. A sentence or list may answer a simple question more directly. A person who cannot use the graphic still needs enough information and control to do the task.

| User task | What to provide |
| --- | --- |
| Understand a trend or change | A clear title, the main finding and any exception or caveat that affects interpretation. |
| Compare or explore values | Structured data with labels, units and the relevant filters or selection. Keep more detail available than the headline conclusion. |
| Find a place or follow a route | Searchable locations or ordered directions, with the same relevant destinations, route options, landmarks and constraints as the map. |
| Explore a boundary or spatial relationship | A way to answer the relevant spatial question, such as which places fall inside an area or connect along a route. Include the boundary rule and uncertainty where these affect the decision. |

<span id="recommended-markup"></span>

## Markup

- Give the graphic a descriptive heading or caption. Name the measure, place, time period and units where they affect interpretation. Explain missing, suppressed, estimated or provisional values in text.
- For an informative image, use a short text alternative that identifies it and place the explanation or structured data nearby. Use [Functional Alternative Text](../../practices/functional-alternative-text.md#complex-graphics-and-inline-svg) for the graphic and [Infographics](../../practices/infographics.md) for editorial visuals. When adjacent content already gives the same information, mark the redundant graphic as decorative and keep its surrounding text available.
- Use [Data Tables](../data-tables/guide.md) for exact values. Provide a caption and meaningful row and column headers. For destinations use a list with descriptive names and links. For routes use an ordered list with start, end, turns and relevant obstacles or access conditions. Keep meaningful relationships in the HTML so people can navigate them at their own pace.
- Use native labelled inputs, buttons and links for search, filtering, zoom, reset and selection. Give location controls specific names, such as ‘Show Riverside Library’. Keep interactive controls outside any graphic hidden from assistive technology.

### Choose how to render a chart

Treat a static SVG as a single named image when people need to identify the graphic as a whole. Keep its explanation and structured data in nearby HTML. If the surrounding HTML already conveys the same information, hide the duplicate graphic from assistive technology.

Canvas draws the visual display. Provide its labels, values and relationships through HTML that people can navigate independently. Put filters, legends that change the view, and drill-down actions in native controls where practical. Keep data points out of the Tab sequence when they only represent values. Test the actual output of any chart library and version you plan to use.

<span id="recommended-layout"></span>

## Layout

Put the title, context and key finding where people encounter them with the graphic. Keep the table, directions or link to further detail close by, with a descriptive label. Place filters before the results they change. Let supporting content reflow around any chart or map that needs space to preserve its meaning.

Use direct labels, line styles, marker shapes or patterns so people can identify data without relying on colour. Keep labels and units readable at narrow widths and when text is enlarged. Preserve a meaningful scale when the layout or filter changes, and explain any change that affects comparison. Use [Colour, Contrast and Meaning](../../practices/colour-contrast-and-meaning.md) for contrast and forced colours.

Start quantitative bar axes at zero so differences in length represent differences in value. If a different baseline is necessary, explain it clearly and consider whether another chart would show the comparison more honestly. In a line chart, show gaps for missing observations and explain them. Use a distinct style and label for any estimate that bridges a gap.

<span id="recommended-behaviour"></span>

## Behaviour

### Let people explore and act

Make values and actions available without hover. If a map supports pan or zoom, offer ordinary controls for the relevant directions, zoom and reset. Provide click or tap alternatives to authored dragging as well as keyboard access. Keep page zoom available separately from the map’s zoom. Where locations depend on device permission, offer a manual search or address entry.

Let people use the list or directions to reach the same details and actions as on the map. Keep selection and filters consistent across presentations. Use a persistent detail area where someone needs to compare values or reread an action. Keep focus on the control that changed the view when it remains useful. If an update removes the focused item, move focus to the nearest meaningful control or result heading.

### Design dense and embedded maps

Start with a searchable location list when people need to find a service among many markers. Offer the same location details and actions from the list and map. Group nearby markers when that helps sighted users scan the map. Give each interactive cluster a name that includes its area and count, such as ‘Riverside: 2 locations’. Make it operable with a native button and let people narrow the list without tabbing through every marker. Explain what selecting a cluster does. Keep focus on its control when possible, and update the result count and scope together.

Give each map iframe a descriptive `title`. Verify that keyboard users can enter, use and leave the embedded map. Test its controls, popups, consent notices and full-screen mode where present. Keep the searchable results or directions on the host page so people can use them when the embed is blocked or unsuitable. A title identifies the frame. Access to the contents needs its own checks.

### Write indoor directions alongside the map

Name the entrance, floor and destination, then give one direction at a time between landmarks. Describe access conditions that affect a route decision, such as steps, staffed entrances, lift access and temporary closures. If a floor control changes the map, update the corresponding list or directions. Include the source and last verification date where changing conditions affect whether a route can be used. If a lift is out of service, identify the affected route and offer a verified alternative where available.

### Keep every presentation in sync

Use one applied set of data, filters and selections for the graphic, explanation, structured details and any download. Show loading, empty, failed and stale states plainly. Keep any earlier results identifiable as such if you retain them during an update. Use [persistent status feedback](../notifications-and-status-messages/guide.md#persistent-inline-feedback) for meaningful results and errors. Avoid announcing every mark or point as the view changes.

Keep the summary, data or route usable when scripts, map tiles or other enhancements fail. See [Progressive Enhancement](../../practices/progressive-enhancement.md).

### General embedded content

Follow the owning guidance for [Embedded content](../../practices/layout.md#embedded-content). The general embedding contract applies to other embedded experiences as well as charts and maps. Apply map-specific and comparative-data checks only to those actual variants.

<span id="reference-implementation"></span>

## Build this pattern

[Build Charts, Graphs and Maps](build.md) using the build prompt, acceptance scenarios and verification plan. Choose the variants that support the task.

<span id="filtered-chart-with-a-table-baseline"></span>

**Filtered chart.** Keep the chart, summary and table in step. Use a consistent scale for comparable views. Use stable identifiers and distinguish missing or suppressed values from zero.

<span id="searchable-locations-with-cluster-controls"></span>

**Searchable map.** Use the same location data for the full list, markers and cluster counts. Keep the details and actions available on the host page.

<span id="route-map-with-directions"></span>

**Route map.** Keep the map and ordered directions in step. Include distances, access conditions and uncertainty where they affect the route someone can choose.

<span id="testing-notes"></span>

## Testing Approach and ACT Scripts

Use the task identified at the start of design. Record the view, selected data, supported browser and assistive technology where relevant. Use a fixture with an outlier, a missing value or an unavailable route where it reflects the service.

| Method and action | Expected result |
| --- | --- |
| From the graphic and then from the structured alternative, identify the main finding and answer a follow-up question about a value or relationship. | Both presentations support the intended task. Units, caveats and relevant exceptions are available. |
| Change filters or the selected location. Compare the graphic, summary, structured details and any export. Repeat with an empty or failed result. | The presentations reflect the same scope and values. The result is clear, and stale data is identified if retained. |
| Use keyboard and a supported screen reader to reach details, reset or select an item and follow its action. Repeat with touch without dragging. | Controls have usable names and predictable focus. Essential details and actions are available without hover or a gesture. |
| Enlarge text, then test narrow width and forced colours separately. | Supporting text and controls reflow. Labels, series and focus remain distinguishable. |
| Find a location or follow a route using the alternative. Try without scripts, map tiles or location permission where applicable. | The route or location can still be found through the baseline. Relevant constraints and the route to recovery remain available. |
| Search by place name, choose a cluster, return to all areas and try an empty search. For embedded maps, repeat with the embed unavailable. | Counts match the applied search, the chosen area is clear, focus stays usable and locations remain available through the host page. |
| Follow an indoor route on another floor, then simulate a lift closure. | The directions and map identify the affected route, give the same current access information and show any verified alternative. |

Automate agreement between displayed values and filter state where possible. Use assistive technology and task testing to check whether people can interpret the information and complete the intended action.

### General embedded content checks

The general embedding contract applies to other embedded experiences as well as charts and maps. Apply map-specific and comparative-data checks only to those actual variants.

| Method and action | Expected result |
| --- | --- |
| <span id="cgm-08"></span> Test distinctive frame and document titles, keyboard entry/exit, internal controls, provider popup/full-screen and consent where offered, reflow, blocked dependency and actual alternative outcome. | The integrated and fallback routes support the intended task, not just a named frame. |

### Supplied QA scripts

- [Alternative Text Test Criteria](../../qa/supplied/alternative-text.md) — Apply to image alternatives where relevant. Test interactive exploration separately.

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

## Sources

- [W3C technique H64: Naming an iframe](https://www.w3.org/WAI/WCAG22/Techniques/html/H64)
- [ACCESSIBILITY.md: Maps accessibility guidance](https://github.com/mgifford/ACCESSIBILITY.md/blob/1dec2d33dfa461a5bcef2a595775068c48aa3c54/examples/MAPS_ACCESSIBILITY_BEST_PRACTICES.md)
- [ACCESSIBILITY.md: Charts and graphs accessibility guidance](https://github.com/mgifford/ACCESSIBILITY.md/blob/1dec2d33dfa461a5bcef2a595775068c48aa3c54/examples/CHARTS_GRAPHS_ACCESSIBILITY_BEST_PRACTICES.md)
- [Double-FW Inclusive Design of Charts, Graphs, Maps and Dynamic Complex Graphics](https://github.com/Double-FW/Accessible_Charts_Graphs_and_Maps/blob/16f4d7c77200c129fe0ed81c1f815e283d6ebb1d/Inclusive_Design_Charts_Maps_and_Complex_Graphics.md)
- [W3C WAI: Complex Images](https://www.w3.org/WAI/tutorials/images/complex/)
- [Government Analysis Function: Publishing charts](https://analysisfunction.civilservice.gov.uk/support/communicating-analysis/introduction-to-data-visualisation-e-learning/module-10-publishing-charts/)
- [W3C WCAG guidance: Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
