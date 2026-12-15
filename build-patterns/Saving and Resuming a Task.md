---
title: "Build Saving and Resuming a Task"
description: "Specify and verify the Saving and Resuming a Task pattern in the host interface."
---

# Build Saving and Resuming a Task

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Saving and Resuming a Task to draft feedback, return routes and recovery. Let people pause a task they cannot complete in one sitting and return to the right place. Show what has been saved and what remains to do. After an interruption, someone may remember their goal while needing a reminder of their last step, decisions or next action.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Saving and Resuming a Task matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Saving and Resuming a Task

  @SAVING-AND-RESUMING-A-TASK-01
  Scenario: Save and return to the right task
    Given a draft has editable answers and offers Save and leave
    When the person enters answers, chooses Save and leave and the service confirms storage
    Then the confirmation reflects the actual storage outcome
    When the person returns through an advertised route, including another device if supported
    Then the right task, retained valid answers and next action are available

  @SAVING-AND-RESUMING-A-TASK-02
  Scenario: Wait for a save before leaving
    Given a draft has editable answers and its save can be delayed or fail
    When the person requests Save and leave
    Then the interface does not claim success or leave unexpectedly while pending or failed
    And retained input remains usable for retry

  @SAVING-AND-RESUMING-A-TASK-03
  Scenario: A valid draft reopens in context after sign-in
    Given an expired session has a return route and the fixture can return a valid or unavailable draft
    When the person follows the return route and signs in again
    Then a valid draft reopens in context with its retained answers and next action available

  @SAVING-AND-RESUMING-A-TASK-06
  Scenario: Explain an unavailable draft after sign-in
    Given the session has expired and the saved draft is unavailable
    When the person follows the return route and signs in again
    Then the service explains that the draft is unavailable
    And offers an applicable route to recover, start again or get help.

  @SAVING-AND-RESUMING-A-TASK-04
  Scenario: Recover an unavailable choice or conflicting draft
    Given a saved draft contains valid work and a choice that can become unavailable
    When the person resumes after that choice becomes unavailable
    Then the other valid work remains and a correction route is clear
    When the same draft has conflicting updates from another session
    Then newer work is not silently replaced

  @SAVING-AND-RESUMING-A-TASK-05
  Scenario: Record whether they recognise the task, understand what was retained or changed and can resume or recover
    Given an approved task study starts with a participant partway through a saved task
    When In a representative task, pause and return after a delay. Ask the person to continue without supplying the next step.
    Then the returned task identifies the draft and shows what was retained or changed
    And the person can continue or find a recovery route.

  @SAVING-AND-RESUMING-A-TASK-07
  Scenario: Continue editing during autosave
    Given the person is editing a draft with autosave
    When autosave runs
    Then focus does not move
    And repeated announcements do not interrupt the task
```

## Retrieval pack

- [Markup](../Saving%20and%20Resuming%20a%20Task.md#markup) — which structure and relationships does the variant need?
- [Layout](../Saving%20and%20Resuming%20a%20Task.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Saving%20and%20Resuming%20a%20Task.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Saving%20and%20Resuming%20a%20Task.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Saving%20and%20Resuming%20a%20Task.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Save and leave](../Saving%20and%20Resuming%20a%20Task.md#save-and-leave)
- [Return and reauthenticate](../Saving%20and%20Resuming%20a%20Task.md#return-and-reauthenticate)
- [Recover changes and expiry](../Saving%20and%20Resuming%20a%20Task.md#recover-changes-and-expiry)

## Verification and acceptance

Use controlled fixtures for session expiry, changed choices and draft conflicts. Compare stored data to what the person can review after return, and observe whether they can continue with the context provided. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Save, abandon, reload, reauthenticate and resume after changes and verify restored state. Automated checks can collect Saved fields and resume destination. For agent-assisted review retain before and after observations. Human judgement: Can the person tell what was saved and reach the correct continuation point?

- `SAVING-AND-RESUMING-A-TASK-01` · [Guide procedure and expected result](../Saving%20and%20Resuming%20a%20Task.md#saving-and-resuming-a-task-01)
- `SAVING-AND-RESUMING-A-TASK-02` · In the same editable draft, delay or fail Save and leave, check retained input and retry, then trigger autosave while continuing to edit. Check focus and announcements with a supported screen reader.  [Guide procedure and expected result](../Saving%20and%20Resuming%20a%20Task.md#saving-and-resuming-a-task-02)
- `SAVING-AND-RESUMING-A-TASK-03` · [Guide procedure and expected result](../Saving%20and%20Resuming%20a%20Task.md#saving-and-resuming-a-task-03)
- `SAVING-AND-RESUMING-A-TASK-04` · [Guide procedure and expected result](../Saving%20and%20Resuming%20a%20Task.md#saving-and-resuming-a-task-04)
- `SAVING-AND-RESUMING-A-TASK-05` · [Guide procedure and expected result](../Saving%20and%20Resuming%20a%20Task.md#saving-and-resuming-a-task-05)

- `SAVING-AND-RESUMING-A-TASK-06` · Expire the session and make the saved draft unavailable in a controlled fixture. Sign in through the return route and check the explanation and available recovery, restart or support route.

- `SAVING-AND-RESUMING-A-TASK-07` · Use the verification sequence for `SAVING-AND-RESUMING-A-TASK-02` above.

Use the [manual and ACT procedures](../Saving%20and%20Resuming%20a%20Task.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
