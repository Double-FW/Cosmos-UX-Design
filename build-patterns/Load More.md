---
title: "Build Load More"
description: "Specify and verify the Load More pattern in the host interface."
---

# Build Load More

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Load More to let people request another batch of results and continue from where they stopped. Use Load More when people are exploring a list and want to request more results without leaving the page. Automatic loading can move the reading position or make it hard to reach the content after the results. Give people a button to request each batch and provide working pagination as the baseline.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L10) to select additional checks.

```gherkin
Feature: Load More

  @LOAD-MORE-01
  Scenario: The URLs load the expected results and retain the query, filters and sort
    Given a paged fallback provides links through the first, middle and final results
    When Block scripts and follow the pagination links with the keyboard. Check the first, intermediate and final page where available.
    Then The URLs load the expected results and retain the query, filters and sort. The current page is identifiable. Unavailable links are absent and the skip link can reach the main content.

  @LOAD-MORE-02
  Scenario: The loading message is visible and available to assistive technology
    Given a focused Load more button can request another batch and the response can be delayed
    When Activate Load more with the keyboard. Delay the response and try activating it again.
    Then The loading message is visible and available to assistive technology. The first batch remains usable and only one request appends the next batch.

  @LOAD-MORE-03
  Scenario: The new results follow the earlier ones
    Given a batch is pending after the person activates Load more
    When the request completes while keyboard focus remains on Load more
    Then the new results follow the earlier ones and focus moves to the range marker
    And reading forward from the marker reaches the new results and Tab reaches the next available action

  @LOAD-MORE-07
  Scenario: Preserve focus when the person moves on during loading
    Given a batch is pending and the person has moved focus from Load more to another control
    When the request completes
    Then focus stays on the person's chosen control
    And the new result range is announced without interrupting the current action.

  @LOAD-MORE-04
  Scenario: Earlier results remain available after failure
    Given the results fixture can fail a batch request and replace its query when filters or sorting change
    When Force a failed response, then retry or follow the fallback link. If filters or sort are available, change them while a request is pending.
    Then Earlier results remain available after failure. Retry loads the intended batch once. An earlier response cannot add results to a newer selection.

  @LOAD-MORE-05
  Scenario: The interface communicates that there are no more results
    Given the service can return its final batch or an empty batch
    When Load the final batch. Repeat with a response that returns no further items.
    Then The interface communicates that there are no more results. Focus remains usable and the person can reach content after the results.

  @LOAD-MORE-06
  Scenario: Pagination and feedback remain usable
    Given the page uses a pending state and can add a batch at a narrow width
    When Narrow the viewport and repeat at increased zoom. Test loading with reduced motion enabled.
    Then Pagination and feedback remain usable. Visible text communicates progress even when animation is reduced.
```

## Retrieval pack

- [Markup](../Load%20More.md#markup) — which structure and relationships does the variant need?
- [Layout](../Load%20More.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Load%20More.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Load%20More.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Load%20More.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Pagination](../Load%20More.md#pagination)
- [Loading another batch](../Load%20More.md#loading-another-batch)

## Verification and acceptance

Use paged-navigation checks only for the numbered fallback. Use the local append, stale-response, focus and end-of-results scenarios on the enhancement, and record whether reading continued into the new batch. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Append, fail, retry and exhaust results and check count, focus and continuation. Automated checks can collect Added items, retry state and active element. For agent-assisted review retain before and after observations. Human judgement: Can the person resume from the first new item without rereading the list?

- `LOAD-MORE-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Load%20More.md#L100)
- `LOAD-MORE-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Load%20More.md#L101)
- `LOAD-MORE-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Load%20More.md#L102)
- `LOAD-MORE-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Load%20More.md#L103)
- `LOAD-MORE-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Load%20More.md#L104)
- `LOAD-MORE-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Load%20More.md#L105)

Use the [manual and ACT procedures](../Load%20More.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
