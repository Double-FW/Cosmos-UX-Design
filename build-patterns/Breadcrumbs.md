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
  Scenario: Find the trail among page landmarks
    Given a deep page has a breadcrumb trail and separate primary navigation
    When the person moves through page landmarks
    Then the trail is contained in a navigation landmark

  @BREADCRUMBS-02
  Scenario: Distinguish the trail from other navigation
    Given a page has a breadcrumb trail and other navigation landmarks
    When the person encounters the trail using assistive technology
    Then its accessible name identifies it as breadcrumb navigation and distinguishes it from the other landmarks

  @BREADCRUMBS-03
  Scenario: Understand the hierarchy
    Given an item page has at least two ancestor levels
    When the person reads the breadcrumb trail
    Then its items form a list in hierarchy order ending with the current page

  @BREADCRUMBS-04
  Scenario: Return to an ancestor
    Given a breadcrumb trail has a named ancestor link and an unlinked current page
    When the person activates the ancestor link with keyboard, pointer or touch
    Then the browser opens that ancestor and its breadcrumb identifies the new current page

  @BREADCRUMBS-05
  Scenario: Identify the current page
    Given a breadcrumb trail contains at least one ancestor and a current page
    When the person reads the trail
    Then the last item identifies the current page visually and exposes aria-current as page
    And no ancestor is marked as the current page

  @BREADCRUMBS-06
  Scenario: Read the trail without decorative separators
    Given a breadcrumb trail has visible decorative separators between items
    When the person reads the trail with a screen reader
    Then the labels and links are available in order without the separators being announced
```

## Retrieval pack

- [Markup](../Breadcrumbs.md#markup) — which structure and relationships does the variant need?
- [Layout](../Breadcrumbs.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Breadcrumbs.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Breadcrumbs.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Use the breadcrumb matrix row for hierarchy, current-page state and ordinary links. Run the name and order checks with the supported screen reader. Keep numbered pagination evidence separate. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Inspect the named nav, list, ancestor links and current-page marker. Activate an ancestor and check the resulting trail; inspect the destination separately. Automated checks can collect landmark roles and current-item count, but a supported screen reader is needed to check the name, reading order and decorative separators. Ask a reviewer whether the hierarchy and destination labels make sense.

- `BREADCRUMBS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L82)
- `BREADCRUMBS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L83)
- `BREADCRUMBS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L84)
- `BREADCRUMBS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L85)
- `BREADCRUMBS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L86)
- `BREADCRUMBS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Breadcrumbs.md#L87)

Use the [manual and ACT procedures](../Breadcrumbs.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
