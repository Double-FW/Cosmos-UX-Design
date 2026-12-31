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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Call to Action matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Select the appropriate action-group, menu, toolbar, overflow or launcher interaction model. Apply ordinary button/link semantics to simple groups; apply a complete composite contract only to true command widgets. Keep keyboard shortcuts optional with equivalent visible controls.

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

  @CALL-TO-ACTION-06
  Scenario: Use related buttons as separate actions
    Given a simple group contains a primary and secondary action
    When the person tabs through the group and activates a chosen action after the layout changes
    Then each button has its own name, focus and effect in meaningful order
    And the secondary action does not also submit or invoke the primary

  @CALL-TO-ACTION-07
  Scenario: Choose the default or an alternative split command
    Given a split button has a named default and a separate alternatives trigger
    When the person opens and cancels the alternatives and then selects an alternative or activates the default
    Then opening or cancelling the alternatives does not execute the default
    And focus returns logically and each command performs only its stated action

  @CALL-TO-ACTION-08
  Scenario: Navigate a command menu without invoking the wrong action
    Given a command menu offers ordinary, disabled and checkable items and may have submenus
    When the person opens it, navigates its items, opens or closes any submenu and activates a permitted command
    Then menu roles, states and active item agree with its keyboard model and a disabled item cannot activate
    And Escape and Tab provide logical exit routes without unintended execution

  @CALL-TO-ACTION-09
  Scenario: Operate toolbar controls and leave the toolbar
    Given a labelled composite toolbar contains commands and at least one stateful or popup tool
    When the person uses Tab to enter, arrow keys to navigate, activates a tool and leaves
    Then focus is visible and the state of the tool is correctly exposed
    And the toolbar does not intercept necessary editing keys or trap focus

  @CALL-TO-ACTION-10
  Scenario: Reach a command moved to overflow
    Given a responsive group moves commands into an overflow route
    When the person focuses an action and changes layout, opens overflow and activates that action
    Then the relocated command remains discoverable, named and available without a duplicate focusable copy
    And focus has a logical destination and the same command executes

  @CALL-TO-ACTION-11
  Scenario: Expand and dismiss a group of launcher actions
    Given a named launcher reveals secondary commands
    When the person opens it, reaches its actions and dismisses it without choosing
    Then expansion exposes the actions without executing them and hidden controls are skipped
    And the focus route follows the chosen disclosure or menu contract and an equivalent route remains available

  @CALL-TO-ACTION-12
  Scenario: Discover and use an optional keyboard shortcut
    Given an action has a visible control and an actual documented shortcut
    When the person discovers the hint, invokes the shortcut and uses the ordinary control, then types in an unrelated field
    Then the hint and actual binding agree and both routes have the same outcome and safeguards
    And unrelated input is not captured and applicable disable or remap options work
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Call%20to%20Action.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

- [Button groups](guide.md#button-groups)
- [Split buttons](guide.md#split-buttons)
- [Command menus and menubars](guide.md#command-menus-and-menubars)
- [Toolbars](guide.md#toolbars)
- [Overflow controls](guide.md#overflow-controls)
- [Expandable action launchers](guide.md#expandable-action-launchers)
- [Keyboard shortcut hints](../../practices/keyboard-navigation.md#keyboard-shortcut-hints)

## Verification and acceptance

Apply the native link check to destinations and the native button check to commands. Verify the correct role and name, activate by each supported input and test the actual result and feedback. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Check link vs button role, visible name, keyboard activation and actual pointer target. Automated checks can collect Role, computed name and click target geometry. For agent-assisted review retain before and after observations. Human judgement: Can the person predict the next step and distinguish it from neighbouring actions?

- `CALL-TO-ACTION-01` · [Guide procedure and expected result](guide.md#call-to-action-01)
- `CALL-TO-ACTION-02` · [Guide procedure and expected result](guide.md#call-to-action-02)
- `CALL-TO-ACTION-03` · Increase text size, test a narrow viewport separately, and enable forced colours. Tab to the action in each applicable condition.  [Guide procedure and expected result](guide.md#call-to-action-03)
- `CALL-TO-ACTION-04` · Measure the actual pointer targets; where needed, check adjacent targets against the spacing exception. Repeat with supported touch and pointer inputs.  [Guide procedure and expected result](guide.md#call-to-action-04)
- `CALL-TO-ACTION-05` · [Guide procedure and expected result](guide.md#call-to-action-05)

- `CALL-TO-ACTION-06` · Test group at narrow width, forced colours and ordinary layout with keyboard and pointer; compare actual outcomes. [Guide procedure and expected result](guide.md#call-to-action-06)
- `CALL-TO-ACTION-07` · Open, cancel and choose an alternative; repeat default activation and any supported default change. [Guide procedure and expected result](guide.md#call-to-action-07)
- `CALL-TO-ACTION-08` · Test button-menu, nested, checkable and menubar variants as applicable; record focus, expanded and checked states, disabled activation and dismissal. [Guide procedure and expected result](guide.md#call-to-action-08)
- `CALL-TO-ACTION-09` · Test entry, oriented navigation, activation, tool-specific keys, popup dismissal, removed tools and Tab exit. [Guide procedure and expected result](guide.md#call-to-action-09)
- `CALL-TO-ACTION-10` · Test resize while focused, zoom, overflow dismissal, scrolling if applicable and ordinary baseline. [Guide procedure and expected result](guide.md#call-to-action-10)
- `CALL-TO-ACTION-11` · Test open, keyboard navigation, cancellation, touch, reduced motion, enlarged text and fallback. [Guide procedure and expected result](guide.md#call-to-action-11)
- `CALL-TO-ACTION-12` · Test visible key hint, supported bindings, editing, assistive technology conflicts and remap/disable where applicable. [Guide procedure and expected result](guide.md#call-to-action-12)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
