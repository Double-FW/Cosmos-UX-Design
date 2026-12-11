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
    When the person activates the opener using Enter
    Then the search panel opens and focus moves to the search field
    When the person activates Close
    Then the panel closes without submitting and focus returns to the opener
    And hidden controls and suggestions are skipped in keyboard navigation.

  @SEARCH-02
  Scenario: Distinguish search scopes
    Given a page contains site-wide and local search
    When the person navigates to either search landmark and its controls
    Then the search scopes are distinct and the field and buttons have names that identify their purposes
    And those names agree with their visible text

  @SEARCH-03
  Scenario: Open a linked suggestion
    Given a search field can offer suggestions as links to destinations
    When the person types a query that returns suggestions
    Then the count is announced without moving focus from the field and the suggestions are grouped and named
    When the person tabs to a suggestion and presses Enter
    Then its intended destination opens

  @SEARCH-04
  Scenario: Submit the query rather than a suggestion
    Given a search field contains a query and linked suggestions are visible
    When the person presses Enter in the field or activates the submit button
    Then the query is submitted and the results match the stated search scope

  @SEARCH-05
  Scenario: Replace stale suggestions
    Given a linked-suggestion response can be delayed or fail
    When the person changes or clears the query before an earlier response arrives
    Then old suggestions become unavailable and a late response cannot replace suggestions for the current query
    When the suggestion service returns no results or fails
    Then the person can still submit the search form

  @SEARCH-06
  Scenario: Search without suggestions
    Given a search page or baseline form works without enhancement
    When the person opens the page with scripts blocked, follows the header search link if present and submits a query
    Then search remains findable and the results match the query and scope

  @SEARCH-07
  Scenario: Both paths work by touch and submission works even when the on-screen keyboard ignores the hint
    Given a touch device can open suggestions that lead to pages and can submit a typed query
    When On a touchscreen, enter a query, tap a suggestion, then return and submit with the button.
    Then Both paths work by touch and submission works even when the on-screen keyboard ignores the hint.

  @SEARCH-08
  Scenario: The controls and suggestions remain readable and operable
    Given the search form and visible linked suggestions share a narrow layout
    When Increase text size, then separately narrow the viewport. Use the field, buttons and suggestions by keyboard in each condition.
    Then The controls and suggestions remain readable and operable. Focus stays visible as controls wrap.

  @SEARCH-09
  Scenario: Suggestions appear and disappear without the non-essential motion
    Given the linked-suggestion panel uses a non-essential transition
    When Enable reduced motion if the suggestions are animated. Enter a query with suggestions and then clear it.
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
