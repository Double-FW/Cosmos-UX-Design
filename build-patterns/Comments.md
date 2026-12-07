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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L33) to select additional checks.

```gherkin
Feature: Comments

  @COMMENTS-01
  Scenario: The discussion has a clear name
    Given a discussion contains a heading, sorting controls and a thread with replies
    When the tester follows this procedure: Read the discussion heading, sort control and list with a screen reader. Navigate by headings and list items, including replies.
    Then The discussion has a clear name. The total’s scope is understandable. Individual comments are distinguishable and replies are nested with their parent.

  @COMMENTS-02
  Scenario: The intended comment is available and keyboard navigation can continue from it
    Given a published comment has a stable permalink and the page offers a contribution route
    When the tester follows this procedure: Activate a comment permalink with the keyboard, open the copied URL directly, then try ‘Leave a comment’ after the stream.
    Then The intended comment is available and keyboard navigation can continue from it. The link at the end takes the reader to the available comment field or sign-in control.

  @COMMENTS-03
  Scenario: The limit, remaining count and recovery instructions are available
    Given the comment form has a known length limit and can simulate failure and moderation
    When the tester follows this procedure: Submit an empty comment, edit a draft near its limit and simulate a failed submission. Then try successful public posting and moderation where supported.
    Then The limit, remaining count and recovery instructions are available. Failed submissions retain the draft. Successful submissions clear it and communicate the actual outcome without losing focus. The public list and total reflect published comments.

  @COMMENTS-04
  Scenario: The labelled field receives focus and identifies its parent
    Given a published comment has its own Reply control and the service accepts a response
    When the tester follows this procedure: Open Reply on a specific comment, cancel, then reopen it and submit a reply.
    Then The labelled field receives focus and identifies its parent. Cancelling returns focus to Reply. A published reply appears under the correct parent.

  @COMMENTS-05
  Scenario: The selection and displayed order agree after success
    Given two sort orders produce known thread sequences and a loading response can fail
    When the tester follows this procedure: Change the sort order with the keyboard. Repeat with a slow or failed response.
    Then The selection and displayed order agree after success. Replies stay with their parents. Focus stays on a usable control and any wait or failure is communicated.

  @COMMENTS-06
  Scenario: Reaction labels stay stable, pressed states and totals agree, and selected states are visible without colour
    Given the host offers optional reactions or an overflow actions menu
    When the tester follows this procedure: Select, switch and withdraw reactions where supported. Open and close any overflow actions.
    Then Reaction labels stay stable, pressed states and totals agree, and selected states are visible without colour. Overflow actions are reachable when open and skipped when collapsed.

  @COMMENTS-07
  Scenario: The documented baseline is available
    Given the baseline includes readable comments and essential contribution routes where available
    When the tester follows this procedure: Block scripts and reload. In separate runs, narrow the viewport, increase text size and enable forced colours.
    Then The documented baseline is available. The stream, reply structure, controls and keyboard focus remain visible and usable in the supported layouts.
```

## Retrieval pack

- [Markup](../Comments.md#markup) — which structure and relationships does the variant need?
- [Layout](../Comments.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Comments.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Comments.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Comments.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Posting and replying](../Comments.md#posting-and-replying)
- [Sorting and loading](../Comments.md#sorting-and-loading)
- [Reactions and other actions](../Comments.md#reactions-and-other-actions)

## Verification and acceptance

Apply reply nesting and moderation checks only where the host offers those states. Record preserved draft, comment order and focus after failed, pending and successful submissions. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Follow a reply, submit successfully and fail and check thread structure, feedback and preserved text. Automated checks can collect Reply nesting and submission status. For agent-assisted review retain before and after observations. Human judgement: Can the person find the relevant reply and know whether their comment was posted?

- `COMMENTS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Comments.md#L127)
- `COMMENTS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Comments.md#L128)
- `COMMENTS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Comments.md#L129)
- `COMMENTS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Comments.md#L130)
- `COMMENTS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Comments.md#L131)
- `COMMENTS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Comments.md#L132)
- `COMMENTS-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Comments.md#L133)

Use the [manual and ACT procedures](../Comments.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
