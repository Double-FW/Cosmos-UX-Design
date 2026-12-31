---
title: "Notifications and Status Messages"
description: "Give people feedback they can read at their own pace, act on and find again."
---

# Notifications and Status Messages

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Refresh feedback](#refresh-feedback)
  - [Page and service notices](#page-and-service-notices)
  - [Empty states](#empty-states)
  - [Service error pages](#service-error-pages)
  - [Partial service availability](#partial-service-availability)
  - [Confirmation pages](#confirmation-pages)
  - [Keep a submission record](#keep-a-submission-record)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Keep important feedback where people can find it. Someone may miss a short-lived toast while reading another part of the page, using magnification or listening to a screen reader. Put feedback about the current task near that task. Give people a notification centre for updates they may need to review later.

Use [Making Important Information Stand Out](../../practices/making-important-information-stand-out.md) to decide what deserves emphasis when several messages or cues compete for attention.

### Choose a pattern

| Pattern | Use it for | Announcement and focus | How long it stays available |
| --- | --- | --- | --- |
| **Persistent inline message** | A saved change, a failed request or a next step in the current task. | Use a polite status region for routine updates and keep focus where the person is working. For validation, use field errors and the [Forms recovery guidance](../../practices/forms.md#error-messages), including summary focus where appropriate. | Keep it available while it matters. Clear or replace it when the state changes, or let the person dismiss it if they can still find any information they need. |
| **Notification centre** | Background jobs, account updates and messages people may need across pages or visits. | Let the person open the destination. A dedicated page follows normal navigation. For an in-page panel, use its documented focus and dismissal behaviour. Let people read entries in order. | Keep entries according to a clear retention policy. Give people a way to revisit relevant notices and distinguish read, unread and actionable items. |
| **Modal dialog** | A decision or acknowledgement that must happen before the current task can continue safely. | Move focus into the named dialog, make the background inactive and provide a keyboard route to dismiss or decline it. | Keep it available until the person responds or dismisses it. Follow [Modal Dialogs](../modal-dialogs/guide.md) for containment and focus return. |
| **Page notice** | A condition affecting a page or service. | Use readable content on arrival; announce material in-place changes once. | While relevant, with essential information available after dismissal. |
| **Empty, error or degraded state** | Explain absent or unavailable content and offer recovery. | Follow normal navigation for new pages; keep task context during in-place changes. | Until the state changes or recovery is complete. |
| **Confirmation page and submission record** | Explain an actual outcome and offer future reference. | Follow normal navigation; do not announce success before it is known. | Confirmation while relevant; record available according to explained retention. |

A live region is an announcement mechanism. Pair it with visible inline feedback or a persistent record where people need to read the message again.

<span id="recommended-markup"></span>

## Markup

Use [Progress Indicators](../progress-indicators/guide.md) when people need the measure or stage of a running task.

Keep feedback available in text. Use a status region for routine announcements where appropriate, and native links or buttons for recovery.

<span id="recommended-layout"></span>

## Layout

Put task feedback where someone is working and keep recovery actions close to the message they address.

<span id="recommended-behaviour"></span>

## Behaviour

### Why avoid toasts

A toast appears briefly and may vanish before someone can find it, read it or reach an action. Keep errors, undo opportunities, deadlines, terms and other information that affects a decision in a persistent place. Where a product uses a toast for a low-priority update, make the same information available through the task or notification history and avoid duplicate announcements.

Review any time-limited prompt that pressures people to act or makes it harder to find a choice or material condition. See [Deceptive Patterns and Inclusive Experience Evaluation](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation).

### Page and service notices

Use a page notice or service-wide banner for information affecting the page or a defined service, rather than feedback on a particular field or action. State what is affected, who needs to act, what to do and when, if known. Give it a meaningful heading or label and keep it near the start of the affected content in reading order. Do not obscure content or controls when zoomed. Use text and meaningful links, not colour or an icon alone.

On initial page load the notice is ordinary readable content, not an automatic alert. For a material update during use, announce the changed information once through the appropriate live region without moving focus; reserve assertive announcements for genuinely urgent changes. If dismissal is offered, make it keyboard operable and keep essential information available elsewhere. Do not hide a newly changed material condition merely because an earlier notice was dismissed.

### Empty states

Distinguish a successful response containing no items from content that is still loading or could not load. Explain why the area is empty when known. On first use show the next useful action, such as creating an item; for a filtered list with no matches, retain the search and filters and offer a way to change or clear them. An empty history may simply need an explanation rather than an invented action.

Keep the heading and relevant controls available. For an in-place result change, use a polite status message where needed and leave focus at the initiating control unless it no longer exists. A failed request needs failure feedback and recovery, not a false “no results”. Follow [Progress Indicators](../progress-indicators/guide.md#updating-existing-content-and-recovery) for pending and failed loading.

### Service error pages

When a service or route cannot be delivered, give the error view a meaningful page title and main heading, explain the impact in plain language, and provide an available next step. Use normal [route-change behaviour](../../practices/client-side-routing.md#first-load-and-route-changes) for a replacement page; for an in-place failure keep the person's context and focus. Distinguish a missing page, a temporary interruption and an unknown transaction outcome. Do not expose internal diagnostics or personal data.

Offer a safe retry when the operation can be repeated, a working route back or an alternative channel. Preserve recoverable answers and choices; explain any loss or expiry rather than promising recovery that is not available. For consequential submissions, check the stored outcome before inviting another submission. Follow [Saving and Resuming a Task](../../journeys/saving-and-resuming-a-task/guide.md#recover-changes-and-expiry) and [Support, Escalation and Handoffs](../../journeys/support-escalation-and-handoffs/guide.md#provide-an-escalation-path).

### Partial service availability

When only part of a service is unavailable, describe the affected functions and what still works. Make this information available both at service level and where the affected action is attempted. Keep unaffected functions and existing work accessible; do not replace the whole service with an outage page or leave unexplained disabled controls. Offer an alternative for the unavailable task when one exists and explain any consequences, limitations or changes to the person's saved work.

Give an update time or estimated restoration only when supported by service information; distinguish an estimate from a commitment. Make recovery and restoration noticeable without repeatedly interrupting the current task. Preserve the person's context and provide a route to resume the affected work.

### Confirmation pages

A journey confirmation page describes the actual recorded result, not just the fact that a button was activated. Give it a meaningful page title and main heading using normal navigation behaviour. Clearly distinguish submitted, received, accepted, approved and paid when these are different service states. Show any relevant reference, what happens next, who is responsible, deadlines or expected timescales if known, how to find the outcome again and how to get help. Do not require the person to memorise or transcribe a reference number.

When the outcome of a consequential submission is uncertain, say so rather than declaring either success or failure. Retain the request reference if available, provide a way to check the outcome and describe how to get help. Do not automatically repeat a consequential operation or invite a duplicate commitment until its recorded outcome or safe retry is established. Follow [Baskets and Checkout](../../journeys/baskets-and-checkout/guide.md#confirm-or-recover) for purchase-specific obligations and [Showing What Changed Before Confirmation](../../journeys/showing-what-changed-before-confirmation/guide.md#scope) when the decision needs renewed review.

### Keep a submission record

A confirmation screen and a durable submission record are related but not interchangeable. Where a person needs evidence or a future reference, provide a stable way to retrieve a record of the actual submission and outcome. Include the reference, relevant date, material details, status and how to follow up; distinguish the original submitted details from subsequent changes. Make the record readable as accessible HTML, and offer an accessible download or print option where useful. Do not make printing, downloading, or email the only means of reviewing essential information. Explain file type and any access or retention limits.

Protect personal or sensitive details through appropriate authorisation, and avoid including them in unprotected messages or public links. If a record cannot be retrieved, explain the problem and provide an available recovery or support route. Explain expiration where applicable and offer a usable means of keeping necessary information before it expires. Verify the returned record against the actual submission, not a generic success message.

### Refresh feedback

Follow the owning guidance for [Pull to refresh](../../practices/dynamic-content.md#pull-to-refresh). Refreshing a view is a distinct request with feedback; apply the refresh outcome check only where the service offers this interaction.

<span id="reference-implementation"></span>

## Build this pattern

[Build Notifications and Status Messages from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

### Persistent inline feedback

Place the message by the action or content it concerns. State the outcome and, if needed, explain how to continue. For an error tied to a field, associate the message with that field. Keep the draft available for correction. Use an error summary for several errors where it helps people find them. When a submitted form returns an error summary, link each summary item to the affected field and keep its wording consistent with the inline error. See the [error message](https://design-system.service.gov.uk/components/error-message/) and [error summary](https://design-system.service.gov.uk/components/error-summary/) examples.

For a routine update, put an empty, visible `role="status"` container in the document before writing to it. The role provides a polite live region. Update its text when the outcome is known. Keep any recovery link or button nearby in the ordinary tab order. Reserve assertive announcements for genuinely urgent information.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#L60-L63)

Place this fragment in the service’s form. After a successful save, the host writes ‘Your preferences were saved’ into the status region. If saving fails, show the failure and its recovery action instead. See [Dynamic Content](../../practices/dynamic-content.md#announcing-status-updates) for the update technique and [WCAG 2.2 4.1.3 Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) (Level AA) for its scope.

A task that ends a journey may need a [confirmation page](https://design-system.service.gov.uk/patterns/confirmation-pages/) so people can revisit the outcome, reference number and next steps. For a wider notice unrelated to the current task, consider a [notification banner](https://design-system.service.gov.uk/components/notification-banner/).

### Notification centre

Provide a stable, clearly named link, such as ‘Notifications’, to a working page. If you also offer a header panel, keep the page available as the full history and follow [Information Panels](../information-panels/guide.md) for opening, dismissal and focus. Use [Badge](../badge/guide.md) to give any unread count meaning in context.

Use a heading and an ordinary list. State each item’s subject, time and any next action. Show unread status in text or through another cue that remains understandable without colour. Marking an item as read should leave it available in the history. If people can clear items, explain the effect and keep a usable focus position when an item is removed. Make important account or task information discoverable from its relevant page as well.

When new items arrive in the background, keep the person’s current focus and reading position. Announce one useful summary where needed. Avoid announcing the full feed on arrival or repeating the same update through an inline status and the centre. Make the empty state clear and provide a retry when the history cannot load.

### Worked example: a report is ready

1. A report finishes while someone is using another page. Add one unread entry to their notification history. If the count was zero, update the header link to ‘Notifications (1 unread)’. Leave focus and the reading position where they are.
2. If announcing the arrival helps, use an existing polite status region to announce ‘One new notification’. Keep the count in the link and the history in the list. Give the announcement to one region only.
3. When the person follows the Notifications link, load the dedicated page. Show the entry’s subject, time, unread state and a link to the report. If the service requires a decision or follow-up, state what to do and any deadline in the entry.
4. When the person chooses ‘Mark report notification as read’, update the count after the service accepts the change. Retain the entry, its report link and its place in the list. If the button is removed, put focus on the report link in the same entry for an in-place update. Leave a failed change retryable and keep the previous read state and count.

The first fragment belongs in the site header after the report has finished. The second belongs in the centre’s main content. The routes, identifier and time are illustrative. The host service provides the destinations and form handler, and uses the same stored read state to render the count and history. After a form submission without scripts, return to the centre with the updated entry.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#L86-L88)

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Notifications%20and%20Status%20Messages.md#L90-L104)

After the change, show ‘Read’ in the entry and update the header count. When there are no unread notices, the link can read ‘Notifications’. The [notification tray design reference](https://design.visa.com/patterns/notification-tray/) gives examples of counts, timestamps and read actions.

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

| Method and action | Expected result |
| --- | --- |
| <span id="notifications-and-status-messages-01"></span> Trigger a routine action. Wait, then find its feedback visually and with a screen reader. | The result is announced without moving focus and remains readable while relevant. |
| <span id="notifications-and-status-messages-02"></span> Trigger several field errors and a separate failed request. Follow the recovery instructions. | Errors are associated with the relevant fields or task. The feedback identifies what to correct or how to retry, and the draft remains available. |
| <span id="notifications-and-status-messages-03"></span> Receive a background update while working elsewhere. Open Notifications with the keyboard and read the entries. | The update leaves the current task usable. The centre has a clear name and the relevant entry has understandable content and actions. |
| <span id="notifications-and-status-messages-04"></span> Mark an entry as read, clear an entry if supported, then reopen the centre. Test the empty and failed-loading states. | Read state and counts agree. A read entry remains available according to the retention policy. Clearing leaves a logical focus position and failure has a recovery path. |
| <span id="notifications-and-status-messages-05"></span> Test any modal used for urgent feedback. Open it, read its choices and dismiss it with the keyboard. | The modal identifies the decision, keeps the background inactive and can be dismissed. Focus returns to the opener or the next logical place. |
| <span id="notifications-and-status-messages-06"></span> Review any remaining toast while magnified and with a screen reader. Let it disappear. | The same information can still be found. Any action or material condition is available in a persistent place. |
| <span id="notifications-and-status-messages-07"></span> Follow the worked example from a background completion to marking the notice as read. Repeat with scripts blocked and simulate a failed read update separately. | The report adds one unread entry. With scripts blocked, the updated count and entry are available on the next page load. The centre opens from a working link. A successful read update decreases the count without removing the report entry. A failed update leaves the count and read state consistent and gives the person a way to retry. |
| <span id="notifications-and-status-messages-13"></span> Load a page with a notice, change it while using another control, and dismiss it where offered. | The notice is readable without an initial forced alert; the material update is announced once, focus stays in context and essential information can still be found. |
| <span id="notifications-and-status-messages-14"></span> Exercise first-use empty, filtered no results, delayed loading and failed loading separately. | Each state is distinguishable; search controls and appropriate next actions remain available, and failure is not described as no results. |
| <span id="notifications-and-status-messages-15"></span> Interrupt a route with recoverable answers; inspect navigation, title, heading, retry, return and support. | The problem and next step are clear; recovery is safe and retained information is preserved or loss explained. |
| <span id="notifications-and-status-messages-16"></span> Simulate a partial outage; use an unaffected function, attempt the affected function and restore service. | The outage scope and alternatives are clear, unaffected work remains usable and restoration does not disrupt the current task. |
| <span id="notifications-and-status-messages-17"></span> Submit a test request with a known recorded outcome and review the returned page. | The confirmation matches the stored result, identifies any reference and next steps, and offers a way to revisit or follow up. |
| <span id="notifications-and-status-messages-18"></span> Simulate an interrupted response after sending a consequential request; check stored state and recovery. | Uncertainty is explicit; the user has a status or support route, and the operation is not automatically repeated without establishing safety. |
| <span id="notifications-and-status-messages-19"></span> Reopen a retained record, inspect accessible formats where offered, try unauthorised access and simulate retrieval failure or expiry. | The authorised record is accurate and accessible; unauthorised access is prevented, and retention limits and recovery are clear. |

### Refresh feedback checks

Refreshing a view is a distinct request with feedback; apply the refresh outcome check only where the service offers this interaction.

| Method and action | Expected result |
| --- | --- |
| <span id="notifications-and-status-messages-20"></span> Test named non-gesture control, touch gesture where offered, duplicate and delayed responses, changed/unchanged results, outdated data, offline, retry, focus and edits. | Equivalent routes yield the same confirmed result; failed or stale data is identified and the person retains context. |

### Supplied QA scripts

- [Progress Indicator Test Criteria](../../qa/supplied/progress-indicator.md) — Apply only when there is a progress indicator. Use the guide’s live feedback checks for messages.

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)

## Sources

- [Accessible Rich Internet Applications (WAI-ARIA) 1.2, status role](https://www.w3.org/TR/wai-aria-1.2/#status)
- [Understanding status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
- [Deceptive Patterns and Inclusive Experience Evaluation](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation)
- [error message](https://design-system.service.gov.uk/components/error-message/)
- [error summary](https://design-system.service.gov.uk/components/error-summary/)
- [confirmation page](https://design-system.service.gov.uk/patterns/confirmation-pages/)
- [notification banner](https://design-system.service.gov.uk/components/notification-banner/)
- [notification tray design reference](https://design.visa.com/patterns/notification-tray/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
