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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L44) to select additional checks.

```gherkin
Feature: Showing What Changed Before Confirmation

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-01
  Scenario: Both paths prevent commitment to unseen values
    Given a consequential review can change before or during submission
    When the tester follows this procedure: Review a booking or order. Change a material value before activation, then repeat with the change occurring after activation and before acceptance.
    Then Both paths prevent commitment to unseen values. The review identifies the affected item, current values, consequence and next action.

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-02
  Scenario: The affected entity can be identified without recalling an earlier view
    Given two similar destinations differ in a detail that affects the choice
    When the tester follows this procedure: Compare two similar recipients or destinations. Change one distinguishing detail after review.
    Then The affected entity can be identified without recalling an earlier view. The change is clear in text and the correction action goes to the right place.

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-03
  Scenario: Focus stays usable or reaches the review heading as appropriate
    Given the fixture supports both in-place updates and a separate revised review view
    When the tester follows this procedure: Use keyboard and a supported screen reader to review an in-place change and a change that opens a new review view. Go back to edit.
    Then Focus stays usable or reaches the review heading as appropriate. The change can be reread without competing announcements. Valid selections and answers remain available.

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-04
  Scenario: The routine update does not force another decision
    Given a review contains a routine editable detail and a material selected option
    When the tester follows this procedure: Change a routine detail that leaves the decision intact, then remove a selected option.
    Then The routine update does not force another decision. The unavailable option is explained and the person can choose a valid replacement.

  @SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-05
  Scenario: The accepted outcome matches the reviewed values
    Given a revised review can be accepted and the response can delay or report another material change
    When the tester follows this procedure: Accept an updated review, then repeat with a delayed response, a retry and a further material change.
    Then The accepted outcome matches the reviewed values. A retry does not duplicate the action. A further material change requires another review before commitment.
```

## Retrieval pack

- [Markup](../Showing%20What%20Changed%20Before%20Confirmation.md#markup) — which structure and relationships does the variant need?
- [Layout](../Showing%20What%20Changed%20Before%20Confirmation.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Showing%20What%20Changed%20Before%20Confirmation.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Showing%20What%20Changed%20Before%20Confirmation.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Showing%20What%20Changed%20Before%20Confirmation.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Decide what needs another review](../Showing%20What%20Changed%20Before%20Confirmation.md#decide-what-needs-another-review)
- [Make the review usable](../Showing%20What%20Changed%20Before%20Confirmation.md#make-the-review-usable)

## Verification and acceptance

Use a known old and new value and a controlled response delay. Record what the person reviewed, when acceptance occurred and which version the host actually accepted. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Compare previous and revised data, edit again, decline and confirm and inspect state and reading order. Automated checks can collect Old/new values, state after edit and confirmation. For agent-assisted review retain before and after observations. Human judgement: Can the person explain the change and its consequence before committing?

- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Showing%20What%20Changed%20Before%20Confirmation.md#L82)
- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Showing%20What%20Changed%20Before%20Confirmation.md#L83)
- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Showing%20What%20Changed%20Before%20Confirmation.md#L84)
- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Showing%20What%20Changed%20Before%20Confirmation.md#L85)
- `SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Showing%20What%20Changed%20Before%20Confirmation.md#L86)

Use the [manual and ACT procedures](../Showing%20What%20Changed%20Before%20Confirmation.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
