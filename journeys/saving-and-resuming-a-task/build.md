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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Saving and Resuming a Task matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Select the applicable journey variants in the guide, including eligibility checks, service entry, task lists, multi-step journeys. Verify the actual service state and applicable dependencies; specialist decisions remain with the accountable owner.

For undo and redo, save changes, use the applicable variant in the owning guide. Verify the actual editing state, correction, cancellation and commitment or insertion outcome.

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

  @SAVING-AND-RESUMING-A-TASK-08
  Scenario: Check service suitability and correct an answer
    Given the service has verified suitability criteria and supported eligible, ineligible and uncertain results
    When the person reads the criteria, completes a check, corrects an answer and separately encounters an unavailable result
    Then the actual status, relevant reason, limits and next step are understandable and dependent results update
    And missing or failed information is not treated as ineligibility and a useful help or review route is available

  @SAVING-AND-RESUMING-A-TASK-09
  Scenario: Start or return to a service with informed context
    Given a service offers new and returning routes and has applicable prerequisites and time or cost information
    When the person reads the entry, starts a new task or returns to saved work, and separately encounters service unavailability
    Then the service purpose, prerequisites, commitment and actual destination are clear before activation
    And the return or alternate route remains usable and an unavailable service is not presented as ready

  @SAVING-AND-RESUMING-A-TASK-10
  Scenario: Complete independent tasks and recover blocked dependencies
    Given a task list includes independent, completed and prerequisite-dependent tasks
    When the person opens and completes a permitted task, returns to the list and edits an answer that invalidates a dependent task
    Then task names and statuses are associated and actual saved states update including the affected dependent task
    And blocked tasks have an explanation and route to unblock, and the final commitment remains separate

  @SAVING-AND-RESUMING-A-TASK-11
  Scenario: Navigate a branching journey and return to edit
    Given a multi-step journey has conditional questions and a later review
    When the person continues, returns to edit an earlier answer and follows the changed branch
    Then each view has a meaningful title and focus route, and independent valid answers remain available
    And obsolete dependent answers are revalidated or removed with explanation and no commitment occurs until the intended confirmation

  @SAVING-AND-RESUMING-A-TASK-12
  Scenario: Reverse and reapply the intended action
    Given a task supports undo and redo for several identifiable edits
    When the person undoes and redoes an edit, undoes again and creates a new edit, then separately encounters a failed reversal
    Then the affected content, history availability and logical focus reflect the actual action or failure
    And an obsolete redo branch cannot silently execute and irreversible or uncertain outcomes are not reported as reversed

  @SAVING-AND-RESUMING-A-TASK-13
  Scenario: Save the intended version or discard unsaved changes
    Given an editable record supports explicit saving or autosave and concurrent updates
    When the person edits, saves, edits while a save is pending and encounters a conflicting or failed save, then chooses whether to discard
    Then feedback identifies the actually accepted version and preserves unsaved edits and the correction or retry route
    And discard does not delete the committed record or silently overwrite newer work, and a later save reflects the intended current value
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Saving%20and%20Resuming%20a%20Task.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Save and leave](guide.md#save-and-leave)
- [Return and reauthenticate](guide.md#return-and-reauthenticate)
- [Recover changes and expiry](guide.md#recover-changes-and-expiry)

- [Eligibility checks](guide.md#eligibility-checks)
- [Service entry](guide.md#service-entry)
- [Task lists](guide.md#task-lists)
- [Multi-step journeys](guide.md#multi-step-journeys)

- [Undo and redo](guide.md#undo-and-redo)
- [Save changes](guide.md#save-changes)

## Verification and acceptance

Use controlled fixtures for session expiry, changed choices and draft conflicts. Compare stored data to what the person can review after return, and observe whether they can continue with the context provided. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Save, abandon, reload, reauthenticate and resume after changes and verify restored state. Automated checks can collect Saved fields and resume destination. For agent-assisted review retain before and after observations. Human judgement: Can the person tell what was saved and reach the correct continuation point?

- `SAVING-AND-RESUMING-A-TASK-01` · [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-01)
- `SAVING-AND-RESUMING-A-TASK-02` · In the same editable draft, delay or fail Save and leave, check retained input and retry, then trigger autosave while continuing to edit. Check focus and announcements with a supported screen reader.  [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-02)
- `SAVING-AND-RESUMING-A-TASK-03` · [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-03)
- `SAVING-AND-RESUMING-A-TASK-04` · [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-04)
- `SAVING-AND-RESUMING-A-TASK-05` · [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-05)

- `SAVING-AND-RESUMING-A-TASK-06` · Expire the session and make the saved draft unavailable in a controlled fixture. Sign in through the return route and check the explanation and available recovery, restart or support route.

- `SAVING-AND-RESUMING-A-TASK-07` · Use the verification sequence for `SAVING-AND-RESUMING-A-TASK-02` above.

- `SAVING-AND-RESUMING-A-TASK-08` · Test criteria and all fixture outcomes, correction, keyboard and screen reader, and alternative help. Verify rule accuracy separately with the service owner. [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-08)
- `SAVING-AND-RESUMING-A-TASK-09` · Test new, returning, unavailable and direct entry routes, with enlarged text and keyboard or screen reader. [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-09)
- `SAVING-AND-RESUMING-A-TASK-10` · Test all task states, independent order, dependency changes, saved return, reflow and screen reader status associations. [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-10)
- `SAVING-AND-RESUMING-A-TASK-11` · Test keyboard and screen reader, browser Back, failed validation, branching, direct links, reauthentication where applicable and final review. [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-11)

- `SAVING-AND-RESUMING-A-TASK-12` · Test repeated undo/redo, boundary states, new edit after undo, keyboard shortcuts and ordinary controls, scope, concurrent changes and failed reversal. [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-12)
- `SAVING-AND-RESUMING-A-TASK-13` · Test manual and autosave variants, pending edits, late responses, version conflicts, failed requests, discard, navigation warning and reload from promised storage. [Guide procedure and expected result](guide.md#saving-and-resuming-a-task-13)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
