---
title: "Build Reminders and Saved Actions"
description: "Specify and verify the Reminders and Saved Actions pattern in the host interface."
---

# Build Reminders and Saved Actions

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Reminders and Saved Actions to optional reminders and a reliable route back. Help people save an action they intend to do later and find it again when they are ready. Someone may miss a reminder because their device suppresses it, their contact details change or delivery fails. Give them a stable route to the action inside the service.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L42) to select additional checks.

```gherkin
Feature: Reminders and Saved Actions

  @REMINDERS-AND-SAVED-ACTIONS-01
  Scenario: Return to a saved task without relying on a reminder
    Given the service has a saved list and optional reminders
    When the person saves a task and returns through a reminder or the saved list
    Then the task, next action and any deadline are clear and the person can continue
    And the saved list remains available if a scheduled reminder is missed

  @REMINDERS-AND-SAVED-ACTIONS-02
  Scenario: Manage a reminder
    Given a saved task offers a reminder that can be scheduled, changed and cancelled
    When the person uses the controls with keyboard and a screen reader
    Then labels distinguish the timing, channel, outcome and expiry
    When the person cancels the reminder
    Then the saved task remains intact
    And snooze can be used where offered

  @REMINDERS-AND-SAVED-ACTIONS-03
  Scenario: Recover when saving or reminding fails
    Given saving a task, scheduling a reminder and delivering it can fail independently
    When one of those operations fails
    Then feedback identifies the failed operation and an available next step
    And an already saved task remains available when scheduling or delivery fails
    When the person retries a queued request
    Then the retry does not create a duplicate reminder

  @REMINDERS-AND-SAVED-ACTIONS-04
  Scenario: Update a reminder when its context changes
    Given a task has a deadline and a pending reminder with a known local time
    When the deadline or a supported time-zone or daylight-saving boundary changes
    Then the displayed time follows the stated scheduling rule
    When the task is completed or deleted before the queued reminder is due
    Then the obsolete reminder is suppressed

  @REMINDERS-AND-SAVED-ACTIONS-05
  Scenario: Follow an old reminder safely
    Given a reminder is followed after sign-out, task completion or expiry
    When the person opens the reminder
    Then the current task state is clear
    And private details remain protected and any required account check happens before they are shown

  @REMINDERS-AND-SAVED-ACTIONS-06
  Scenario: Return to an action after a delay
    Given a person has saved an action and may return by reminder or the saved list
    When the person returns after a delay
    Then the task and next action are identifiable and the person can complete or decline it
```

## Retrieval pack

- [Markup](../Reminders%20and%20Saved%20Actions.md#markup) — which structure and relationships does the variant need?
- [Layout](../Reminders%20and%20Saved%20Actions.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Reminders%20and%20Saved%20Actions.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Reminders%20and%20Saved%20Actions.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Save the action and schedule the reminder](../Reminders%20and%20Saved%20Actions.md#save-the-action-and-schedule-the-reminder)
- [Let people manage or stop reminders](../Reminders%20and%20Saved%20Actions.md#let-people-manage-or-stop-reminders)

## Verification and acceptance

For `REMINDERS-AND-SAVED-ACTIONS-06`, ask participants in an approved representative task to return after a delay by reminder and by saved list. Record whether they find the task, identify the next action and complete or decline it. Record reminder delivery separately from notice and task completion.

Treat saving and sending a reminder as separate events. Simulate time, permission and delivery changes in the test environment. Use participant observation for the delayed return task separately from delivery logs. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Opt in, edit, disable and return from a reminder or saved item and confirm no unintended opt-in. Automated checks can collect Preference persistence and scheduled-state changes. For agent-assisted review retain before and after observations. Human judgement: Can the person control reminders and understand what remains saved?

- `REMINDERS-AND-SAVED-ACTIONS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L82)
- `REMINDERS-AND-SAVED-ACTIONS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L83)
- `REMINDERS-AND-SAVED-ACTIONS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L84)
- `REMINDERS-AND-SAVED-ACTIONS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L85)
- `REMINDERS-AND-SAVED-ACTIONS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L86)
- `REMINDERS-AND-SAVED-ACTIONS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L87)

Use the [manual and ACT procedures](../Reminders%20and%20Saved%20Actions.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
