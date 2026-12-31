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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Search matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

For command palette variants distinguish finding a command from executing it. Preserve the ordinary route and the command’s review and confirmation requirements. Verify focus, stale results, cancellation and the actual command outcome.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Search

  @SEARCH-01
  Scenario: Open inline search
    Given a site-wide inline search panel is closed and its opener is in the header
    When the person activates the opener using Enter
    Then the search panel opens
    And focus moves to the search field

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
  Scenario: Open a suggestion by touch
    Given a touch device can open suggestions leading to pages and submit a typed query
    When the person taps a suggestion for an entered query
    Then the suggested destination opens
    And tapping the suggestion does not also submit the typed query

  @SEARCH-08
  Scenario Outline: Use search in a changed layout
    Given a search form and visible linked suggestions share a narrow layout
    And <display condition> is in use
    When the person uses the field, buttons and suggestions by keyboard
    Then controls and suggestions remain readable and operable
    And focus stays visible as controls wrap

    Examples:
      | display condition   |
      | increased text size |
      | a narrower viewport |

  @SEARCH-09
  Scenario: Show suggestions with reduced motion
    Given linked suggestions use a non-essential transition and reduced motion is enabled
    When the person enters a query with suggestions
    Then suggestions appear without non-essential motion


  @SEARCH-10
  Scenario: Close inline search
    Given the inline search panel is open
    When the person activates Close
    Then the panel closes without submitting
    And focus returns to the opener
    And hidden controls and suggestions are skipped in keyboard navigation

  @SEARCH-11
  Scenario: Submit a query by touch
    Given a touch device has a typed query ready to submit
    When the person taps the submit button
    Then submission works even if the on-screen keyboard ignores its hint

  @SEARCH-12
  Scenario: Clear suggestions with reduced motion
    Given linked suggestions using a non-essential transition are visible and reduced motion is enabled
    When the person clears the query
    Then suggestions disappear without non-essential motion

  @SEARCH-13
  Scenario: Find and deliberately execute a command
    Given a command palette offers a labelled query and currently available commands
    When the person opens the palette, filters commands, navigates the results and explicitly activates one
    Then only the intended available command is invoked and its outcome or confirmation is clear
    And query changes and active result movement do not execute a command

  @SEARCH-14
  Scenario: Dismiss or recover from an unavailable command palette result
    Given a palette can return empty, failed, stale or changed command results
    When the person filters, encounters each state and cancels or follows the correction route
    Then stale results cannot execute and empty, unavailable and failure states are distinguishable
    And focus returns to the prior logical location on dismissal and an ordinary command route remains available
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Search.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Open and close search](guide.md#open-and-close-search)
- [Use suggestions or submit a query](guide.md#use-suggestions-or-submit-a-query)

- [Search command palettes](guide.md#search-command-palettes)

## Verification and acceptance

Use linked-suggestion scenarios only for items that open destinations. Verify the status message with a supported screen reader and submit without suggestions in the baseline. Apply the paged-navigation suite only when the results use numbered pages. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Type a query, navigate suggestions, dismiss, submit and handle no results. Automated checks can collect Query, active suggestion and results state. For agent-assisted review retain before and after observations. Human judgement: Can the person distinguish searching from selecting a suggestion and recover from no results?

- `SEARCH-01` · Open with Enter, close and check the following keyboard sequence in the same fixture.  [Guide procedure and expected result](guide.md#search-01)
- `SEARCH-02` · [Guide procedure and expected result](guide.md#search-02)
- `SEARCH-03` · [Guide procedure and expected result](guide.md#search-03)
- `SEARCH-04` · [Guide procedure and expected result](guide.md#search-04)
- `SEARCH-05` · [Guide procedure and expected result](guide.md#search-05)
- `SEARCH-06` · [Guide procedure and expected result](guide.md#search-06)
- `SEARCH-07` · On the same touchscreen, enter a query, tap a suggestion and verify that only the suggested destination opens without a separate query submission; return and submit the typed query using the button. Check submission when the on-screen keyboard ignores the hint; if an applicable device or environment is unavailable, record that check as not run or blocked.  [Guide procedure and expected result](guide.md#search-07)
- `SEARCH-08` · Increase text size and separately narrow the viewport; use each control and suggestion by keyboard in each condition.  [Guide procedure and expected result](guide.md#search-08)
- `SEARCH-09` · Enable reduced motion where suggestions are animated; enter a query and then clear it in the same fixture.  [Guide procedure and expected result](guide.md#search-09)

- `SEARCH-10` · Use the verification sequence for `SEARCH-01` above.

- `SEARCH-11` · Use the verification sequence for `SEARCH-07` above.

- `SEARCH-12` · Use the verification sequence for `SEARCH-09` above.

- `SEARCH-13` · Test visible trigger, keyboard, touch, query, active state and deliberate activation; compare ordinary command route. [Guide procedure and expected result](guide.md#search-13)
- `SEARCH-14` · Simulate empty, failure and out-of-order result responses and permission changes; test Escape, Close and ordinary fallback. [Guide procedure and expected result](guide.md#search-14)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
