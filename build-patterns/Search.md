---
title: "Build Search"
description: "Specify and verify the Search pattern in the host interface."
---

# Build Search

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Search to label search by scope and make linked suggestions usable. Use this companion for suggestions that open destinations. Help people find a page or explore a set of results by entering a query. State what the search covers before someone types. Keep the form usable without suggestions so people can still search when suggestions are unavailable.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L12) to select additional checks.

```gherkin
Feature: Search

  @SEARCH-01
  Scenario: Focus enters the search field
    Given a site-wide inline search panel is closed and its opener is in the header
    When the tester follows this procedure: Start with site-wide search closed. Tab to its opener and activate it. Tab to Close and activate it.
    Then Focus enters the search field. Closing returns focus to the opener without submitting. Hidden controls and links are skipped.

  @SEARCH-02
  Scenario: The two search scopes are distinct
    Given both site-wide and local search are present on the same page
    When the tester follows this procedure: Open the screen reader’s landmark list on a page with both site-wide and local search. Navigate to each landmark and inspect the field and buttons.
    Then The two search scopes are distinct. The field and each button have names that identify their purpose. The names agree with any visible text.

  @SEARCH-03
  Scenario: The count is announced without moving focus from the input
    Given typing a query can produce linked suggestions that open destinations
    When the tester follows this procedure: With a screen reader running, type a query that returns suggestions. Wait for the update, then use Tab to reach a suggestion and Enter to open it.
    Then The count is announced without moving focus from the input. Suggestions are grouped and named. The link opens the expected destination.

  @SEARCH-04
  Scenario: Both routes submit the typed query and display results in the stated scope
    Given the field contains a query and its linked suggestions are visible
    When the tester follows this procedure: Repeat the query with suggestions visible. Press Enter from the field. Repeat using the submit button.
    Then Both routes submit the typed query and display results in the stated scope.

  @SEARCH-05
  Scenario: Old suggestions become unavailable, late responses do not replace current suggestions and the form still submits
    Given the linked-suggestion service can return no suggestions, fail or return a delayed result
    When the tester follows this procedure: Clear the query, enter a query with no suggestions, then simulate a delayed or failed response and type a different query.
    Then Old suggestions become unavailable, late responses do not replace current suggestions and the form still submits.

  @SEARCH-06
  Scenario: Search remains findable and the results match the query and scope
    Given a working search page or baseline form is available without suggestions
    When the tester follows this procedure: Block scripts and reload. Follow the header search link if present, then submit a query through the baseline form.
    Then Search remains findable and the results match the query and scope.

  @SEARCH-07
  Scenario: Both paths work by touch and submission works even when the on-screen keyboard ignores the hint
    Given a touch device can open suggestions that lead to pages and can submit a typed query
    When the tester follows this procedure: On a touchscreen, enter a query, tap a suggestion, then return and submit with the button.
    Then Both paths work by touch and submission works even when the on-screen keyboard ignores the hint.

  @SEARCH-08
  Scenario: The controls and suggestions remain readable and operable
    Given the search form and visible linked suggestions share a narrow layout
    When the tester follows this procedure: Increase text size, then separately narrow the viewport. Use the field, buttons and suggestions by keyboard in each condition.
    Then The controls and suggestions remain readable and operable. Focus stays visible as controls wrap.

  @SEARCH-09
  Scenario: Suggestions appear and disappear without the non-essential motion
    Given the linked-suggestion panel uses a non-essential transition
    When the tester follows this procedure: Enable reduced motion if the suggestions are animated. Enter a query with suggestions and then clear it.
    Then Suggestions appear and disappear without the non-essential motion.
```

## Retrieval pack

- [Markup](../Search.md#markup) — which structure and relationships does the variant need?
- [Layout](../Search.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Search.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Search.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Open and close search](../Search.md#open-and-close-search)
- [Use suggestions or submit a query](../Search.md#use-suggestions-or-submit-a-query)

## Verification and acceptance

Use linked-suggestion scenarios only for items that open destinations. Verify the status message with a supported screen reader and submit without suggestions in the baseline. Apply the paged-navigation suite only when the results use numbered pages. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Type a query, navigate suggestions, dismiss, submit and handle no results. Automated checks can collect Query, active suggestion and results state. For agent-assisted review retain before and after observations. Human judgement: Can the person distinguish searching from selecting a suggestion and recover from no results?

- `SEARCH-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#L97)
- `SEARCH-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#L98)
- `SEARCH-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#L99)
- `SEARCH-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#L100)
- `SEARCH-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#L101)
- `SEARCH-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#L102)
- `SEARCH-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#L103)
- `SEARCH-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#L104)
- `SEARCH-09` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#L105)

Use the [manual and ACT procedures](../Search.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
