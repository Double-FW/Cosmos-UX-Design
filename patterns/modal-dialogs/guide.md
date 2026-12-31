---
title: "Modal Dialogs"
description: "A guide to making accessible modal and non-modal dialogs, including focus, background access and return."
---

# Modal Dialogs

This package also covers the explicitly non-modal dialog variant.

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Non-modal dialogs](#non-modal-dialogs)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

<span id="modal-dialog"></span>

Use a modal dialog when the user needs to address a specific task or message before returning to the page. Prefer inline content or a dedicated page when people can continue their work without interruption. Avoid opening a modal automatically unless the interruption is necessary. For a non-modal contextual panel, see [Information Panels](../information-panels/guide.md); for supplementary content revealed in place, see [Disclosure](../disclosure/guide.md).

<span id="recommended-markup"></span>

## Markup

### Roles and accessible names

- Use native `<dialog>` with `showModal()` for ordinary modal dialogs.
- Reserve `alertdialog` for a brief, urgent message that requires a response. Give it an accessible name and associate the message with `aria-describedby`.
- Give every dialog an accessible name. Use `aria-labelledby` to reference the visible title. For longer or structured content, let users read it in context rather than announcing all of it as a description.
- Use `show()` only for an explicitly non-modal dialog. The rest of the page remains available while it is open.

### Custom modal dialogs

Use the [W3C ARIA Authoring Practices Guide for modal dialogs](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) if the native element cannot meet the supported environment or interaction requirements. A custom modal needs an appropriate role, an accessible name and `aria-modal="true"`. Implement initial focus, background inactivity, keyboard containment, dismissal and focus return. Markup alone cannot make the background inactive. Check both keyboard navigation and screen reader browse mode.

<span id="recommended-layout"></span>

## Layout

Keep the dialog title and dismissal controls easy to find. Let content reflow and check that fixed actions leave focused controls visible.

<span id="recommended-behaviour"></span>

## Behaviour

### Managing focus

For shared focus indication and keyboard-order guidance, see [Focus](../../practices/focus.md) and [Keyboard Navigation](../../practices/keyboard-navigation.md).

- Choose an initial focus target deliberately. For a short message this may be its close button. For long or structured content, consider a heading with `tabindex="-1"` and focus it when the modal opens. For a hard-to-reverse action, consider focusing the safer choice.
- The browser restores focus when the native modal closes if the previous focus target is still available. If the opener was removed or the action starts a new step in the journey, move focus to the next logical control or heading.
- Keep focus within the current modal when tabbing through page content. Reaching browser controls can be acceptable if users can return and the underlying page remains unavailable.

### Dismissal

Provide a visible, keyboard-operable close or cancel control. Usually allow Escape as a close request; backdrop dismissal is optional. For native `<dialog>`, the `closedby` attribute controls automatic dismissal: `closedby="closerequest"` allows close requests such as Escape; `closedby="any"` also allows light dismissal when the person clicks or taps outside; `closedby="none"` disables automatic closure from user actions, including Escape. The default is automatic behaviour based on whether the dialog is modal. Choose the least surprising behaviour for the task, and do not make outside dismissal the only way to close. If you choose `none`, retain a clear close or cancel control and provide a task-specific reason for suppressing Escape. If a step needs an explicit response, provide a clear keyboard-operable way to decline or cancel. Avoid automatic timeout dismissal. Use `method="dialog"` for controls that close a dialog without submitting data to a server, or call `close()` when the action has completed.

Prefer one modal at a time. If dialogs are opened in sequence, test focus at each transition and on return to the page. If a workflow genuinely needs stacked dialogs, test that only the active dialog can be used and that focus returns to the appropriate layer. For the wider task flow around declining, cancelling or leaving, see [Refusal, Cancellation and Exit](../../journeys/refusal-cancellation-and-exit/guide.md).

### Interrupting a task

Use an action dialog when someone needs to make a decision before continuing their task. Use a button for a choice that performs an action, such as cancelling and closing the dialog. Use a link for a choice whose purpose is navigation, such as opening a sign-in page.

Use a heading that identifies the decision and label each action with its consequence. Preserve access to the underlying task after cancellation. Keep the boundary of the dialog and its controls visible in forced colours.

### Non-modal dialogs

Choose a non-modal dialog for a distinct secondary interaction that needs a named, dialog-like surface while the person can continue using the underlying page, for example a small find or editing tool. If the content can simply expand in place or belongs to a nearby trigger, prefer [Disclosure](../disclosure/guide.md), [Information Panels](../information-panels/guide.md) or a [non-modal drawer](../drawer/guide.md#non-modal-drawer). A dialog is not defined by its appearance or positioning.

Use native `<dialog>` with `show()`, not `showModal()`, for the web non-modal variant; if a custom component is needed, expose `role="dialog"` and an accessible name from a visible heading. Do not set `aria-modal="true"`, inert the main page or trap focus. Keep the rest of the page available by keyboard, pointer and screen reader. If the surface overlaps active page controls, keep them visible and operable on focus, or change the layout to a non-overlapping presentation. Prefer a predictable position in reading order. Give the user a discoverable way to navigate to the dialog and back to the main task if the normal reading and tab order is not sufficient.

When deliberately opened, place focus at a useful heading or first relevant control inside the named dialog, taking the task into account. Provide an operable visible Close or Cancel control and a documented keyboard dismissal route such as Escape when focus is inside. Do not rely on outside-click dismissal or a gesture. Do not intercept Escape belonging to an inner control, or close other surfaces unexpectedly. If dismissal hides the focused element, return to the opener or another logical target; if focus is already on a usable page control, leave it there. Do not conflate dismissal with applying edits; keep recoverable work and make save/discard consequences clear. If scripts fail, retain an inline route or a working destination. Verify actual role, name, page access, state and focus with the intended browser and assistive technology.

<span id="reference-implementation"></span>

## Build this pattern

[Build Modal Dialogs from the prompt and acceptance scenarios](build.md).


### Working with the native dialog HTML element

The example is self-contained. The fallback link gives users an inline route to the same information when scripts or the native modal API are unavailable. In a real service, point the fallback at the information or task the user needs.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Modal%20Dialogs.md#L69-L117)

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

### Checkpoints for modal dialogs

1. <span id="modal-dialogs-01"></span> Before opening, the dialog is hidden visually and from assistive technology.
2. <span id="modal-dialogs-02"></span> The trigger has a clear name and works with the keyboard. When the dialog opens, focus moves to a useful element inside it, and the screen reader announces its role and name.
3. <span id="modal-dialogs-03"></span> Tab and Shift+Tab can reach all relevant modal controls without moving focus onto the underlying page. The underlying page is unavailable to pointer interaction and screen reader browsing.
4. <span id="modal-dialogs-04"></span> A visible backdrop or equivalent treatment indicates that the underlying page is inactive. Check that page scrolling does not interfere with reading or operating the modal.
5. <span id="modal-dialogs-05"></span> The content and controls remain usable when text is resized and at narrow widths. Use the [resize and reflow checks](../../practices/typography.md#responsiveness).
6. <span id="modal-dialogs-06"></span> The visible close or cancel control closes the modal. Verify Escape and outside-click behaviour against the native `closedby` value (or the custom implementation's equivalent); an interaction inside the dialog must not trigger light dismissal.
7. <span id="modal-dialogs-07"></span> After closing, the underlying page is usable again and focus returns to the trigger or the next logical location.
8. <span id="modal-dialogs-08"></span> With the enhancement script blocked, verify that the user can reach any essential information or action by the documented fallback.

## Interrupting a task

Use an action dialog when continuing the current task depends on a decision. Use a button for an action that changes the current page and a link for a choice that takes the user to another page. For example, a sign-in link can lead to authentication while a Cancel button closes the dialog and returns the user to the original task.

Use a heading that identifies the decision and label each action with its consequence. Preserve access to the underlying task after cancellation. Keep the boundary of the dialog and its controls visible in forced colours.

### Checkpoints for the tester

1. <span id="modal-dialogs-09"></span> Open the dialog from a control midway through a page.
2. <span id="modal-dialogs-10"></span> Check initial focus, read the heading and choices, cancel, and resume at the trigger.
3. <span id="modal-dialogs-11"></span> If a choice leads to another page, check that it is a link and opens the intended destination. If a choice performs an action, check that it is a button and that the expected action completes.

### Checkpoints for non-modal dialogs

- <span id="modal-dialogs-12"></span> Open a named non-modal dialog; inspect role and name, initial focus, Tab and Shift+Tab between dialog and page, screen reader browsing and pointer use of the page. Test narrow layout and zoom. The dialog is identifiable, focus is useful and not contained, page remains operable and focus is not obscured.
- <span id="modal-dialogs-13"></span> Close using the visible control and documented Escape route with focus inside; repeat after moving focus to a page control. Test unsaved input and unavailable enhancement. Closing restores focus only if needed, does not silently apply or discard entered information and leaves a usable baseline route.

### Supplied QA scripts

- [Modal Dialog Test Criteria](../../qa/supplied/modal-dialog.md) — Apply only to actual modal variants. Run the multiple-dialog case only for an existing multi-dialog workflow. Prefer one modal at a time and test the actual return-focus path.

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](../../qa/w3c-act/6cfa84.md)

<span id="related-references"></span>

## Sources

- [HTML Standard: dialog element and `closedby`](https://html.spec.whatwg.org/multipage/interactive-elements.html#the-dialog-element)
- [Use high contrast mode in Windows](https://support.microsoft.com/en-gb/help/13862/windows-use-high-contrast-mode)
- [Modal window (Wikipedia)](https://en.wikipedia.org/wiki/Modal_window)
- [Visually hidden text example](https://gist.github.com/Heydon/c8d46c0dd18ce96b5833b3b564e9f472)
- [Notifications (Inclusive Components blog)](https://inclusive-components.design/notifications/)
- [The current state of modal dialog accessibility](https://developer.paciellogroup.com/blog/2018/06/the-current-state-of-modal-dialog-accessibility/)
- [W3C APG: Modal Dialog Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](https://www.w3.org/WAI/standards-guidelines/act/rules/6cfa84/proposed/)
