---
title: "Build Customer Surveys and Feedback"
description: "Specify and verify the Customer Surveys and Feedback pattern in the host interface."
---

# Build Customer Surveys and Feedback

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Customer Surveys and Feedback to accessible feedback throughout the customer journey. Give customers a way to tell you what worked, where they got stuck and what would help. A survey that appears only after success misses people who could not complete the task. Provide accessible routes for people who could not start, left partway through or used assisted or offline channels. Taking part is optional and leaves access to the service unchanged.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L34) to select additional checks.

```gherkin
Feature: Customer Surveys and Feedback

  @CUSTOMER-SURVEYS-AND-FEEDBACK-01
  Scenario: Feedback is reachable without completing the service
    Given representative routes reach success, failure or an exit and can show an optional invitation
    When the tester follows this procedure: Find feedback after success, from a failure or exit point and before sign-in where relevant. Decline an invitation and continue.
    Then Feedback is reachable without completing the service. Declining leaves the task and its outcomes available.

  @CUSTOMER-SURVEYS-AND-FEEDBACK-02
  Scenario: The question, scale, selected value and optional status are clear
    Given a feedback form offers a rating and an optional written response
    When the tester follows this procedure: Use a screen reader and keyboard to find the form, choose a rating and submit. Repeat with a comment only and then by touch.
    Then The question, scale, selected value and optional status are clear. Either answer can be sent and the result is available in text.

  @CUSTOMER-SURVEYS-AND-FEEDBACK-03
  Scenario: Instructions explain what to do
    Given a form can reject an empty response, fail a request and confirm a successful one
    When the tester follows this procedure: Submit without an answer. Then enter a response, simulate failure, correct or retry, and attempt a second submission after success.
    Then Instructions explain what to do. Failure preserves answers and exposes a retry. Success follows acceptance and repetition does not duplicate it.

  @CUSTOMER-SURVEYS-AND-FEEDBACK-04
  Scenario: Questions, labels, controls, visible focus and feedback remain usable
    Given the form has several labelled options and enough content to reflow
    When the tester follows this procedure: Increase text size to 200%, then separately test reflow at a narrow width. Repeat in forced colours.
    Then Questions, labels, controls, visible focus and feedback remain usable.

  @CUSTOMER-SURVEYS-AND-FEEDBACK-05
  Scenario: An accessible feedback route remains available
    Given the external feedback tool can be blocked and the service has an independent help route
    When the tester follows this procedure: Try the real service with scripts blocked or the external survey unavailable. Follow the help or complaints route.
    Then An accessible feedback route remains available. The service explains which route provides help or a reply.

  @CUSTOMER-SURVEYS-AND-FEEDBACK-06
  Scenario: Reports show who was invited and whose experience is missing where that is known
    Given an approved sample records invitation and response channels and task outcomes
    When the tester follows this procedure: Review invitations and responses from a sample across outcome and channel.
    Then Reports show who was invited and whose experience is missing where that is known. Skips and non-applicable responses stay distinct from ratings.
```

## Retrieval pack

- [Markup](../Customer%20Surveys%20and%20Feedback.md#markup) — which structure and relationships does the variant need?
- [Layout](../Customer%20Surveys%20and%20Feedback.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Customer%20Surveys%20and%20Feedback.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Customer%20Surveys%20and%20Feedback.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Customer%20Surveys%20and%20Feedback.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Invite without blocking the task](../Customer%20Surveys%20and%20Feedback.md#invite-without-blocking-the-task)
- [Ask only for what you need](../Customer%20Surveys%20and%20Feedback.md#ask-only-for-what-you-need)
- [Confirm receipt and support recovery](../Customer%20Surveys%20and%20Feedback.md#confirm-receipt-and-support-recovery)

## Verification and acceptance

Separate technical form verification from research on invitation coverage and task completion. Use a representative invitation sample only with the research owner’s approval. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Exercise optional invitation, skip, submit, correct and alternative channel. Automated checks can collect Optional fields, validation and decline route. For agent-assisted review retain before and after observations. Human judgement: Can customers give comparable feedback or decline without pressure or unnecessary disclosure?

- `CUSTOMER-SURVEYS-AND-FEEDBACK-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Customer%20Surveys%20and%20Feedback.md#L142)
- `CUSTOMER-SURVEYS-AND-FEEDBACK-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Customer%20Surveys%20and%20Feedback.md#L143)
- `CUSTOMER-SURVEYS-AND-FEEDBACK-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Customer%20Surveys%20and%20Feedback.md#L144)
- `CUSTOMER-SURVEYS-AND-FEEDBACK-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Customer%20Surveys%20and%20Feedback.md#L145)
- `CUSTOMER-SURVEYS-AND-FEEDBACK-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Customer%20Surveys%20and%20Feedback.md#L146)
- `CUSTOMER-SURVEYS-AND-FEEDBACK-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Customer%20Surveys%20and%20Feedback.md#L147)

Use the [manual and ACT procedures](../Customer%20Surveys%20and%20Feedback.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
