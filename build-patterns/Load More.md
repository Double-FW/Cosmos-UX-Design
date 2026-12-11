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
  Scenario: Navigate paged results without scripts
    Given a results set has working page links and an active query, filter and sort order
    When the person follows a page link with scripts blocked
    Then the requested results load with the same query, filter and sort order
    And the current page is identifiable, unavailable previous or next links are absent, and the skip link reaches main content

  @LOAD-MORE-02
  Scenario: Wait for another batch
    Given a results list has a focused Load more button and its next response is delayed
    When the person activates the button and tries to activate it again while the request is pending
    Then a loading message is visible and available to assistive technology
    And the earlier results remain usable and the same batch is requested only once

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
  Scenario: Recover from a failed batch and discard a stale response
    Given a request for more results can fail and the page offers retry or a fallback link
    When the request fails
    Then earlier results remain available and the person can retry or follow the fallback
    When the person retries successfully
    Then the intended batch is added once
    When a filter or sort choice changes while another batch is pending
    Then a response for the earlier selection cannot add results to the new selection

  @LOAD-MORE-05
  Scenario: Reach the end of the results
    Given the person can request another batch of results
    When the final batch arrives or the response contains no further items
    Then the interface communicates that there are no more results
    And focus remains usable and the person can reach content after the results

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

- `LOAD-MORE-07` · Delay the next batch, move focus to another control, then complete the response. Check that focus stays there and the result range is announced.

Use the [manual and ACT procedures](../Load%20More.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
