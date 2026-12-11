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
  Scenario: Submit a comment and recover from failure
    Given a comment form has a stated length limit and supports public posting or moderation
    When the person submits an empty comment
    Then validation explains what to correct
    When the person edits a draft near the limit and submits it
    Then the limit and remaining count are available
    When validation or the submission fails
    Then recovery instructions are available and the draft is retained
    When the service accepts a submission
    Then the draft clears and feedback distinguishes a public comment from one awaiting moderation
    And focus remains usable and the public list and total reflect published comments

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
  Scenario: Sort a discussion and recover if loading fails
    Given a discussion offers two sort orders and retains replies under their parent comments
    When the person chooses another order
    Then focus remains on a usable control and any wait is communicated
    When the new order loads
    Then the selection and displayed order agree and replies remain with their parents
    When loading fails
    Then the failure and a recovery route are communicated

  @COMMENTS-06
  Scenario: Reaction labels stay stable, pressed states and totals agree, and selected states are visible without colour
    Given the host offers optional reactions or an overflow actions menu
    When Select, switch and withdraw reactions where supported. Open and close any overflow actions.
    Then Reaction labels stay stable, pressed states and totals agree, and selected states are visible without colour. Overflow actions are reachable when open and skipped when collapsed.

  @COMMENTS-07
  Scenario: The documented baseline is available
    Given the baseline includes readable comments and essential contribution routes where available
    When Block scripts and reload. In separate runs, narrow the viewport, increase text size and enable forced colours.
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
