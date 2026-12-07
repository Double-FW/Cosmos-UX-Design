---
title: "Build Notifications and Status Messages"
description: "Specify and verify the Notifications and Status Messages pattern in the host interface."
---

# Build Notifications and Status Messages

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Notifications and Status Messages to make updates noticeable, actionable and available to revisit. Keep important feedback where people can find it. Someone may miss a short-lived toast while reading another part of the page, using magnification or listening to a screen reader. Put feedback about the current task near that task. Give people a notification centre for updates they may need to review later.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L35) to select additional checks.

```gherkin
Feature: Notifications and Status Messages

  @NOTIFICATIONS-AND-STATUS-MESSAGES-01
  Scenario: The result is announced without moving focus and remains readable while relevant
    Given an ordinary action can succeed after a pending state
    When the tester follows this procedure: Trigger a routine action. Wait, then find its feedback visually and with a screen reader.
    Then The result is announced without moving focus and remains readable while relevant.

  @NOTIFICATIONS-AND-STATUS-MESSAGES-02
  Scenario: Errors are associated with the relevant fields or task
    Given a form can return several field errors and the service can fail a separate request
    When the tester follows this procedure: Trigger several field errors and a separate failed request. Follow the recovery instructions.
    Then Errors are associated with the relevant fields or task. The feedback identifies what to correct or how to retry, and the draft remains available.

  @NOTIFICATIONS-AND-STATUS-MESSAGES-03
  Scenario: The update leaves the current task usable
    Given a signed-in person can receive an unread item while using another page
    When the tester follows this procedure: Receive a background update while working elsewhere. Open Notifications with the keyboard and read the entries.
    Then The update leaves the current task usable. The centre has a clear name and the relevant entry has understandable content and actions.

  @NOTIFICATIONS-AND-STATUS-MESSAGES-04
  Scenario: Read state and counts agree
    Given the notification centre has an unread item and can be emptied or fail to load
    When the tester follows this procedure: Mark an entry as read, clear an entry if supported, then reopen the centre. Test the empty and failed-loading states.
    Then Read state and counts agree. A read entry remains available according to the retention policy. Clearing leaves a logical focus position and failure has a recovery path.

  @NOTIFICATIONS-AND-STATUS-MESSAGES-05
  Scenario: The modal identifies the decision, keeps the background inactive and can be dismissed
    Given an urgent feedback variant opens a modal with documented actions
    When the tester follows this procedure: Test any modal used for urgent feedback. Open it, read its choices and dismiss it with the keyboard.
    Then The modal identifies the decision, keeps the background inactive and can be dismissed. Focus returns to the opener or the next logical place.

  @NOTIFICATIONS-AND-STATUS-MESSAGES-06
  Scenario: The same information can still be found
    Given the host uses a temporary toast alongside any persistent source of information
    When the tester follows this procedure: Review any remaining toast while magnified and with a screen reader. Let it disappear.
    Then The same information can still be found. Any action or material condition is available in a persistent place.

  @NOTIFICATIONS-AND-STATUS-MESSAGES-07
  Scenario: The report adds one unread entry
    Given a background task can finish and the unread entry can be marked read or rejected
    When the tester follows this procedure: Follow the worked example from a background completion to marking the notice as read. Repeat with scripts blocked and simulate a failed read update separately.
    Then The report adds one unread entry. With scripts blocked, the updated count and entry are available on the next page load. The centre opens from a working link. A successful read update decreases the count without removing the report entry. A failed update leaves the count and read state consistent and gives the person a way to retry.
```

## Retrieval pack

- [Markup](../Notifications%20and%20Status%20Messages.md#markup) — which structure and relationships does the variant need?
- [Layout](../Notifications%20and%20Status%20Messages.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Notifications%20and%20Status%20Messages.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Notifications%20and%20Status%20Messages.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Why avoid toasts](../Notifications%20and%20Status%20Messages.md#why-avoid-toasts)

## Verification and acceptance

Apply the progress suite only to progress displays. Its sequential keyboard focus expectation does not apply to a passive indicator. Test status announcements, persistent history, keyboard-operable actions and modal feedback as distinct behaviours. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Trigger success, repeated updates and failure and verify appropriate announcements, persistence and review where offered. Automated checks can collect Message visibility, live region changes and focus. For agent-assisted review retain before and after observations. Human judgement: Can the person understand what happened and find the message later?

- `NOTIFICATIONS-AND-STATUS-MESSAGES-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#L116)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#L117)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#L118)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#L119)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#L120)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#L121)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#L122)

Use the [manual and ACT procedures](../Notifications%20and%20Status%20Messages.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
