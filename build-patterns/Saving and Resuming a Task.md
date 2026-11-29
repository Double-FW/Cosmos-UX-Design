---
title: "Build Saving and Resuming a Task"
description: "Specify and verify the Saving and Resuming a Task pattern in the host interface."
---

# Build Saving and Resuming a Task

## Standalone build prompt

Build Saving and Resuming a Task to draft feedback, return routes and recovery. Let people pause a task they cannot complete in one sitting and return to the right place. Show what has been saved and what remains to do. After an interruption, someone may remember their goal while needing a reminder of their last step, decisions or next action.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L43) to select additional checks.

```gherkin
Feature: Saving and Resuming a Task

  @SAVING-AND-RESUMING-A-TASK-01
  Scenario: The save confirmation reflects the storage outcome
    Given the host offers the applicable Saving and Resuming a Task variant
    When the tester follows this procedure: Enter several answers, select ‘Save and leave’, then return through the advertised route. Where cross-device access is supported, repeat on another device.
    Then The save confirmation reflects the storage outcome. The right task, valid answers and next action are available through each advertised route.

  @SAVING-AND-RESUMING-A-TASK-02
  Scenario: While the save is pending or has failed, the interface does not claim success or leave unexpectedly
    Given the host offers the applicable Saving and Resuming a Task variant
    When the tester follows this procedure: Delay or fail a save, try leaving, then retry. Separately, trigger several autosaves while editing with a screen reader.
    Then While the save is pending or has failed, the interface does not claim success or leave unexpectedly. Retained input is usable for retry. Autosave does not move focus or trigger repeated announcements.

  @SAVING-AND-RESUMING-A-TASK-03
  Scenario: A valid draft reopens in context after sign-in
    Given the host offers the applicable Saving and Resuming a Task variant
    When the tester follows this procedure: Start from an expired session, follow the return route and sign in again. In a separate run use an expired or unavailable draft.
    Then A valid draft reopens in context after sign-in. An unavailable draft gets a clear explanation and a route to recover, start again or get help where available.

  @SAVING-AND-RESUMING-A-TASK-04
  Scenario: Other valid work survives
    Given the host offers the applicable Saving and Resuming a Task variant
    When the tester follows this procedure: Resume with an unavailable choice, then repeat after changing the same draft in a second tab or device.
    Then Other valid work survives. The invalid choice has a clear correction route, and conflicting updates do not silently replace newer work.

  @SAVING-AND-RESUMING-A-TASK-05
  Scenario: Record whether they recognise the task, understand what was retained or changed and can resume or recover
    Given the host offers the applicable Saving and Resuming a Task variant
    When the tester follows this procedure: In a representative task, pause and return after a delay. Ask the person to continue without supplying the next step.
    Then Record whether they recognise the task, understand what was retained or changed and can resume or recover. Record where assistance was needed.
```

## Retrieval pack

- [Markup](../Saving%20and%20Resuming%20a%20Task.md#recommended-markup) — which structure and relationships does the variant need?
- [Layout](../Saving%20and%20Resuming%20a%20Task.md#recommended-layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Saving%20and%20Resuming%20a%20Task.md#recommended-behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Saving%20and%20Resuming%20a%20Task.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Saving%20and%20Resuming%20a%20Task.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Save and leave](../Saving%20and%20Resuming%20a%20Task.md#save-and-leave)
- [Return and reauthenticate](../Saving%20and%20Resuming%20a%20Task.md#return-and-reauthenticate)
- [Recover changes and expiry](../Saving%20and%20Resuming%20a%20Task.md#recover-changes-and-expiry)

## Verification and acceptance

Save, abandon, reload, reauthenticate and resume after changes and verify restored state. Automated checks can collect Saved fields and resume destination. For agent-assisted review retain before and after observations. Human judgement: Can the person tell what was saved and reach the correct continuation point?

- `SAVING-AND-RESUMING-A-TASK-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Saving%20and%20Resuming%20a%20Task.md#L88)
- `SAVING-AND-RESUMING-A-TASK-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Saving%20and%20Resuming%20a%20Task.md#L89)
- `SAVING-AND-RESUMING-A-TASK-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Saving%20and%20Resuming%20a%20Task.md#L90)
- `SAVING-AND-RESUMING-A-TASK-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Saving%20and%20Resuming%20a%20Task.md#L91)
- `SAVING-AND-RESUMING-A-TASK-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Saving%20and%20Resuming%20a%20Task.md#L92)

Use the [manual and ACT procedures](../Saving%20and%20Resuming%20a%20Task.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
