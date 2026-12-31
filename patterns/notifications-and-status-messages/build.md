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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Notifications and Status Messages matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Select the relevant variant using the guide's behaviour sections. Distinguish a page notice from task feedback, empty data from loading or failure, and a partial outage from complete unavailability. For submission journeys verify the stored outcome before announcing success or offering retry, and specify the record's access, retrieval and retention.

Use the applicable owning practice and local checks for pull to refresh. Refreshing a view is a distinct request with feedback; apply the refresh outcome check only where the service offers this interaction. Test actual task outcomes and distinguish planned acceptance from executed results.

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

  @NOTIFICATIONS-AND-STATUS-MESSAGES-13
  Scenario: Read a page or service notice
    Given a service notice is present on arrival and can change during use
    When the person reads the page, receives a material update and dismisses it if supported
    Then the scope and next action are readable, including at magnification
    And the update is announced once without moving focus and essential information remains available

  @NOTIFICATIONS-AND-STATUS-MESSAGES-14
  Scenario: Distinguish empty, pending and failed content
    Given a list can return no items, no matches, a pending response or a failed response
    When the person encounters each state and changes or clears a filter
    Then the text identifies the actual state, with a useful action where applicable
    And the filter and focus remain usable and a failed request offers recovery

  @NOTIFICATIONS-AND-STATUS-MESSAGES-15
  Scenario: Recover from a service interruption
    Given a route can fail while the person has recoverable answers
    When the person reaches the error page and follows an available recovery route
    Then the page title and heading identify the problem and a safe next step
    And recoverable answers remain available and any loss or expiry is explained

  @NOTIFICATIONS-AND-STATUS-MESSAGES-16
  Scenario: Continue during partial service availability
    Given one service function fails while another remains available
    When the person attempts both functions and later returns to the affected task
    Then the affected function and consequences are identified and unaffected work remains usable
    And a supported alternative or recovery route is available and restored availability is clear

  @NOTIFICATIONS-AND-STATUS-MESSAGES-17
  Scenario: Confirm a recorded submission outcome
    Given a submission has a confirmed recorded outcome
    When the person reaches and reviews the confirmation page
    Then the title, heading and details accurately distinguish the recorded outcome from later decisions
    And the reference, next steps and available follow-up can be found again

  @NOTIFICATIONS-AND-STATUS-MESSAGES-18
  Scenario: Resolve an uncertain submission outcome
    Given a consequential request has been sent but its result cannot yet be determined
    When the person sees the uncertain outcome and follows the status or support route
    Then the service does not claim success or invite a duplicate commitment
    And the person can check the recorded outcome or identify a safe retry

  @NOTIFICATIONS-AND-STATUS-MESSAGES-19
  Scenario: Retrieve a submission record
    Given a submission record is retained under a stated access and retention policy
    When the authorised person reopens it and uses any offered download or print option
    Then the record is accessible and agrees with the actual submission and outcome
    And unauthorised access is prevented and retrieval failure or expiry has an explained recovery route

  @NOTIFICATIONS-AND-STATUS-MESSAGES-20
  Scenario: Refresh a collection without a gesture or lost work
    Given a collection offers pull to refresh and a named Refresh control with selected and edited items
    When the person refreshes with keyboard and separately click or tap, then repeats with the gesture, reordered responses, changed data and a failed update
    Then actual confirmed data, last update, preserved filters/draft and reading location agree across routes
    And failure is not claimed as success; an older response cannot overwrite newer data and retry or reconciliation remains available
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Why avoid toasts](guide.md#why-avoid-toasts)
- [Page and service notices](guide.md#page-and-service-notices)
- [Empty states](guide.md#empty-states)
- [Service error pages](guide.md#service-error-pages)
- [Partial service availability](guide.md#partial-service-availability)
- [Confirmation pages](guide.md#confirmation-pages)
- [Keep a submission record](guide.md#keep-a-submission-record)

- [Pull to refresh](../../practices/dynamic-content.md#pull-to-refresh)

## Verification and acceptance

Apply the progress suite only to progress displays. Its sequential keyboard focus expectation does not apply to a passive indicator. Test status announcements, persistent history, keyboard-operable actions and modal feedback as distinct behaviours. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Trigger success, repeated updates and failure and verify appropriate announcements, persistence and review where offered. Automated checks can collect Message visibility, live region changes and focus. For agent-assisted review retain before and after observations. Human judgement: Can the person understand what happened and find the message later?

- `NOTIFICATIONS-AND-STATUS-MESSAGES-01` · [Guide procedure and expected result](guide.md#notifications-and-status-messages-01)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-02` · [Guide procedure and expected result](guide.md#notifications-and-status-messages-02)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-03` · [Guide procedure and expected result](guide.md#notifications-and-status-messages-03)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-04` · In one fixture, mark the unread entry as read, reopen the centre, and check state, count and retention. Clear an entry where supported; check focus, empty or failed-loading state and failure recovery.  [Guide procedure and expected result](guide.md#notifications-and-status-messages-04)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-05` · [Guide procedure and expected result](guide.md#notifications-and-status-messages-05)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-06` · [Guide procedure and expected result](guide.md#notifications-and-status-messages-06)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-07` · Complete a report, open the centre, mark it read and inspect the count. In separate runs simulate a failed read update and block scripts.  [Guide procedure and expected result](guide.md#notifications-and-status-messages-07)

- `NOTIFICATIONS-AND-STATUS-MESSAGES-08` · Use the verification sequence for `NOTIFICATIONS-AND-STATUS-MESSAGES-04` above.

- `NOTIFICATIONS-AND-STATUS-MESSAGES-09` · Use the verification sequence for `NOTIFICATIONS-AND-STATUS-MESSAGES-04` above.

- `NOTIFICATIONS-AND-STATUS-MESSAGES-10` · Use the verification sequence for `NOTIFICATIONS-AND-STATUS-MESSAGES-07` above.

- `NOTIFICATIONS-AND-STATUS-MESSAGES-11` · Use the verification sequence for `NOTIFICATIONS-AND-STATUS-MESSAGES-07` above.

- `NOTIFICATIONS-AND-STATUS-MESSAGES-12` · Use the verification sequence for `NOTIFICATIONS-AND-STATUS-MESSAGES-07` above.

- `NOTIFICATIONS-AND-STATUS-MESSAGES-13` · Load a page with a notice, change it while using another control, and dismiss it where offered. [Guide procedure and expected result](guide.md#notifications-and-status-messages-13)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-14` · Exercise first-use empty, filtered no results, delayed loading and failed loading separately. [Guide procedure and expected result](guide.md#notifications-and-status-messages-14)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-15` · Interrupt a route with recoverable answers; inspect navigation, title, heading, retry, return and support. [Guide procedure and expected result](guide.md#notifications-and-status-messages-15)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-16` · Simulate a partial outage; use an unaffected function, attempt the affected function and restore service. [Guide procedure and expected result](guide.md#notifications-and-status-messages-16)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-17` · Submit a test request with a known recorded outcome and review the returned page. [Guide procedure and expected result](guide.md#notifications-and-status-messages-17)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-18` · Simulate an interrupted response after sending a consequential request; check stored state and recovery. [Guide procedure and expected result](guide.md#notifications-and-status-messages-18)
- `NOTIFICATIONS-AND-STATUS-MESSAGES-19` · Reopen a retained record, inspect accessible formats where offered, try unauthorised access and simulate retrieval failure or expiry. [Guide procedure and expected result](guide.md#notifications-and-status-messages-19)

- `NOTIFICATIONS-AND-STATUS-MESSAGES-20` · Test named non-gesture control, touch gesture where offered, duplicate and delayed responses, changed/unchanged results, outdated data, offline, retry, focus and edits. [Guide procedure and expected result](guide.md#notifications-and-status-messages-20)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
