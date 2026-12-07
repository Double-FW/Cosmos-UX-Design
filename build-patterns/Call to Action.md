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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L40) to select additional checks.

```gherkin
Feature: Call to Action

  @CALL-TO-ACTION-01
  Scenario: The action is easy to locate and its wording distinguishes it from nearby choices
    Given a view has a primary action with context about its outcome
    When the tester follows this procedure: Find the main action visually and then through keyboard or screen reader navigation. Read its label and the preceding context.
    Then The action is easy to locate and its wording distinguishes it from nearby choices. Conditions, deadlines and consequences needed for a decision are available before activation.

  @CALL-TO-ACTION-02
  Scenario: The visible wording is included in the name
    Given the fixture has a destination link and a separate command button
    When the tester follows this procedure: Inspect the role and accessible name. Use Enter on a link and Enter and Space on a button.
    Then The visible wording is included in the name. The role and keys match the behaviour, and activation reaches the stated destination or performs the stated action.

  @CALL-TO-ACTION-03
  Scenario: The label, any boundary needed to identify the control and its focus indicator remain visible
    Given the primary action appears near content that can wrap or obscure focus
    When the tester follows this procedure: Increase text size and test a narrow viewport separately. Turn on forced colours and Tab to the CTA.
    Then The label, any boundary needed to identify the control and its focus indicator remain visible. The action stays in a meaningful order relative to the information it needs.

  @CALL-TO-ACTION-04
  Scenario: The target meets the applicable criterion and people can activate it without accidentally selecting a neighbouring control
    Given two nearby actions have measurable pointer areas
    When the tester follows this procedure: Measure the actual pointer target and, where needed, check adjacent targets against the spacing exception. Try the supported touch and pointer inputs.
    Then The target meets the applicable criterion and people can activate it without accidentally selecting a neighbouring control.

  @CALL-TO-ACTION-05
  Scenario: The result matches the promise made by the label
    Given a command can succeed and can be ineligible or fail in a controlled run
    When the tester follows this procedure: Complete an action, then test an ineligible or failed attempt where relevant.
    Then The result matches the promise made by the label. Failure explains what happened and how to continue.
```

## Retrieval pack

- [Markup](../Call%20to%20Action.md#markup) — which structure and relationships does the variant need?
- [Layout](../Call%20to%20Action.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Call%20to%20Action.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Call%20to%20Action.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Call%20to%20Action.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Apply the native link check to destinations and the native button check to commands. Verify the correct role and name, activate by each supported input and test the actual result and feedback. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Check link vs button role, visible name, keyboard activation and actual pointer target. Automated checks can collect Role, computed name and click target geometry. For agent-assisted review retain before and after observations. Human judgement: Can the person predict the next step and distinguish it from neighbouring actions?

- `CALL-TO-ACTION-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Call%20to%20Action.md#L87)
- `CALL-TO-ACTION-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Call%20to%20Action.md#L88)
- `CALL-TO-ACTION-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Call%20to%20Action.md#L89)
- `CALL-TO-ACTION-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Call%20to%20Action.md#L90)
- `CALL-TO-ACTION-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Call%20to%20Action.md#L91)

Use the [manual and ACT procedures](../Call%20to%20Action.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
