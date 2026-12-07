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
  Scenario: Both routes expose the task, next action and any deadline, and let the person continue
    Given the service offers a saved list and supports optional future reminders
    When the tester follows this procedure: Save without a reminder. Return through the service’s saved list. Repeat after scheduling a reminder and missing it.
    Then Both routes expose the task, next action and any deadline, and let the person continue.

  @REMINDERS-AND-SAVED-ACTIONS-02
  Scenario: Labels are clear and timing, channel, result and expiry are distinguishable
    Given a saved action allows a reminder to be scheduled, changed and cancelled
    When the tester follows this procedure: Use keyboard and a supported screen reader to schedule, change and cancel a reminder. Try snooze if available.
    Then Labels are clear and timing, channel, result and expiry are distinguishable. Cancelling a reminder leaves the saved task intact.

  @REMINDERS-AND-SAVED-ACTIONS-03
  Scenario: Feedback identifies the failed operation
    Given the fixture can fail save, scheduling or delivery independently
    When the tester follows this procedure: Fail saving, scheduling and delivery in separate runs. Retry a queued request.
    Then Feedback identifies the failed operation. A saved task remains available when scheduling or delivery fails. A retry does not create a duplicate reminder.

  @REMINDERS-AND-SAVED-ACTIONS-04
  Scenario: The displayed time matches the scheduling rule
    Given an action has a deadline and a pending reminder with a known local time
    When the tester follows this procedure: Change the deadline or cross a supported time-zone or daylight-saving boundary. Complete or delete the task before a queued reminder is due.
    Then The displayed time matches the scheduling rule. Obsolete reminders are suppressed.

  @REMINDERS-AND-SAVED-ACTIONS-05
  Scenario: The current state is clear
    Given an old reminder can be followed after sign-out, completion or expiry
    When the tester follows this procedure: Follow an old reminder after expiry, completion or sign-out. Check previews on a shared or locked device.
    Then The current state is clear. Private task details remain protected, and any account check occurs before those details are shown.

  @REMINDERS-AND-SAVED-ACTIONS-06
  Scenario: Record whether they can find the task, identify the next action and complete or decline it
    Given an approved representative task lets the participant return by a reminder or the saved list
    When the tester follows this procedure: In a representative task study, ask someone to save an action and return after a delay, once with a reminder and once through the saved list.
    Then Record whether they can find the task, identify the next action and complete or decline it. Record delivery separately from notice and completion.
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

Treat saving and sending a reminder as separate events. Simulate time, permission and delivery changes in the test environment. Use participant observation for the delayed return task separately from delivery logs. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Opt in, edit, disable and return from a reminder or saved item and confirm no unintended opt-in. Automated checks can collect Preference persistence and scheduled-state changes. For agent-assisted review retain before and after observations. Human judgement: Can the person control reminders and understand what remains saved?

- `REMINDERS-AND-SAVED-ACTIONS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L82)
- `REMINDERS-AND-SAVED-ACTIONS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L83)
- `REMINDERS-AND-SAVED-ACTIONS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L84)
- `REMINDERS-AND-SAVED-ACTIONS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L85)
- `REMINDERS-AND-SAVED-ACTIONS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L86)
- `REMINDERS-AND-SAVED-ACTIONS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Reminders%20and%20Saved%20Actions.md#L87)

Use the [manual and ACT procedures](../Reminders%20and%20Saved%20Actions.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
