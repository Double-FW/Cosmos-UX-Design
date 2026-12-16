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
