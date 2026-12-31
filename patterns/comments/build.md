---
title: "Build Comments"
description: "Specify and verify the Comments pattern in the host interface."
---

# Build Comments

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Comments to help people read, navigate and contribute to a discussion. Help people find the discussion, follow replies and post their own contribution. Repeated headings can make comments hard to distinguish in a screen reader’s headings list. Replacing a sorted list or hiding a focused control can also make someone using a keyboard lose their place.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Comments matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

For activity feeds and timelines, apply the corresponding owning guidance and variant checks below; test actual navigation, state and task outcomes, not merely markup.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Comments

  @COMMENTS-01
  Scenario: Navigate a discussion and its replies
    Given a discussion contains a heading, sorting control and comments with replies
    When the person navigates by headings and list items
    Then the discussion has a clear name and the scope of its total is understandable
    And individual comments are distinguishable and replies are nested with their parent

  @COMMENTS-02
  Scenario: Return to a comment from its link
    Given a published comment has a stable permalink and a contribution route
    When the person follows its link or opens the copied URL directly
    Then the intended comment is available and keyboard navigation can continue from it
    When the person follows Leave a comment after the stream
    Then they reach the available comment field or sign-in control

  @COMMENTS-03
  Scenario: Submit an empty comment
    Given a comment form has a stated length limit and supports public posting or moderation
    When the person submits an empty comment
    Then validation explains what to correct

  @COMMENTS-04
  Scenario: Reply to the intended comment
    Given a published comment has its own Reply control
    When the person activates Reply
    Then focus moves to the labelled reply field and the form identifies the parent comment
    When the person cancels
    Then focus returns to that Reply control
    When the person reopens the form and submits an accepted reply
    Then the published reply appears under the correct parent

  @COMMENTS-05
  Scenario: Choose a discussion sort order
    Given a discussion offers two sort orders and retains replies under their parents
    When the person chooses another order
    Then focus remains on a usable control
    And any wait is communicated

  @COMMENTS-06
  Scenario: Change a comment reaction
    Given the host offers optional reactions
    When the person changes a reaction
    Then reaction labels stay stable
    And pressed states and totals agree
    And selected states are visible without colour

  @COMMENTS-07
  Scenario: Read comments without scripts
    Given the baseline includes readable comments and available essential contribution routes
    When the person opens the page with scripts blocked
    Then the documented baseline is available


  @COMMENTS-08
  Scenario: Edit a comment near its limit
    Given the person has edited a comment draft near its stated length limit
    When the person submits the draft
    Then the limit and remaining count are available

  @COMMENTS-09
  Scenario: Recover from a failed comment submission
    Given a person has a comment draft
    When validation or submission fails
    Then recovery instructions are available
    And the draft is retained

  @COMMENTS-10
  Scenario: Receive a comment submission outcome
    Given a comment draft has been submitted
    When the service accepts it
    Then the draft clears
    And feedback distinguishes public posting from awaiting moderation
    And focus remains usable
    And the public list and total reflect published comments

  @COMMENTS-11
  Scenario: Receive sorted comments
    Given a discussion sort request is pending
    When the new order loads
    Then the selection and displayed order agree
    And replies remain with their parents

  @COMMENTS-12
  Scenario: Recover from a failed discussion sort
    Given a discussion sort request is pending
    When loading fails
    Then the failure is communicated
    And a recovery route is communicated

  @COMMENTS-13
  Scenario: Open comment overflow actions
    Given the host offers a closed overflow actions menu
    When the person opens it
    Then its actions are reachable

  @COMMENTS-15
  Scenario: Close comment overflow actions
    Given the host offers an open overflow actions menu
    When the person closes it
    Then its actions are skipped while collapsed

  @COMMENTS-14
  Scenario Outline: Use comments in changed display settings
    Given a discussion stream includes reply structure and controls
    And the supported layout is being checked under <display condition>
    When the person uses the discussion
    Then the stream remains visible and usable
    And the reply structure remains visible and usable
    And the controls remain visible and usable
    And keyboard focus remains visible and usable

    Examples:
      | display condition    |
      | narrow viewport      |
      | increased text size  |
      | forced colours       |

  @COMMENTS-16
  Scenario: Read a timeline during updates
    Given a chronological activity collection has timestamps, filtering and delayed new events
    When the person reads an event, loads more, receives new events and retries a failed update
    Then reading position, event identity, chronological order and actual event status remain understandable
    And new events do not unexpectedly replace the focused item and the person can continue or leave
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Comments.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Posting and replying](guide.md#posting-and-replying)
- [Sorting and loading](guide.md#sorting-and-loading)
- [Reactions and other actions](guide.md#reactions-and-other-actions)

- [Activity feeds and timelines](guide.md#activity-feeds-and-timelines)

## Verification and acceptance

Apply reply nesting and moderation checks only where the host offers those states. Record preserved draft, comment order and focus after failed, pending and successful submissions. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Follow a reply, submit successfully and fail and check thread structure, feedback and preserved text. Automated checks can collect Reply nesting and submission status. For agent-assisted review retain before and after observations. Human judgement: Can the person find the relevant reply and know whether their comment was posted?

- `COMMENTS-01` · [Guide procedure and expected result](guide.md#comments-01)
- `COMMENTS-02` · [Guide procedure and expected result](guide.md#comments-02)
- `COMMENTS-03` · Use a comment form with a stated length limit and public posting or moderation. Submit an empty comment, edit a draft near the limit and submit, simulate validation and request failures, then run accepted public and moderation outcomes where supported. Use the same near-limit draft through failure, recovery and accepted submission; check that it remains intact after each failure and clears after acceptance. Check focus and public counts.  [Guide procedure and expected result](guide.md#comments-03)
- `COMMENTS-04` · [Guide procedure and expected result](guide.md#comments-04)
- `COMMENTS-05` · With the same discussion, change order with the keyboard, observe a successful load, then exercise a subsequent failed load. Separately delay or fail the response. Inspect focus, wait, selection and parent/reply relationships.  [Guide procedure and expected result](guide.md#comments-05)
- `COMMENTS-06` · Select, switch and withdraw reactions where supported; separately open and close overflow actions.  [Guide procedure and expected result](guide.md#comments-06)
- `COMMENTS-07` · Block scripts and reload. In separate runs narrow the viewport, increase text size and enable forced colours. Check the documented baseline and the stream, reply structure, controls and focus with scripts blocked and in each supported display condition.  [Guide procedure and expected result](guide.md#comments-07)

- `COMMENTS-08` · Use the verification sequence for `COMMENTS-03` above.

- `COMMENTS-09` · Use the verification sequence for `COMMENTS-03` above.

- `COMMENTS-10` · Use the verification sequence for `COMMENTS-03` above.

- `COMMENTS-11` · Use the verification sequence for `COMMENTS-05` above.

- `COMMENTS-12` · Use the verification sequence for `COMMENTS-05` above.

- `COMMENTS-13` · Use the verification sequence for `COMMENTS-06` above.

- `COMMENTS-14` · Use the verification sequence for `COMMENTS-07` above.

- `COMMENTS-15` · Use the verification sequence for `COMMENTS-06` above.

- `COMMENTS-16` · Test chronology, date/time meaning, stable focus, new events, loading and failure, permissions and any declared ARIA feed interaction. [Guide procedure and expected result](guide.md#comments-16)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
