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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Notifications and Status Messages matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Notifications and Status Messages

  @NOTIFICATIONS-AND-STATUS-MESSAGES-01
  Scenario: The result is announced without moving focus and remains readable while relevant
    Given an ordinary action can succeed after a pending state
    When the person activates Save and the service confirms success
    Then a visible confirmation says that the change was saved
    And the update is available to assistive technology without moving focus
    And the confirmation remains available to read while relevant.

  @NOTIFICATIONS-AND-STATUS-MESSAGES-02
  Scenario: Correct an error or retry a failed request
    Given a form can return field errors and a separate request can fail
    When the person submits invalid answers
    Then errors are associated with the relevant fields and identify what to correct
    When a separate request fails
    Then task feedback explains how to retry and any recoverable draft remains available

  @NOTIFICATIONS-AND-STATUS-MESSAGES-03
  Scenario: Read a background notification
    Given a signed-in person is using another page and a background update arrives
    When the person continues their task and later opens Notifications
    Then the current task remains usable
    And the named notification centre provides the relevant entry with understandable content and actions

  @NOTIFICATIONS-AND-STATUS-MESSAGES-04
  Scenario: Reopen a read notification
    Given a notification was marked read
    When the person reopens the centre
    Then its read state and unread count agree
    And the entry remains available under the retention policy

  @NOTIFICATIONS-AND-STATUS-MESSAGES-05
  Scenario: Respond to urgent feedback in a modal
    Given an urgent decision is presented in a modal dialog
    When the person opens it and reads its choices
    Then the decision is identified and the underlying page is inactive
    When the person dismisses it using the keyboard
    Then focus returns to the opener or another logical location

  @NOTIFICATIONS-AND-STATUS-MESSAGES-06
  Scenario: Find information after a temporary toast
    Given a temporary toast reports information and a persistent source is available
    When the toast disappears before the person finishes reading it
    Then the same information, material conditions and any action remain available in a persistent place

  @NOTIFICATIONS-AND-STATUS-MESSAGES-07
  Scenario: Receive a completed report notification
    Given a background report can finish and its notification can be marked read
    When the report completes
    Then one unread entry is added and its count is updated


  @NOTIFICATIONS-AND-STATUS-MESSAGES-08
  Scenario: Clear a notification
    Given the notification centre supports clearing an entry
    When the person clears an entry
    Then focus moves to a logical position

  @NOTIFICATIONS-AND-STATUS-MESSAGES-09
  Scenario: Encounter an empty or failed notification centre
    Given the notification centre supports clearing an entry
    When the person clears an entry
    Then the empty or failed-loading state is clear
    And a failure has a recovery path

  @NOTIFICATIONS-AND-STATUS-MESSAGES-10
  Scenario: Mark a report notification read
    Given the notification centre has an unread report entry
    When the person marks the entry as read successfully
    Then the unread count reduces without removing the report entry

  @NOTIFICATIONS-AND-STATUS-MESSAGES-11
  Scenario: Recover from a failed read update
    Given the notification centre has an unread report entry
    When marking the entry read fails
    Then count and read state remain consistent
    And the person has a way to retry

  @NOTIFICATIONS-AND-STATUS-MESSAGES-12
  Scenario: Find a report notification without scripts
    Given a report has completed and scripts are blocked
    When the next page loads
    Then a working link provides access to the entry and updated count
```

## Retrieval pack

- [Markup](../Notifications%20and%20Status%20Messages.md#markup) — which structure and relationships does the variant need?
- [Layout](../Notifications%20and%20Status%20Messages.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Notifications%20and%20Status%20Messages.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Notifications%20and%20Status%20Messages.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Why avoid toasts](../Notifications%20and%20Status%20Messages.md#why-avoid-toasts)

## Verification and acceptance

Apply the progress suite only to progress displays. Its sequential keyboard focus expectation does not apply to a passive indicator. Test status announcements, persistent history, keyboard-operable actions and modal feedback as distinct behaviours. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Trigger success, repeated updates and failure and verify appropriate announcements, persistence and review where offered. Automated checks can collect Message visibility, live region changes and focus. For agent-assisted review retain before and after observations. Human judgement: Can the person understand what happened and find the message later?

- `NOTIFICATIONS-AND-STATUS-MESSAGES-01` · [Guide procedure and expected result](../Notifications%20and%20Status%20Messages.md#notifications-and-status-messages-01)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-02` · [Guide procedure and expected result](../Notifications%20and%20Status%20Messages.md#notifications-and-status-messages-02)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-03` · [Guide procedure and expected result](../Notifications%20and%20Status%20Messages.md#notifications-and-status-messages-03)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-04` · In one fixture, mark the unread entry as read, reopen the centre, and check state, count and retention. Clear an entry where supported; check focus, empty or failed-loading state and failure recovery.  [Guide procedure and expected result](../Notifications%20and%20Status%20Messages.md#notifications-and-status-messages-04)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-05` · [Guide procedure and expected result](../Notifications%20and%20Status%20Messages.md#notifications-and-status-messages-05)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-06` · [Guide procedure and expected result](../Notifications%20and%20Status%20Messages.md#notifications-and-status-messages-06)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-07` · Complete a report, open the centre, mark it read and inspect the count. In separate runs simulate a failed read update and block scripts.  [Guide procedure and expected result](../Notifications%20and%20Status%20Messages.md#notifications-and-status-messages-07)

- `NOTIFICATIONS-AND-STATUS-MESSAGES-08` · Use the verification sequence for `NOTIFICATIONS-AND-STATUS-MESSAGES-04` above.

- `NOTIFICATIONS-AND-STATUS-MESSAGES-09` · Use the verification sequence for `NOTIFICATIONS-AND-STATUS-MESSAGES-04` above.

- `NOTIFICATIONS-AND-STATUS-MESSAGES-10` · Use the verification sequence for `NOTIFICATIONS-AND-STATUS-MESSAGES-07` above.

- `NOTIFICATIONS-AND-STATUS-MESSAGES-11` · Use the verification sequence for `NOTIFICATIONS-AND-STATUS-MESSAGES-07` above.

- `NOTIFICATIONS-AND-STATUS-MESSAGES-12` · Use the verification sequence for `NOTIFICATIONS-AND-STATUS-MESSAGES-07` above.

Use the [manual and ACT procedures](../Notifications%20and%20Status%20Messages.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
