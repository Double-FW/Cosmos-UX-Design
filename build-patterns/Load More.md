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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Load More matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Load More

  @LOAD-MORE-01
  Scenario: Open a results page without scripts
    Given results have working page links and an active query, filter and sort order
    When the person follows a page link with scripts blocked
    Then requested results load with the same query, filter and sort order
    And the current page is identifiable

  @LOAD-MORE-02
  Scenario: Wait for another batch
    Given a results list has a focused Load more button and its next response is delayed
    When the person activates the button and tries to activate it again while the request is pending
    Then a loading message is visible and available to assistive technology
    And the earlier results remain usable and the same batch is requested only once

  @LOAD-MORE-03
  Scenario: Receive a new results batch
    Given a batch is pending after the person activates Load more
    When the request completes while keyboard focus remains on Load more
    Then new results follow the earlier ones
    And focus moves to the range marker
    And reading forward reaches the new results
    And Tab reaches the next available action

  @LOAD-MORE-07
  Scenario: Preserve focus when the person moves on during loading
    Given a batch is pending and the person has moved focus from Load more to another control
    When the request completes
    Then focus stays on the person's chosen control
    And the new result range is announced without interrupting the current action.

  @LOAD-MORE-04
  Scenario: Recover from a failed results batch
    Given a request for more results can fail and the page offers retry or a fallback link
    When the request fails
    Then earlier results remain available
    And the person can retry or follow the fallback

  @LOAD-MORE-05
  Scenario: Reach the end of the results
    Given the person can request another batch of results
    When the final batch arrives or the response contains no further items
    Then the interface communicates that there are no more results
    And focus remains usable and the person can reach content after the results

  @LOAD-MORE-06
  Scenario: Read loading feedback at a narrow width
    Given a page can add a batch and has a pending state at a narrow width
    When the person requests another batch
    Then pagination and feedback remain usable
    And visible text communicates progress


  @LOAD-MORE-08
  Scenario: View pagination boundaries without scripts
    Given a results page has loaded with scripts blocked
    When the page is displayed
    Then unavailable previous or next links are absent

  @LOAD-MORE-11
  Scenario: Skip to results without scripts
    Given a results page has loaded with scripts blocked
    When the person activates the skip link
    Then the skip link reaches main content

  @LOAD-MORE-09
  Scenario: Retry a failed results batch
    Given a batch request failed and retry is available
    When the person retries successfully
    Then the intended batch is added once

  @LOAD-MORE-10
  Scenario: Discard a stale batch response
    Given a batch is pending when the filter or sort selection changes
    When a response for the earlier selection arrives
    Then it cannot add results to the new selection
```

## Retrieval pack

- [Markup](../Load%20More.md#markup) — which structure and relationships does the variant need?
- [Layout](../Load%20More.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Load%20More.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Load%20More.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Load%20More.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Pagination](../Load%20More.md#pagination)
- [Loading another batch](../Load%20More.md#loading-another-batch)

## Verification and acceptance

Use paged-navigation checks only for the numbered fallback. Use the local append, stale-response, focus and end-of-results scenarios on the enhancement, and record whether reading continued into the new batch. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Append, fail, retry and exhaust results and check count, focus and continuation. Automated checks can collect Added items, retry state and active element. For agent-assisted review retain before and after observations. Human judgement: Can the person resume from the first new item without rereading the list?

- `LOAD-MORE-01` · Follow pagination with scripts blocked; check the current marker, available boundary links and the skip link on the returned page.  [Guide procedure and expected result](../Load%20More.md#load-more-01)
- `LOAD-MORE-02` · [Guide procedure and expected result](../Load%20More.md#load-more-02)
- `LOAD-MORE-03` · Complete the pending request while focus remains on Load more; read from the range marker and press Tab.  [Guide procedure and expected result](../Load%20More.md#load-more-03)
- `LOAD-MORE-04` · In the same fixture, fail a request and retry it successfully; then change filter or sort while another batch is pending and release its stale response. Check that it adds no results to the new selection.  [Guide procedure and expected result](../Load%20More.md#load-more-04)
- `LOAD-MORE-05` · [Guide procedure and expected result](../Load%20More.md#load-more-05)
- `LOAD-MORE-06` · At narrow width, test loading; repeat at increased zoom. Test loading with reduced motion enabled and confirm visible text communicates progress even when animation is reduced.  [Guide procedure and expected result](../Load%20More.md#load-more-06)

- `LOAD-MORE-07` · Delay the next batch, move focus to another control, then complete the response. Check that focus stays there and the result range is announced.

- `LOAD-MORE-08` · Use the verification sequence for `LOAD-MORE-01` above.

- `LOAD-MORE-09` · Use the verification sequence for `LOAD-MORE-04` above.

- `LOAD-MORE-10` · Use the verification sequence for `LOAD-MORE-04` above.

- `LOAD-MORE-11` · Use the verification sequence for `LOAD-MORE-01` above.

Use the [manual and ACT procedures](../Load%20More.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
