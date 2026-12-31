---
title: Dynamic Content
description: Modify web page content dynamically.
---

# Dynamic Content

Dynamic content appears or is updated due to user interaction, timing, or in response to other parameters. Here are some examples of dynamic content:

- An error message is added to a web form when the user tries to submit the form with invalid input
- A counter increments in a sidebar as an indication that a new message was received
- A progress bar shows that a process is ongoing when a user submits a request

Dynamic content must be able to be perceived and operated upon by all users, including those who rely on assistive technologies. Use [ARIA and Screen Reader Usability](aria-and-screen-reader-usability.md) to decide whether a semantic state or announcement is needed, and [Visually Hidden Content](visually-hidden-content.md) when content changes visibility or focus availability.

## Contents

- [Accessibility notes for the designer](#accessibility-notes-for-the-designer)
  - [Maintaining focus](#maintaining-focus)
  - [Status messages](#status-messages)
  - [Pull to refresh](#pull-to-refresh)
- [Accessibility notes for the developer](#accessibility-notes-for-the-developer)
  - [Announcing status updates](#announcing-status-updates)
- [Accessibility notes for the tester](#accessibility-notes-for-the-tester)
- [Sources](#sources)

## Accessibility notes for the designer

### Changing context (versus changing content)

Considering the type of change is important when deciding how to present that change to the user. While a short status message appearing in a web component may be considered a change to the _content_ of the page, more disruptive kinds of changes are considered a change in _context_.

If the user could consider themselves somewhere new, that would be perceived as a change in context; if they could consider that something was added to where they already were, that would be perceived as a change in content.

Examples of a change of context include:

- Opening a new window or navigating to a new page
- Opening a dialog that can receive user input
- Programmatically moving focus to a different part of the page
- Changing the current page to appear as if the user had navigated to a new page
- Making changes to the layout and content of a page that could cause a user to become lost

Changes in context necessitate moving focus away from the user's work. When changing content, you should ensure that [focus](focus.md) does not shift. Ensure that the newly added content can be found by employing screen reader announcements or by inserting the content so that it will be encountered in the natural reading order of the page.

### Keeping order

One way to help users of assistive technology keep oriented as content changes is to be mindful of the reading order of that content.

For assistive technology such as screen readers, the reading order of content is based on its order in the webpage source HTML. This is also true for the tab order,  (although this can be manipulated by using the `tabindex` attribute). Maintaining this order will help users understand where they are in the context of the rest of the page, web form, or content section. 

For example, an error message added at the top of a web form may not be noticed by a user trying to fix input at the bottom. Adding new content near to and after the point of focus the user is at will make it easier for assistive technology users to find it.

### Maintaining focus

Changes in context, except when reloading the page, require that focus be moved to a new appropriate element in that context. The focus should not become hidden, trapped, or reset at the webpage's beginning. It should be possible for a screen reader to detect and announce the title, heading, or an accessible label to explain that new context.

If focus is moved to a notification dialog, ensure it returns to the same element that had focus once that dialog is closed.

Changes in context that require moving focus should not be initiated as a user interacts with a form (unless they have submitted that form). For example, changing the page or opening a new window in response to a user changing a checkbox could confuse or disorient the user unless the user is informed of that change. 

### Notifications

Use [Notifications and Status Messages](../patterns/notifications-and-status-messages/guide.md) to choose between inline feedback, a notification centre and a modal dialog.

### Status messages

A status message describes a result, a waiting state or another change without taking focus. Make the update available to assistive technology.  Keep important messages near the task so people can find them again. Put associated actions next to the message in the normal reading and focus order.

People read at different speeds and may need time to locate an update.  Keep the information available after any temporary presentation ends. See [why to avoid toasts](../patterns/notifications-and-status-messages/guide.md#why-avoid-toasts).

### Pull to refresh

Use pull to refresh to request an updated version of a collection or view, not to load the next page, reset the task, resubmit a transaction, or commit changes. Provide a visible named Refresh or Update action that can be operated by keyboard, screen reader and single click or tap independently of the gesture. Where the platform supports a gesture, respect ordinary scrolling, text selection and assistive technology gestures; do not require pulling a precise distance or intercept a system navigation gesture. Use optional motion only, and make the request state perceivable without relying on animation. The [Android swipe-to-refresh guidance](https://developer.android.com/develop/ui/views/touch-and-input/swipe/add-swipe-interface) is a platform example, not a replacement for a discoverable equivalent control.

Show which view or data will update and retain compatible filters, sort, current selection, eligible draft and reading position. If an update would invalidate a selection or overwrite an edit, retain the proposed work and offer a clear review or reconciliation route; do not silently discard it. Use one deliberate request, distinguish refreshing from completion and avoid competing requests that can replace a newer result with an older response. Keep last accepted data available with a truthful stale or failed indication where appropriate; distinguish no new items from failure and an empty result from unavailable data. A timestamp must identify the last confirmed update rather than merely when a request began. Use concise persistent feedback and a suitable status announcement; avoid re-announcing the whole collection. If new content arrives above the person, keep the reading and focus anchor rather than jumping to the top; if the current item is removed, give a logical surviving location and communicate the change. Provide retry and a usable baseline, and do not claim data was refreshed if the service did not verify it. Test gesture and button separately, repeated requests, slow or out-of-order responses, changed and unchanged data, offline and recovery, zoom and assistive technology.

Use [NOTIFICATIONS-AND-STATUS-MESSAGES-20](../patterns/notifications-and-status-messages/guide.md#notifications-and-status-messages-20) for the refresh outcome check.

## Accessibility notes for the developer

### Before you start

As part of the requirement for a designed, accessible experience, you should confirm the UX&D documentation for a dynamic content has defined:

- How changes to content will be presented visually (including to users of screen magnifiers).
- How assistive technology will perceive the changes to content.
- If the new content includes elements that the user may interact with, how will keyboard-only users access the content, and how will they ignore or return to their original focus after accessing it?

### Announcing status updates

Content that is presented to users visually must also be available to assistive technologies. The following example uses the `role="status"` attribute to create a "live region",  which allows screen readers to announce changes to the content of the element.

```html
<div role="status">
  Your document was saved.
</div>
```

```html
<div role="alert">
  Your document could not be saved.
</div>
```

```html
<div aria-live="polite">
  A document was shared with you.
</div>
```

The `status` role is appropriate for messages that present informative updates, but you can also use the `alert` role. The `alert` role is more assertive, meaning it will interrupt any other announcements that a screen reader might make. You should decide which role is more appropriate for your content. Avoid spamming the user with too many assertive announcements.

```html
<button id="save-settings" type="button">Save settings</button>
<p id="save-status" role="status"></p>

<script>
  const saveStatus = document.getElementById('save-status');

  document.getElementById('save-settings').addEventListener('click', () => {
    saveStatus.textContent = 'Settings saved.';
  });
</script>
```

Keep the live region in the document before updating its message. In a real form, update it after the save succeeds. Keep essential messages available and test what happens if a user repeats an action or receives several updates.

### Dialog

Use a dialog when a user needs to interact with a new context. Use the [modal dialog guide](../patterns/modal-dialogs/guide.md) when the underlying page must be inactive. A non-modal dialog opened with `show()` leaves the underlying page available and needs an intentional keyboard route into and out of the dialog. For ordinary secondary actions or information that can remain next in the page’s reading order, consider disclosure.

### Disclosure

Use the [disclosure implementation](../patterns/disclosure/guide.md#implementation) when a control expands content in place. Keep focus on the control when toggling, and keep the expanded state and panel visibility in sync. Follow the [accordion](../patterns/accordion/guide.md) or [mega menu](../patterns/mega-menu/guide.md) guide for grouped or navigation-specific behaviour.

## Accessibility notes for the tester

- **Status changes:** Check that visible status messages are announced without moving keyboard focus. Test successive updates and check that essential messages remain available long enough to act on.
- **Dialogs and disclosures:** Use the [modal dialog checkpoints](../patterns/modal-dialogs/guide.md#checkpoints-for-modal-dialogs) or [disclosure checkpoints](../patterns/disclosure/guide.md#checkpoints-for-the-tester) as applicable.
- **Animations and transitions:** Check that users can still operate the content with animation disabled. Use the [motion and animation checks](motion-and-animation.md#checkpoints-for-the-tester).

### Implementation notes

Elements with the `role="status"` attribute and value have an implicit `aria-live="polite"` attribute and value and an implicit `aria-atomic` value of `true`.

### Supplied QA scripts

- [Progress Indicator Test Criteria](../qa/supplied/progress-indicator.md) — Apply only when updates include a progress indicator.

Read the [applicability and review notes](../qa/Review.md) before using these scripts for release decisions.

## Sources

- [Android Developers: Swipe to refresh](https://developer.android.com/develop/ui/views/touch-and-input/swipe/add-swipe-interface) (platform example)

- [WCAG 2.1 SC 2.4.3: Focus Order (Level A)](https://www.w3.org/WAI/WCAG21/Understanding/focus-order)
- [WCAG 2.1 SC 4.1.3: Status Messages (Level AA)](https://www.w3.org/WAI/WCAG21/Understanding/status-messages.html)
- [WCAG 2.1 SC 3.2.2: On Input (Level A)](https://www.w3.org/WAI/WCAG21/Understanding/on-input)
- [WCAG 2.1 SC 1.3.2: Meaningful Sequence (Level A)](https://www.w3.org/WAI/WCAG21/Understanding/meaningful-sequence.html)
- [How many words do we read per minute? A review and meta-analysis of reading rate](https://doi.org/10.1016/j.jml.2019.104047), Journal of Memory and Language, Volume 109, December 2019, 104047.
