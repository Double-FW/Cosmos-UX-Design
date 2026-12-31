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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Support, Escalation and Handoffs matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Select the applicable journey variants in the guide, including care signposting. Verify the actual service state and applicable dependencies; specialist decisions remain with the accountable owner.

For task delegation, apply the corresponding owning guidance and local checks. Verify the actual service state with synthetic fixtures and assess accessible decision and recovery outcomes; do not infer authority, permission or successful completion from a UI state.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Support, Escalation and Handoffs

  @SUPPORT-ESCALATION-AND-HANDOFFS-01
  Scenario: Find help when a task or channel fails
    Given a person's task has failed and the usual support channel is unavailable
    When the person looks for support using the available keyboard or screen reader route
    Then an accessible alternative can handle the same problem
    And its requirements and what to expect are clear

  @SUPPORT-ESCALATION-AND-HANDOFFS-02
  Scenario: Follow a request across a handoff
    Given a support request has an existing reference and needs another team or channel
    When the request is transferred
    Then the person can tell who owns the next step and can use the existing reference
    And relevant information is carried forward where appropriate

  @SUPPORT-ESCALATION-AND-HANDOFFS-03
  Scenario: Recover from a failed or delayed handoff
    Given a support request has been handed off and has a stated response time
    When the transfer fails or no response arrives within that time
    Then the original request remains available and the person can find a retry or escalation route
    And they can continue without starting the original task again

  @SUPPORT-ESCALATION-AND-HANDOFFS-04
  Scenario: Recognise and reach a clinically approved care route
    Given a synthetic healthcare fixture contains approved action, urgency, contact and uncertainty states
    When the person reads the recommendation without colour or images, follows the approved route and encounters an unavailable channel
    Then the action, timeframe and destination are identifiable and the approved alternative or fallback is available
    And the service neither invents an assessment nor claims a transfer has succeeded without confirmation

  @SUPPORT-ESCALATION-AND-HANDOFFS-05
  Scenario: Delegate bounded work and take back control
    Given a synthetic agent can propose, perform and transfer tasks with scoped approval and delayed operations
    When the person sets a limited scope, reviews a changed consequential action, stops pending work and follows a recovery or human handoff
    Then actual actions stay within current authority, approval is required where applicable and state distinguishes proposed, accepted, failed and uncertain work
    And no new unauthorised work starts after revocation and completed or in-flight effects and recovery limits are reported
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Support%2C%20Escalation%20and%20Handoffs.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Carry the task across a handoff](guide.md#carry-the-task-across-a-handoff)
- [Provide an escalation path](guide.md#provide-an-escalation-path)

- [Care signposting](guide.md#care-signposting)

- [Task delegation](guide.md#task-delegation)

## Verification and acceptance

Use a representative fixture with both teams or channels and the agreed response time. Verify whether the request reference reaches the next team and whether the person can follow up through an available route. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Traverse primary and alternative support and inspect consent, status and recovery in a representative handoff. Automated checks can collect Handoff status, retained state and return destination. For agent-assisted review retain before and after observations. Human judgement: Can the person identify who owns the next step and continue without retelling unnecessarily?

- `SUPPORT-ESCALATION-AND-HANDOFFS-01` · [Guide procedure and expected result](guide.md#support-escalation-and-handoffs-01)
- `SUPPORT-ESCALATION-AND-HANDOFFS-02` · [Guide procedure and expected result](guide.md#support-escalation-and-handoffs-02)
- `SUPPORT-ESCALATION-AND-HANDOFFS-03` · [Guide procedure and expected result](guide.md#support-escalation-and-handoffs-03)

- `SUPPORT-ESCALATION-AND-HANDOFFS-04` · Use synthetic clinically approved fixtures; test urgency text, reading order, alternative access and failed handoff. Clinical owner separately verifies rules, destinations and safe fallback. [Guide procedure and expected result](guide.md#support-escalation-and-handoffs-04)

- `SUPPORT-ESCALATION-AND-HANDOFFS-05` · Use synthetic actions and event traces; test within/outside scope, expiry, stale approval, seeded wrong target, nested delegation, stop and partial effects, handoff, accessible decision time and comparable non-agent route. [Guide procedure and expected result](guide.md#support-escalation-and-handoffs-05)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
