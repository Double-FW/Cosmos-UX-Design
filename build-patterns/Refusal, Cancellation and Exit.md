---
title: "Build Refusal, Cancellation and Exit"
description: "Specify and verify the Refusal, Cancellation and Exit pattern in the host interface."
---

# Build Refusal, Cancellation and Exit

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Refusal, Cancellation and Exit to let people decline an offer, leave a task or cancel a service. Give people a way to decline an optional invitation, leave an unfinished task and cancel an ongoing service. Use wording that distinguishes these outcomes. ‘Leave application’ can mean saving a draft, while ‘Cancel subscription’ changes an ongoing arrangement.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L41) to select additional checks.

```gherkin
Feature: Refusal, Cancellation and Exit

  @REFUSAL-CANCELLATION-AND-EXIT-01
  Scenario: Find and use cancellation
    Given a customer can manage an existing service
    When the person follows the cancellation route using a keyboard or screen reader
    Then the route is findable and operable
    And any additional effort has a clear purpose and a usable route through it

  @REFUSAL-CANCELLATION-AND-EXIT-02
  Scenario: Respect refusal and return to the task
    Given an optional offer can be declined and the journey may show a confirmation dialog
    When the person declines the offer and returns to the task
    Then the refusal stays in effect while it applies
    When the person cancels or goes back from a confirmation dialog
    Then the task state is preserved and focus returns to a usable location

  @REFUSAL-CANCELLATION-AND-EXIT-03
  Scenario: Understand the outcome of cancellation
    Given a cancellation request can succeed, remain pending or fail
    When the service confirms cancellation
    Then the result and effective date are clear and confirmation remains available to revisit
    When the request fails or remains pending
    Then that state is distinguishable from success and the next step is available
```

## Retrieval pack

- [Markup](../Refusal%2C%20Cancellation%20and%20Exit.md#markup) — which structure and relationships does the variant need?
- [Layout](../Refusal%2C%20Cancellation%20and%20Exit.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Refusal%2C%20Cancellation%20and%20Exit.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Refusal%2C%20Cancellation%20and%20Exit.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Refusal%2C%20Cancellation%20and%20Exit.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Show the route and the result](../Refusal%2C%20Cancellation%20and%20Exit.md#show-the-route-and-the-result)
- [Compare the effort](../Refusal%2C%20Cancellation%20and%20Exit.md#compare-the-effort)
- [Respect a refusal](../Refusal%2C%20Cancellation%20and%20Exit.md#respect-a-refusal)

## Verification and acceptance

Verify optional refusal, stopping before commitment and stopping a service separately. Use a fixture that can return pending, failed and complete states and check whether the person can prove the outcome or recover. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Decline, cancel or leave without confirmation side effects and verify cancellation state and return. Automated checks can collect Cancellation state and destination. For agent-assisted review retain before and after observations. Human judgement: Can the person find and complete refusal as readily as acceptance?

- `REFUSAL-CANCELLATION-AND-EXIT-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Refusal%2C%20Cancellation%20and%20Exit.md#L62)
- `REFUSAL-CANCELLATION-AND-EXIT-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Refusal%2C%20Cancellation%20and%20Exit.md#L63)
- `REFUSAL-CANCELLATION-AND-EXIT-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Refusal%2C%20Cancellation%20and%20Exit.md#L64)

Use the [manual and ACT procedures](../Refusal%2C%20Cancellation%20and%20Exit.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
