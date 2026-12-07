---
title: "Build Support, Escalation and Handoffs"
description: "Specify and verify the Support, Escalation and Handoffs pattern in the host interface."
---

# Build Support, Escalation and Handoffs

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Support, Escalation and Handoffs to help people reach support and understand who owns the next step. Give people a way to ask for help without repeating the barrier that stopped them. A link to support is only the first step. Check whether the person can reach a usable channel, explain the problem and get a response.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L37) to select additional checks.

```gherkin
Feature: Support, Escalation and Handoffs

  @SUPPORT-ESCALATION-AND-HANDOFFS-01
  Scenario: An accessible route can handle the same problem
    Given a representative task fails and its normal support channel can be unavailable
    When the tester follows this procedure: Start from a failed task and try to reach support with the available keyboard and screen reader routes. Repeat with the usual channel unavailable.
    Then An accessible route can handle the same problem. The person can find any requirements and know what to expect.

  @SUPPORT-ESCALATION-AND-HANDOFFS-02
  Scenario: The person knows who owns the next step and can use an existing reference
    Given a support request can pass between two teams or channels with an existing reference
    When the tester follows this procedure: Follow a request across a team or channel transfer.
    Then The person knows who owns the next step and can use an existing reference. Relevant information carries forward where appropriate.

  @SUPPORT-ESCALATION-AND-HANDOFFS-03
  Scenario: The original request remains available
    Given the transfer can fail or exceed the stated response time
    When the tester follows this procedure: Simulate a failed transfer or no response within the stated time. Follow the retry or escalation route.
    Then The original request remains available. The person can tell who to contact and can continue without starting the original task again.
```

## Retrieval pack

- [Markup](../Support%2C%20Escalation%20and%20Handoffs.md#markup) — which structure and relationships does the variant need?
- [Layout](../Support%2C%20Escalation%20and%20Handoffs.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Support%2C%20Escalation%20and%20Handoffs.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Support%2C%20Escalation%20and%20Handoffs.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Support%2C%20Escalation%20and%20Handoffs.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Carry the task across a handoff](../Support%2C%20Escalation%20and%20Handoffs.md#carry-the-task-across-a-handoff)
- [Provide an escalation path](../Support%2C%20Escalation%20and%20Handoffs.md#provide-an-escalation-path)

## Verification and acceptance

Use a representative fixture with both teams or channels and the agreed response time. Verify whether the request reference reaches the next team and whether the person can follow up through an available route. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Traverse primary and alternative support and inspect consent, status and recovery in a representative handoff. Automated checks can collect Handoff status, retained state and return destination. For agent-assisted review retain before and after observations. Human judgement: Can the person identify who owns the next step and continue without retelling unnecessarily?

- `SUPPORT-ESCALATION-AND-HANDOFFS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Support%2C%20Escalation%20and%20Handoffs.md#L58)
- `SUPPORT-ESCALATION-AND-HANDOFFS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Support%2C%20Escalation%20and%20Handoffs.md#L59)
- `SUPPORT-ESCALATION-AND-HANDOFFS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Support%2C%20Escalation%20and%20Handoffs.md#L60)

Use the [manual and ACT procedures](../Support%2C%20Escalation%20and%20Handoffs.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
