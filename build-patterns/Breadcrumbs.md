---
title: "Build Breadcrumbs"
description: "Specify and verify the Breadcrumbs pattern in the host interface."
---

# Build Breadcrumbs

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Breadcrumbs to show where the current page sits in the site hierarchy. A breadcrumb component provides users with a clear and intuitive way to understand the hierarchy of the content, and to navigate back to previous sections of the website. Breadcrumbs are particularly useful for large websites or web applications with a deep and complex structure. Use Landmarks and Page Structure to place and name the breadcrumb navigation within the page. Compare it with Global Navigation and Site Menus so the hierarchy trail complements rather than duplicates other navigation.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L7) to select additional checks.

```gherkin
Feature: Breadcrumbs

  @BREADCRUMBS-01
  Scenario: The breadcrumbs list is contained within a `nav` HTML element
    Given a deep page has a breadcrumb trail and a separate primary navigation landmark
    When the person navigates by landmark
    Then The breadcrumbs list is contained within a `nav` HTML element.

  @BREADCRUMBS-02
  Scenario: The containing `nav` HTML element has the HTML attribute of `aria-label="breadcrumb"` with a reasonable value (not necessarily "br
    Given a page has several navigation landmarks including its breadcrumb trail
    When the person inspects the navigation name
    Then The containing `nav` HTML element has the HTML attribute of `aria-label="breadcrumb"` with a reasonable value (not necessarily "breadcrumb").

  @BREADCRUMBS-03
  Scenario: The breadcrumb items are implemented as list items in an `ol` or `ul` HTML element
    Given a catalogue item has at least two ancestor levels
    When the person reads the trail
    Then The breadcrumb items are implemented as list items in an `ol` or `ul` HTML element.

  @BREADCRUMBS-04
  Scenario: Ancestors are links
    Given the current page has a working link to a named ancestor
    When the person follows an ancestor
    Then Ancestors are links. The current page is identified and is not a link.

  @BREADCRUMBS-05
  Scenario: Only the breadcrumb list item representing the current page has an HTML attribute and value of `aria-current="page"`
    Given the trail identifies a current page and at least one ancestor
    When the person locates the current page
    Then Only the breadcrumb list item representing the current page has an HTML attribute and value of `aria-current="page"`

  @BREADCRUMBS-06
  Scenario: The visual separator used to divide each breadcrumb item is not read out by screen readers
    Given a trail includes visible decorative separators
    When the person reads the trail with a screen reader
    Then The visual separator used to divide each breadcrumb item is not read out by screen readers.
```

## Retrieval pack

- [Markup](../Breadcrumbs.md#markup) — which structure and relationships does the variant need?
- [Layout](../Breadcrumbs.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Breadcrumbs.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Breadcrumbs.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Use the breadcrumb matrix row for hierarchy, current-page state and ordinary links. Run the name and order checks with the supported screen reader. Keep numbered pagination evidence separate. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Inspect nav, ordered links and current marker and activate an ancestor. Automated checks can collect Landmark role and current item count. For agent-assisted review retain before and after observations. Human judgement: Can the person identify their level and return to an ancestor?

- `BREADCRUMBS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L82)
- `BREADCRUMBS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L83)
- `BREADCRUMBS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L84)
- `BREADCRUMBS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L85)
- `BREADCRUMBS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L86)
- `BREADCRUMBS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L87)

Use the [manual and ACT procedures](../Breadcrumbs.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
