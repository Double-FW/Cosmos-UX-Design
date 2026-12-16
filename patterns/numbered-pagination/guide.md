---
title: "Numbered Pagination"
description: "Let people open a known page of results and return without losing their query or filters."
---

# Numbered Pagination

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use numbered pagination for a collection where people benefit from opening a specific page, sharing their place or returning to it. Use [Load More](../load-more/guide.md) for browsing that adds results in place. A service can provide both if the displayed routes and boundaries stay understandable.

<span id="recommended-markup"></span>

## Markup

Place ordinary page links in a labelled navigation landmark. Build working URLs for numbered pages and Previous and Next. Mark exactly one current page within each displayed pagination set using `aria-current="page"`. Give numeric controls enough context, such as ‘Page 3’. If a page has more than one pagination set, name landmarks so people can identify the collection each set controls.

Use an ellipsis as text when it explains a gap in the numbers shown. Keep it out of the Tab order. When the omitted range matters, give people the relevant information in words.

<span id="recommended-layout"></span>

## Layout

Place pagination where it follows naturally from the results. Distinguish the current page and keyboard focus from one another through visible cues. At narrow widths, show fewer numbers and retain available Previous and Next links and a current-page indicator. Keep targets operable with touch and leave enough room for longer or translated labels.

<span id="recommended-behaviour"></span>

## Behaviour

Give each page its own route. Preserve the query, applied filters and sort order across links. When a change produces a different result set, use the first page of that selection and make the result scope clear. Omit Previous on the first page and Next on the last page. If the person opens a page that no longer exists, explain what changed and give them a working route.

For a full page load, provide the updated page title, results context and early skip route. For an in-place enhancement, apply the [client-side routing focus contract](../../practices/client-side-routing.md#back-and-forward). Back and Forward should restore the expected query, page and usable reading position. If a request fails while updating in place, retain the last loaded results and current-page indicator, and let the person retry or use the working link.

## Build this pattern

[Build Numbered Pagination](build.md) using the prompt, acceptance scenarios and verification plan. Confirm the host variant and its supported inputs before implementation.

## Testing Approach and ACT Scripts

Use the [supplied Paged Navigation suite](../../qa/supplied/paged-navigation.md) with the [Cosmos applicability notes](../../qa/Review.md#contradictions-and-applicability). Apply it to actual numbered routes. Verify the meaning of any ellipsis in the context of the available links.

The following IDs identify Cosmos verification procedures. Record the tested variant, fixture, environment, observed result and evidence.

| Scenario | Check and evidence | Expected outcome |
| --- | --- | --- |
| PAGINATION-01 | Open the requested page. Browser and screen reader. Compare URL, item IDs and exposed current state. | Both routes show the same page, filter and sort, and expose the right page as current. |
| PAGINATION-02 | Check first and last page boundaries. Keyboard and browser. Record focus order and active links. | Available destinations work, unavailable directions are absent and any ellipsis adds no keyboard stop. |
| PAGINATION-03 | Start a changed result set. Browser. Record applied criteria, URL, results and current-page state. | Page 1 of the new scope is shown and the previously chosen sort is retained where it still applies. |
| PAGINATION-04 | Use restored history. Browser and screen reader. Record history route, current state and focus. | The expected result scope and page return with the documented focus or reading position. |
| PAGINATION-05 | Recover from a failed request. Controlled fixture. Record failed state, retry route and loaded result IDs. | The existing results and current page remain identifiable during failure and recovery reaches the requested page. |

## Sources

- [GOV.UK Design System Pagination](https://design-system.service.gov.uk/components/pagination/)
- [WAI-ARIA current item](https://www.w3.org/TR/wai-aria-1.2/#aria-current)
