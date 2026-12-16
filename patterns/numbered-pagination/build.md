---
title: "Build Numbered Pagination"
description: "Specify and verify Numbered Pagination in the host interface."
---

# Build Numbered Pagination

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Use numbered pagination for a collection where people benefit from opening a specific page, sharing their place or returning to it. Use [Load More](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/patterns/load-more/guide.md) for browsing that adds results in place. A service can provide both if the displayed routes and boundaries stay understandable.

Confirm the relevant variants, host constraints, browsers, input modes and supported assistive technology. Fill in the [Component Semantics Contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template) for each variant and attach evidence from the rendered interface.

Place ordinary page links in a labelled navigation landmark. Build working URLs for numbered pages and Previous and Next. Mark exactly one current page within each displayed pagination set using `aria-current="page"`. Give numeric controls enough context, such as ‘Page 3’. If a page has more than one pagination set, name landmarks so people can identify the collection each set controls.

Use an ellipsis as text when it explains a gap in the numbers shown. Keep it out of the Tab order. When the omitted range matters, give people the relevant information in words.

Give each page its own route. Preserve the query, applied filters and sort order across links. When a change produces a different result set, use the first page of that selection and make the result scope clear. Omit Previous on the first page and Next on the last page. If the person opens a page that no longer exists, explain what changed and give them a working route.

For a full page load, provide the updated page title, results context and early skip route. For an in-place enhancement, apply the [client-side routing focus contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/practices/client-side-routing.md#back-and-forward). Back and Forward should restore the expected query, page and usable reading position. If a request fails while updating in place, retain the last loaded results and current-page indicator, and let the person retry or use the working link.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Numbered Pagination

  @PAGINATION-01
  Scenario: Open the requested page
    Given a filtered and sorted collection has at least three working pages
    When the person follows a numbered link and opens the same URL directly
    Then both routes show the same page, filter and sort, and expose the right page as current

  @PAGINATION-02
  Scenario: Check first and last page boundaries
    Given a pager has distinct first, middle and last pages, with abbreviated numbers on narrow screens
    When the person reaches both ends by keyboard and then uses the narrow layout
    Then available destinations work, unavailable directions are absent and any ellipsis adds no keyboard stop

  @PAGINATION-03
  Scenario: Start a changed result set
    Given page 3 is current and an available filter produces only one page
    When the person changes the filter
    Then page 1 of the new scope is shown and the previously chosen sort is retained where it still applies

  @PAGINATION-04
  Scenario: Go back through results history
    Given pages 1, 2 and 3 were visited with a query and filter and the enhancement updates history
    When the person activates Back from page 3
    Then page 2 returns with the same query and filter
    And focus or reading position follows the host's documented restoration behaviour

  @PAGINATION-05
  Scenario: Recover from a failed request
    Given the current results are available and the next-page request can fail
    When the person follows Next, sees a failure and retries or follows the working baseline link
    Then the existing results and current page remain identifiable during failure and recovery reaches the requested page

  @PAGINATION-06
  Scenario: Go forward through results history
    Given the person returned from page 3 to page 2 with a query and filter
    When the person activates Forward
    Then page 3 returns with the same query and filter
    And the reading position is usable
```

## Retrieval pack

- [Owning guide and layout](guide.md#layout)
- [Relevant Cosmos checks](guide.md#testing-approach-and-act-scripts)
- [Filter and Sort](../filter-and-sort/guide.md)
- [Client-side Routing history](../../practices/client-side-routing.md#back-and-forward)
- [Load More baseline pagination](../load-more/guide.md#behaviour)

## Verification and acceptance

Use the [supplied Paged Navigation suite](../../qa/supplied/paged-navigation.md) with the [Cosmos applicability notes](../../qa/Review.md#contradictions-and-applicability). Apply it to actual numbered routes. Verify the meaning of any ellipsis in the context of the available links.

| Scenario | Verification and evidence |
| --- | --- |
| PAGINATION-01 | Browser and screen reader. Compare URL, item IDs and exposed current state. |
| PAGINATION-02 | Keyboard and browser. Record focus order and active links. |
| PAGINATION-03 | Browser. Record applied criteria, URL, results and current-page state. |
| PAGINATION-04 | Navigate pages 1, 2 and 3, use Back, then Forward in the same history session. Record the host restoration policy and positions.  Browser and screen reader. Record history route, current state and focus. |
| PAGINATION-06 | Use the verification sequence for PAGINATION-04 above. |
| PAGINATION-05 | Controlled fixture. Record failed state, retry route and loaded result IDs. |

For each applicable scenario record the host build, fixture, expected and observed outcome, and evidence. Record exclusions and incomplete checks with a reason.
