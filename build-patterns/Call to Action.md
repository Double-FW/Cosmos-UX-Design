---
title: "Build Call to Action"
description: "Specify and verify the Call to Action pattern in the host interface."
---

# Build Call to Action

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Call to Action to help people recognise and use the next step in a journey. Use a call to action (CTA) when people need to spot an important next step, such as starting an application, viewing an offer or completing an order. Make it clear what will happen before they activate it. A prominent control can still be hard to find if its purpose is unclear, it appears too late in reading order or its focus indicator disappears.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Call to Action matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Call to Action

  @CALL-TO-ACTION-01
  Scenario: Find the primary action and understand its consequences
    Given a page has a primary action and other nearby choices
    When the person reads the action and its surrounding information before activating it
    Then the visible wording distinguishes the action and identifies what happens next
    And material conditions, deadlines and consequences are available before the decision

  @CALL-TO-ACTION-02
  Scenario: Activate a destination and a command
    Given a page has a destination link and a separate command button
    When the person activates the link with Enter
    Then the stated destination opens
    When the person activates the button with Enter or Space
    Then the stated action occurs
    And each control exposes the role matching its behaviour and includes its visible wording in its accessible name

  @CALL-TO-ACTION-03
  Scenario: Find an action in a changed layout
    Given the primary action is near content that can wrap or obscure focus
    When the person tabs to the action
    Then its label, necessary boundary and focus indicator are visible
    And the action stays in a meaningful order relative to its supporting information

  @CALL-TO-ACTION-04
  Scenario: Activate one of two nearby actions
    Given two nearby actions have measurable pointer areas
    When the person activates one using supported touch or pointer input
    Then the intended action is activated without selecting its neighbour
    And its target meets the applicable criterion

  @CALL-TO-ACTION-05
  Scenario: Understand the result or recover from failure
    Given an action can succeed or fail and has a clear label
    When the person activates it and the action succeeds
    Then the result matches the promise made by the label
    When an attempted action is ineligible or fails
    Then feedback explains what happened and how the person can continue
```

## Retrieval pack

- [Markup](../Call%20to%20Action.md#markup) — which structure and relationships does the variant need?
- [Layout](../Call%20to%20Action.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Call%20to%20Action.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Call%20to%20Action.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Call%20to%20Action.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Apply the native link check to destinations and the native button check to commands. Verify the correct role and name, activate by each supported input and test the actual result and feedback. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Check link vs button role, visible name, keyboard activation and actual pointer target. Automated checks can collect Role, computed name and click target geometry. For agent-assisted review retain before and after observations. Human judgement: Can the person predict the next step and distinguish it from neighbouring actions?

- `CALL-TO-ACTION-01` · [Guide procedure and expected result](../Call%20to%20Action.md#call-to-action-01)
- `CALL-TO-ACTION-02` · [Guide procedure and expected result](../Call%20to%20Action.md#call-to-action-02)
- `CALL-TO-ACTION-03` · Increase text size, test a narrow viewport separately, and enable forced colours. Tab to the action in each applicable condition.  [Guide procedure and expected result](../Call%20to%20Action.md#call-to-action-03)
- `CALL-TO-ACTION-04` · Measure the actual pointer targets; where needed, check adjacent targets against the spacing exception. Repeat with supported touch and pointer inputs.  [Guide procedure and expected result](../Call%20to%20Action.md#call-to-action-04)
- `CALL-TO-ACTION-05` · [Guide procedure and expected result](../Call%20to%20Action.md#call-to-action-05)

Use the [manual and ACT procedures](../Call%20to%20Action.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
