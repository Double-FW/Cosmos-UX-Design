---
title: "Saving and Resuming a Task"
description: "Help people pause a task, recover their work and find the next action when they return."
---

# Saving and Resuming a Task

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Undo and redo](#undo-and-redo)
  - [Save changes](#save-changes)
  - [Eligibility checks](#eligibility-checks)
  - [Service entry](#service-entry)
  - [Task lists](#task-lists)
  - [Multi-step journeys](#multi-step-journeys)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Let people pause a task they cannot complete in one sitting and return to the right place. Show what has been saved and what remains to do. After an interruption, someone may remember their goal while needing a reminder of their last step, decisions or next action.

### Scope

Use this guide for unfinished tasks such as applications, bookings and multi-step forms, including their entry, eligibility, task list and step progression variants. Use [Forms](../../practices/forms.md) for field behaviour, [Client-side Routing](../../practices/client-side-routing.md) for route and focus handling, and [Refusal, Cancellation and Exit](../refusal-cancellation-and-exit/guide.md) when leaving or discarding work changes what the person can recover.

Use [Reminders and Saved Actions](../reminders-and-saved-actions/guide.md) when people want an optional cue to return to a saved task.

<span id="recommended-markup"></span>

## Markup

Use a labelled save button and a descriptive return link. Keep the saved state and next step available in text.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

- Put a clearly labelled save action near the task controls. Use ‘Save and leave’ only if the action saves the draft and then leaves the task. Use ‘Continue application’ or another task-specific label for the return action.
- Show the save state near the task. Distinguish changes still being edited, a save in progress and a confirmed save. If a draft is stored only on this device, say so where it affects how someone can return. Keep the save result easy to find after any announcement.
- On return, show the task name, a short summary of progress, anything that changed and the next action. Let people review and edit saved answers. Give them a stable route to continue, such as a draft list in their account if the service offers one.

<span id="recommended-behaviour"></span>

## Behaviour

### Save and leave

Save the completed inputs and enough context to know what remains. Keep entered values available while saving and after a failed request for as long as the current task can safely retain them. Confirm a save only after the storage location promised to the person has accepted it. Leave the task only after the save succeeds, unless the person explicitly chooses to leave with unsaved changes.

Keep focus in place during autosave. Make errors and changes that need action available as persistent feedback, with a retry or another safe way forward. Avoid announcing each autosave. Follow [Notifications and Status Messages](../../patterns/notifications-and-status-messages/guide.md#persistent-inline-feedback) for feedback.

### Return and reauthenticate

Restore the last confirmed draft and choose a return point that makes the next action clear. If sign-in has expired, explain why it is needed and which saved progress remains available. After sign-in, return people to the intended task if they still have access. If the task is unavailable, explain the outcome and offer a useful destination.

When returning to a new view, use a meaningful heading to orient the person. Preserve focus for in-place updates if it is still useful. Follow [Client-side Routing](../../practices/client-side-routing.md#first-load-and-route-changes) for the focus change.

### Recover changes and expiry

Distinguish session expiry from draft expiry. Explain what remains, what was lost and what the person can do next. Validate saved choices against current availability before asking for confirmation. If a previously selected option is gone, preserve other valid answers and ask the person to choose again.

If another tab or device has changed the draft, identify the newer state and offer a way to review or reconcile the difference. Keep recoverable work where the service can safely retain it. Require an explicit choice before replacing a newer draft with older conflicting work.

### Eligibility checks

Help people decide whether a service is suitable before they invest substantial effort or disclose unnecessary information. Start with plain, current criteria, what the service can and cannot do, and the intended audience. If a short check is necessary, explain why each question matters and ask only what is needed. Use [Forms](../../practices/forms.md) for field and error behaviour; do not make someone create an account merely to read eligibility conditions. Offer a route to ask for help or clarify an uncertain answer, including accessible alternatives for people who cannot complete the questionnaire.

Distinguish an indicative suitability check from a binding eligibility decision. Explain the source and limits of the result, relevant reasons, next steps and the route for correction or review where available. Do not present missing answers, unavailable services, unknown evidence or failed requests as ineligibility. Preserve valid answers when a person corrects a question; reassess dependent results and identify what changed. Only apply verified service rules, with the accountable service owner maintaining their currency. Do not infer a disability, identity, legal status or need from unrelated information. For agent-assisted checks, confirm the actual answers and disclose the basis and uncertainty; a recommendation is not an official determination.

### Service entry

Provide a start page or equivalent entry view for a service where the person needs to understand the commitment before starting. Identify the service, responsible organisation, intended outcome and who it is for. Explain actual prerequisites, information or documents required, expected costs, approximate effort or duration when known, how saving and returning work, and any deadlines or limits. Distinguish mandatory from optional information, estimates from promises and a start action from submission or authorisation. Use [Public organisation identifiers](../../practices/page-structure.md#public-organisation-identifiers) for identity where relevant.

Use a prominent, task-specific start link or button with the appropriate semantics. Provide a distinct return route for existing work and an alternative supported channel or help route before the person commits. Link to eligibility checks where appropriate rather than forcing a redundant gate. Do not require account creation or data collection before explaining the service when it is not necessary. For deep links or agent entry, present the same material requirements and continuation choices at the relevant point; do not skip essential context. If the service is unavailable, state the status and available next steps, rather than offering a misleading Start control.

### Task lists

Use a task list when a person has several distinct tasks that may be completed separately, possibly in more than one session. Organise them into meaningful groups and use a heading and list structure with descriptive links for tasks that can be opened. Associate each status with its task in visible text and programmatically, for example through an accessible description. Distinguish not started, in progress, completed, needs attention and unavailable or blocked, using labels rather than colour alone. Use status that reflects the actual saved state; completing a page does not necessarily complete the whole application.

Show dependencies explicitly and explain why a blocked task cannot yet be started and what enables it. Do not offer a dead link or disabled control without a usable explanation. Allow any permitted completion order and do not force linear navigation when tasks are independent. Keep the list's order and task identity stable while updating actual statuses. Provide a clear way back from each task; after return, identify the task and changed state without making the person reconstruct progress. If an edit invalidates a dependent completed task, mark it for review and explain why, keeping unrelated work. Show final submission or review as a separate action, not an automatic result of marking all tasks complete. Follow the save and return contract below when work persists.

### Multi-step journeys

Use a multi-step journey when the service needs a meaningful sequence of decisions or questions. Group related inputs into coherent steps and use a unique page title and main heading for each. Ask for one manageable decision or set of related information at a time. Explain branching or prerequisites when they affect what happens next. Provide a named Continue or Next action, a Back route that retains valid answers, and a way to stop or save where appropriate. Do not auto-advance merely because an option is selected; use explicit navigation and predictable focus when the new view opens. For validation use [Form Error Recovery](../form-error-recovery/guide.md). Provide help and correction at the point of need.

Map conditional branches and the state carried between steps. Revalidate affected answers when a previous decision changes and explain any removed or new questions; retain independent valid answers. Avoid claiming a fixed step total if the route depends on answers. Use [Step indicators](../../patterns/progress-indicators/guide.md#step-indicators) when orientation benefits from them; they are not themselves the step navigation. Make browser Back or equivalent platform navigation behave predictably; prevent stale or unauthorised direct access from skipping necessary prerequisites, while providing an explanation and a route to continue. Use [Showing What Changed Before Confirmation](../showing-what-changed-before-confirmation/guide.md#check-answers) for review and correction before committing. Confirm completion only on the actual service outcome, including uncertain or failed submission.

### Undo and redo

Use Undo to reverse an identifiable previous edit or action and Redo to reapply a supported reversed action. Distinguish undo history from saving a draft, deleting a record or cancelling an in-flight operation. Provide discoverable named controls and optional platform-appropriate shortcuts that follow [Keyboard shortcut hints](../../practices/keyboard-navigation.md#keyboard-shortcut-hints). Show what can be undone or redone where useful (for example, Undo crop). Expose unavailable states and meaningful feedback without relying on icons, colour or motion. Preserve the native text editor's undo behaviour where possible; avoid one key binding reversing two separate actions. Define the scope of the history and reasonable edit grouping, such as treating a token insertion or formatting change as one coherent operation.

Apply undo or redo to the exact relevant action and context. Restore the affected content, selection or logical focus and expose the current state, not merely a success toast. After a new edit following Undo, invalidate a redo branch that is no longer applicable; if a multi-branch history is supported, present its choices explicitly. Explain when history expires, is lost on navigation or is limited to the current session. Do not silently undo another person's newer update or apply an obsolete inverse to a changed record; reconcile versions and check authority. For remote or consequential actions, only promise reversal when the service can verify it. If reversal is pending, failed, partial or irreversible, report the actual outcome and provide correction or support; a compensating action is not the same as restoring the prior state. Test repeated undo/redo, boundary, branching, cancellation, failure and cross-session scope independently of save and autosave.

### Save changes

Use Save changes to commit an edited value or set of values to the stated storage scope. Keep editing, unsaved changes, saving, saved, failed and uncertain states distinguishable in persistent text. Explain whether edits are saved automatically, locally, as a draft, or only on an explicit Save action; distinguish saving from publishing, sending or submitting a consequential transaction. Label Save and Discard or Cancel according to their actual effects. Show unsaved work before leaving when its loss matters; offer a choice to stay, save or discard, without blocking users who deliberately leave. Do not require a browser-specific confirmation dialog as the sole explanation or recovery route.

Save the intended version after applicable validation and authority checks. A successful request confirms only the version actually accepted; if new edits occurred while saving, keep those changes and indicate that they are not yet saved. Avoid repeated announcements on autosave and keep focus and editing context. Do not clear unsaved values on validation or request failure; offer retry or an alternative and report uncertain results without claiming success. Prevent older responses or retries from replacing newer confirmed work; use an explicit version check and provide a way to review or reconcile conflicts without silently overwriting another person's changes. Discard restores the last accepted value or clearly explained new baseline and leaves unrelated work intact. If a save has already committed, do not imply that Cancel can undo it; use the separate undo or correction route. For external commitments use [Check answers](../showing-what-changed-before-confirmation/guide.md#check-answers) and any required confirmation. Test navigation, failure, storage scope, race conditions and actual persisted values.

<span id="reference-implementation"></span>

## Build this pattern

[Build Saving and Resuming a Task from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

Define what the service saves, who can reopen it, where it can be reopened, and what expires. Track the saved step and the draft version so retries and older copies cannot silently replace newer work. Keep a draft scoped to its task and authorised user. For shared devices or sensitive entries, decide what may be retained and explain any limits before the person relies on saving.

### Example: resuming an application

A person saves an application after entering their address and choosing an appointment. Their session expires before they return, and the appointment becomes unavailable.

| Starting state and action | Expected behaviour |
| --- | --- |
| The person selects ‘Save and leave’. | After confirmation, open the draft list and show ‘Application saved’ with a link to continue. If saving fails, keep the form open, retain the entered values and offer Retry. |
| The person follows the continuation link after their session expires. | Explain that sign-in is needed to continue. After successful sign-in, open the intended application and introduce the view with its heading. |
| The saved appointment is unavailable. | Keep the saved address and other valid answers. Show ‘Your appointment is no longer available’ alongside a ‘Choose another appointment’ action. Let the person review their current choices before submitting. |

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

Use fictitious task data and record the starting state, platform, method and result. Include keyboard and screen reader use for status feedback and return navigation.

| Method and action | Expected result |
| --- | --- |
| <span id="saving-and-resuming-a-task-01"></span> Enter several answers, select ‘Save and leave’, then return through the advertised route. Where cross-device access is supported, repeat on another device. | The save confirmation reflects the storage outcome. The right task, valid answers and next action are available through each advertised route. |
| <span id="saving-and-resuming-a-task-02"></span> Delay or fail a save, try leaving, then retry. Separately, trigger several autosaves while editing with a screen reader. | While the save is pending or has failed, the interface does not claim success or leave unexpectedly. Retained input is usable for retry. Autosave does not move focus or trigger repeated announcements. |
| <span id="saving-and-resuming-a-task-03"></span> Start from an expired session, follow the return route and sign in again. In a separate run use an expired or unavailable draft. | A valid draft reopens in context after sign-in. An unavailable draft gets a clear explanation and a route to recover, start again or get help where available. |
| <span id="saving-and-resuming-a-task-04"></span> Resume with an unavailable choice, then repeat after changing the same draft in a second tab or device. | Other valid work survives. The invalid choice has a clear correction route, and conflicting updates do not silently replace newer work. |
| <span id="saving-and-resuming-a-task-05"></span> In a representative task, pause and return after a delay. Ask the person to continue without supplying the next step. | Record whether they recognise the task, understand what was retained or changed and can resume or recover. Record where assistance was needed. |
| <span id="saving-and-resuming-a-task-08"></span> Test criteria and all fixture outcomes, correction, keyboard and screen reader, and alternative help. Verify rule accuracy separately with the service owner. | The status is truthful, reasons and options are accessible, and no technical failure masquerades as an eligibility decision. |
| <span id="saving-and-resuming-a-task-09"></span> Test new, returning, unavailable and direct entry routes, with enlarged text and keyboard or screen reader. | The person can identify the service, decide whether to start and reach the intended route without an unintended commitment. |
| <span id="saving-and-resuming-a-task-10"></span> Test all task states, independent order, dependency changes, saved return, reflow and screen reader status associations. | The person can choose a permitted next task, recognise changed statuses and resume without submitting inadvertently. |
| <span id="saving-and-resuming-a-task-11"></span> Test keyboard and screen reader, browser Back, failed validation, branching, direct links, reauthentication where applicable and final review. | Navigation and task context remain predictable and current; editing changes only affected data and steps. |
| <span id="saving-and-resuming-a-task-12"></span> Test repeated undo/redo, boundary states, new edit after undo, keyboard shortcuts and ordinary controls, scope, concurrent changes and failed reversal. | History is truthful and scoped; the actual content changes only as intended and recovery is clear. |
| <span id="saving-and-resuming-a-task-13"></span> Test manual and autosave variants, pending edits, late responses, version conflicts, failed requests, discard, navigation warning and reload from promised storage. | The displayed status and persisted value agree; the person retains control over unsaved changes and recovery. |

Use the source evaluations to plan [task resumption](https://github.com/Double-FW/Cognitive-UX-Design/blob/523df2fe9e47f8dd75d30b7920a9179d57a89bba/Interruption_Recovery_and_Task_Continuity.md#mem-rc-01--resume-a-paused-task) and [recovery from stale or expired state](https://github.com/Double-FW/Cognitive-UX-Design/blob/523df2fe9e47f8dd75d30b7920a9179d57a89bba/Interruption_Recovery_and_Task_Continuity.md#mem-rc-02--recover-stale-or-expired-state). The evidence informs what to evaluate. Choose and test a return point in the actual service context.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Form field has non-empty accessible name (e086e5)](../../qa/w3c-act/e086e5.md)
- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)

## Sources

- [Primer: Saving](https://primer.style/product/ui-patterns/saving/)
- [Apple: Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo)

- [GOV.UK: Check a service is suitable](https://design-system.service.gov.uk/patterns/check-a-service-is-suitable/)
- [GOV.UK: Start using a service](https://design-system.service.gov.uk/patterns/start-using-a-service/)
- [GOV.UK: Complete multiple tasks](https://design-system.service.gov.uk/patterns/complete-multiple-tasks/)
- [USWDS: Complete a complex form](https://designsystem.digital.gov/patterns/complete-a-complex-form/)

- [Interruption recovery and task continuity](https://github.com/Double-FW/Cognitive-UX-Design/blob/523df2fe9e47f8dd75d30b7920a9179d57a89bba/Interruption_Recovery_and_Task_Continuity.md)
- [Cognitive science evidence register: preparation and task resumption](https://github.com/Double-FW/Cognitive-UX-Design/blob/523df2fe9e47f8dd75d30b7920a9179d57a89bba/Cognitive_Science_Evidence_Register.md#e7)
- [task resumption](https://github.com/Double-FW/Cognitive-UX-Design/blob/523df2fe9e47f8dd75d30b7920a9179d57a89bba/Interruption_Recovery_and_Task_Continuity.md#mem-rc-01--resume-a-paused-task)
- [recovery from stale or expired state](https://github.com/Double-FW/Cognitive-UX-Design/blob/523df2fe9e47f8dd75d30b7920a9179d57a89bba/Interruption_Recovery_and_Task_Continuity.md#mem-rc-02--recover-stale-or-expired-state)
- [Form field has non-empty accessible name (e086e5)](https://www.w3.org/WAI/standards-guidelines/act/rules/e086e5/proposed/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
