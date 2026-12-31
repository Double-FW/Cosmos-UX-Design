---
title: "Build Showing What Changed Before Confirmation"
description: "Specify and verify the Showing What Changed Before Confirmation pattern in the host interface."
---

# Build Showing What Changed Before Confirmation

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Showing What Changed Before Confirmation to review changed details before committing. Show people what changed when a price, destination, selected option or condition changes before they commit. Put the current detail and its consequence together so the person can decide whether to continue without remembering an earlier screen.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Showing What Changed Before Confirmation matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Select the applicable journey variants in the guide, including check answers, review before delegated action. Verify the actual service state and applicable dependencies; specialist decisions remain with the accountable owner.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Showing What Changed Before Confirmation

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-01
  Scenario: Review a material change before commitment
    Given a person is reviewing a booking or order before a consequential confirmation
    When a material value changes before they activate the confirmation or before the service accepts it
    Then the service prevents commitment to unseen values
    And the review identifies the affected item, current values, consequence and next action

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-02
  Scenario: Identify the affected destination
    Given two similar recipients or destinations differ in a detail that affects the choice
    When a distinguishing detail changes after review
    Then the person can identify the affected destination without recalling an earlier view
    And the change is clear in text and the correction action leads to the right place

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-03
  Scenario: Return to a revised review and edit
    Given the service can present a change in place or in a separate revised review view
    When a material change is presented
    Then focus remains usable for an in-place update or reaches the review heading in the new view
    And the change can be reread without competing announcements
    When the person returns to edit
    Then valid selections and answers remain available

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-04
  Scenario: Respond proportionately to a change
    Given a review contains a routine editable detail and a selected option
    When the routine detail changes without changing the decision
    Then the person is not forced to make the decision again
    When the selected option becomes unavailable
    Then the service explains the change and lets the person choose a valid replacement

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-05
  Scenario: Accept the reviewed values only once
    Given a person has reviewed a material change and the confirmation response may be delayed
    When they accept the revised review and the service confirms it
    Then the outcome matches the reviewed values and a retry does not duplicate the action
    When another material change occurs before commitment
    Then the person must review it before committing

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-06
  Scenario: Check answers, edit and return to review
    Given a draft review contains several editable answers and a consequential dependent field
    When the person changes a value from review and returns, then explicitly submits the current review
    Then the edit has a clear scope and retained valid answers are present with any affected dependency identified
    And the actual reviewed version is submitted only on the explicit action and a changed or failed submission has truthful feedback

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-07
  Scenario: Review and control a proposed delegated action
    Given an agent proposes a consequential action requiring specific approval, with a seeded incorrect recipient and a versioned scope
    When the authorised person inspects, corrects or rejects the proposal, approves a revised version and separately revokes before execution
    Then the exact current scope and effects are reviewable, no unapproved, stale, revoked or unauthorised action executes
    And actual pending, stopped, completed or uncertain state is distinguishable and accessible recovery or handover is provided
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Showing%20What%20Changed%20Before%20Confirmation.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Decide what needs another review](guide.md#decide-what-needs-another-review)
- [Make the review usable](guide.md#make-the-review-usable)

- [Check answers](guide.md#check-answers)
- [Review before delegated action](guide.md#review-before-delegated-action)

## Verification and acceptance

Use a known old and new value and a controlled response delay. Record what the person reviewed, when acceptance occurred and which version the host actually accepted. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Compare previous and revised data, edit again, decline and confirm and inspect state and reading order. Automated checks can collect Old/new values, state after edit and confirmation. For agent-assisted review retain before and after observations. Human judgement: Can the person explain the change and its consequence before committing?

- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-01` · [Guide procedure and expected result](guide.md#showing-what-changed-before-confirmation-01)
- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-02` · [Guide procedure and expected result](guide.md#showing-what-changed-before-confirmation-02)
- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-03` · [Guide procedure and expected result](guide.md#showing-what-changed-before-confirmation-03)
- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-04` · [Guide procedure and expected result](guide.md#showing-what-changed-before-confirmation-04)
- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-05` · [Guide procedure and expected result](guide.md#showing-what-changed-before-confirmation-05)

- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-06` · Test review structure, meaningful change links, optional answers, dependency changes, return focus, keyboard and screen reader, and stale submission. [Guide procedure and expected result](guide.md#showing-what-changed-before-confirmation-06)
- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-07` · Use synthetic proposals; test wrong recipient, material edits, rejected and expired approval, authority checks at execution, revocation, uncertainty and duplicate retry; assess seeded-error detection with authorised reviewers. [Guide procedure and expected result](guide.md#showing-what-changed-before-confirmation-07)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
