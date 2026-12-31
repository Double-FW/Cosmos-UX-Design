---
title: "Information Panels"
description: "Let people open and dismiss contextual information, rich previews, requested help and optional feature tours without leaving their task."
---

# Information Panels

## Contents

- [Introduction](#introduction)
  - [Choose the interaction](#choose-the-interaction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Static content presentation](#static-content-presentation)
  - [Requested help (toggletip)](#requested-help-toggletip)
  - [Hover cards and rich previews](#hover-cards-and-rich-previews)
  - [Feature tours and coachmarks](#feature-tours-and-coachmarks)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use a non-modal information panel for short, contextual content people can choose to open, such as delivery details or [sharing tools](../share-tools/guide.md). Keep essential instructions available in the main content. Use [Disclosure](../disclosure/guide.md) when supplementary information can expand in place and focus can stay on its trigger. Use [Modal Dialogs](../modal-dialogs/guide.md) when the underlying page needs to be inactive.

### Choose the interaction

Choose the owning guide by what the person needs to do, not by the shape or position of a panel. Keep these related patterns distinct.

| User task | Owning guidance |
| --- | --- |
| Open one section in place | [Disclosure](../disclosure/guide.md) — leave focus on the trigger. |
| Scan several expandable sections | [Accordion](../accordion/guide.md) — coordinate the sections without hiding essential instructions. |
| Switch among related views in the same context | [Tabs](../tabs/guide.md) — tabs select panels; use ordinary navigation links for destinations. |
| Continue reading shortened content | [Expandable Content Previews](../expandable-content-previews/guide.md) — preserve reading continuity. |
| Read a brief non-interactive hint | [Tooltips](../tooltips/guide.md) — never put interactive content or essential instructions in a tooltip. |
| Open supplementary content near its trigger | [Information panel or popover](#native-popover-api-for-overlay-panels) — keep the main task available. |
| Request brief help through an explicit control | [Toggletip](#requested-help-toggletip) — no hover-only route. |
| Preview richer information in context | [Hover card](#hover-cards-and-rich-previews) — persistent preview and explicit activation. |
| Work with an edge panel or sheet | [Drawer](../drawer/guide.md) — choose the modal or non-modal contract, not by its position. |
| Address a separate dialog task | [Dialogs](../modal-dialogs/guide.md) — choose modal only when the background must be inactive; otherwise use a [non-modal dialog](../modal-dialogs/guide.md#non-modal-dialogs). |
| Learn an optional feature or workflow | [Feature tour or coachmark](#feature-tours-and-coachmarks) — allow skipping and revisiting. |

<span id="recommended-markup"></span>

## Markup

Use native buttons for the opener and Close action. Name the panel where that helps orientation.

### Native Popover API for overlay panels

For a web panel that needs to appear above other page content, consider the native [Popover API](https://html.spec.whatwg.org/multipage/popover.html). Use `popover="auto"` only when closing other auto popovers, light dismissal (clicking outside) and close requests are suitable; `popover="manual"` requires the interface to manage dismissal explicitly. Keep a visible Close control when people need a clear exit. The API manages popover visibility and top-layer presentation, but it does not make a panel modal or supply its accessible name, content semantics or all focus behaviour. Choose those from the interaction: simple content may leave focus on its trigger, while interactive content must remain reachable and operable. Keep the popover near its trigger in DOM order and verify the supported browser and assistive technology combinations.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

Give the trigger a label that identifies the information, such as ‘Delivery details’. Give the panel a visible title and a Close button with an accessible name. Place the panel after its trigger in source order. It can contain ordinary text, images, links and controls.

Place the panel near its trigger and keep it within the visible area. Align it towards the available space if the trigger is near an edge. If an overlay would clip or obscure content at narrow widths or high zoom, show the panel in flow. Check that neighbouring content cannot cover its controls. A pointer arrow can reinforce the association. Keep the association understandable if the arrow is absent, and check the panel boundary and focus indicator in forced colours.

<span id="recommended-behaviour"></span>

## Behaviour

For the explicit interactive-panel variant, on opening reveal the panel, update the expanded state and move focus to its Close button. For simple requested help or an automatically displayed preview, use the variant-specific focus rules below. Keep the rest of the page available. Let people navigate the panel’s contents with the usual keyboard commands and Tab onward to the next destination.

Close the panel when the user activates Close, presses Escape inside it or activates the opener again. Return focus to the opener if closing would hide the focused element. When someone tabs out or clicks another control, let them keep their new focus. If a click outside dismisses the panel and leaves no usable focus target, return focus to the opener.

### Requested help (toggletip)

Use a named button to open a short explanation on request with keyboard, pointer or touch. The button name identifies the subject, for example ‘Help with delivery options’, without depending on the panel being open. Expose the expanded state for a custom disclosure; for a native popover verify that the equivalent relationship and state are exposed. Keep the information adjacent in reading order. For short non-interactive help, focus can stay on the opener; for interactive details use the explicit interactive-panel focus contract. Allow the same button or a visible Close control to dismiss; Escape must work if the panel overlays or obscures the page. Do not put essential instructions behind the control or announce the same message repeatedly through both a live region and focus. A toggletip differs from a tooltip because the person explicitly requests and can dismiss the help.

### Hover cards and rich previews

A hover card previews related content, such as details about a person or item, while the person remains in their current context. Do not put an interactive preview in `role="tooltip"`. Keep the source link's ordinary navigation action intact and offer a distinct, named Preview or Details button that works with keyboard, touch and pointer. The source and Preview button retain their names when the card is closed. If the preview contains controls, keep them in the panel's reading and keyboard order and provide a visible Close control. Do not require hovering, a long press or intercepting the first tap of a navigation link to access the preview.

An optional hover or focus preview must not move focus or perform an action on appearance. Keep it visible while the pointer is over either trigger or card, or focus remains in the trigger/card group. Allow moving onto the card across the gap without losing it. Escape dismisses the preview without changing focus unless dismissal hides the focused element; in that case return to its opener. After dismissal do not reopen until the opening condition changes or the person explicitly requests it. Never time out a preview while someone is reading or interacting with it. On explicit opening use the appropriate panel focus contract; keep it open while it is being used. Allow onward navigation and close or retain according to the documented variant policy.

If the preview cannot fit without obscuring the current focused control, reflow it in the page or use the explicit information panel route. Keep meaningful equivalent content available when hover or enhancement is unavailable. Check the [tooltip hover and focus guidance](../tooltips/guide.md#behaviour) for shared persistence principles, not tooltip semantics.

### Feature tours and coachmarks

A coachmark introduces one feature; an optional tour sequences several such explanations. Use the in-place or non-modal information-panel contract when people need to operate the feature being described. Do not make the background inactive while asking people to interact with it. A modal introduction is only suitable when a separate focused decision is genuinely needed, with the [modal dialog contract](../modal-dialogs/guide.md). Do not present an obligatory tour as consent, permission or a prerequisite to routine use.

Offer a clear start or dismissible invitation. Keep ordinary help and the actual controls discoverable independently, including when enhancement fails. Name the current feature and explain what to do in text, not only with a highlight, arrow, colour or animation. Give sequenced tours a truthful step label (for example ‘Step 2 of 4’), visible Next, Back where applicable, Skip or Close, and Finish at the end. Let the person advance; do not auto-advance, time out or require a gesture. Keep the step heading, instruction and actions in a predictable reading order. Where activating a step removes the current control, move focus to the next useful heading or control and expose the new step once, without duplicate announcements.

Position the coachmark so it does not cover the target or another focusable control, and reflow on small screens. When the target is unavailable, hidden or no longer exists, offer a meaningful explanation, an equivalent route or skip the step with the person's knowledge. Do not strand focus or silently change the underlying task. Preserve any work and preferences if the person dismisses the tour. Return to the opener or a logical task control only when dismissal would remove the focused content; otherwise preserve their current focus. Exiting the tour does not mean the person has completed or understood it. Offer a discoverable way to reopen the help or restart the tour.

### Static content presentation

Follow the owning guidance for [Separators](../../practices/layout.md#separators), [Code examples](../../practices/typography.md#code-examples), [Quotes and callout text](../../practices/making-important-information-stand-out.md#quotes-and-callout-text). These practice checks cover static content, including when displayed inside a panel. A separator, quotation, callout or code example does not itself require an opener, dismissal, dialog role or focus movement. Only apply overlay checks to an actual overlay.

<span id="reference-implementation"></span>

## Build this pattern

[Build Information Panels from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

Build on [custom disclosure behaviour](../disclosure/guide.md#custom-html). Use a native button with `aria-controls` referencing the panel and update `aria-expanded` with its visibility. A named group can expose the panel title when people enter it. Keep its descendants as ordinary links, buttons and other controls.

This standalone example shows an in-flow panel so it works without positioning code. The information is readable at first. The script connects the actions before it hides the panel and reveals its trigger. Replace the sample link with the relevant service route.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Information%20Panels.md#L54-L111)

If you position the panel as an overlay, set a maximum width that accounts for page padding. Recheck the position after zoom or resize. If you add an arrow, make it decorative and test the appearance with forced colours. Avoid relying on a solid background or shadow alone to show the boundary.

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

Run these checks in the supported browsers and screen readers. Include a focusable element after the panel to verify onward navigation.

| Method and action | Expected result |
| --- | --- |
| <span id="information-panels-01"></span> Start with the enhanced panel closed. Tab to the trigger, listen to its name and state, then open with Enter and Space in separate runs. | The trigger is named and collapsed initially. Opening exposes its expanded state, moves focus to Close and makes the group name and content available. |
| <span id="information-panels-02"></span> Close with the Close button, Escape and the opener in separate runs. | The panel is hidden, its contents leave tab and reading order, and focus is on the opener. |
| <span id="information-panels-03"></span> Open the panel, Tab past its last control, then repeat by clicking an unrelated control. Also try clicking outside on plain content. | Focus can leave the panel and the page remains operable. Dismissal preserves a new focus destination or restores focus to the opener if the click leaves no usable target. |
| <span id="information-panels-04"></span> If the panel overlays the page, test near both viewport edges. Increase text size, then narrow the viewport separately. Repeat in forced colours. | The panel and all controls remain visible and usable. The title, boundary and focus indication remain clear. |
| <span id="information-panels-05"></span> If implemented with the native Popover API, test its configured Escape and outside-click behaviour with keyboard, pointer and touch. | It dismisses only in the intended cases; focus remains usable, and dismissal does not interrupt or lose the user's task. |
| <span id="information-panels-06"></span> Block scripts and reload. | The supplementary content or its working destination is available, and enhancement controls do not appear in an unusable state. |
| <span id="information-panels-08"></span> With focus elsewhere, hover a preview trigger, move onto the card, pause, then press Escape. Repeat by moving focus within the trigger/card group. | Preview appearance does not move focus; it persists during reading and interaction, dismisses without trapping focus and does not reopen until a changed condition or explicit activation. |
| <span id="information-panels-09"></span> Use the named Preview button by keyboard and touch; operate preview controls and dismiss, then use the source link separately. Test narrow layout and scripts blocked. | Preview does not depend on hover or interfere with the source action; controls are reachable, focus returns only when needed, and the equivalent baseline remains available. |
| <span id="information-panels-10"></span> Open brief help through its named button using keyboard and touch; read its text and dismiss with the button or documented Escape/Close route. | Help opens deliberately, state matches visibility, focus and reading order remain usable and essential help is not concealed. |
| <span id="information-panels-11"></span> Start a multi-step tour, operate the target where applicable, move Next and Back, then skip or close and reopen from help. | Each step identifies its feature and position, controls are reachable, progression is user-directed, ordinary task access and entered values survive and dismissal is not recorded as completion. |
| <span id="information-panels-12"></span> Trigger a coachmark when the referenced feature disappears or cannot fit. Test narrow viewport, zoom and reduced motion with a focused task control. | The target and focused control remain usable or an explicit alternate route is provided; no automatic advancement, lost focus or trapped interaction occurs. |

### Static content presentation checks

These practice checks cover static content, including when displayed inside a panel. A separator, quotation, callout or code example does not itself require an opener, dismissal, dialog role or focus movement. Only apply overlay checks to an actual overlay.

| Method and action | Expected result |
| --- | --- |
| <span id="information-panels-13"></span> Test distinct decorative, thematic and interactive fixtures; inspect reading order, semantic grouping, focus, CSS-disabled content, forced colours, text resize and applicable splitter checks. | Meaningful boundaries survive presentation changes; only genuinely interactive dividers are operable controls. |
| <span id="information-panels-14"></span> Use a harmless synthetic indented snippet with special characters and long lines; check semantics, reading order, contrast, reflow, scroll, wrap, selection and actual clipboard content if offered. | The person can read and reuse the exact source, distinguish output and avoid unintended execution. |
| <span id="information-panels-15"></span> Test quote and source semantics, visible attribution, callout label, reading order, relevant action, forced colours, zoom, user styles and comprehension. | The person distinguishes quoted material from the service instruction and identifies the relevant action. |

### Supplied QA scripts

- [Modal Dialog Test Criteria](../../qa/supplied/modal-dialog.md) — Apply only when the panel is implemented as a modal dialog.

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](../../qa/w3c-act/6cfa84.md)

## Sources

- [HTML Standard: popover attribute and light dismissal](https://html.spec.whatwg.org/multipage/popover.html)
- [Use high contrast mode in Windows](https://support.microsoft.com/en-gb/help/13862/windows-use-high-contrast-mode)
- [ARIA Authoring Practices: Menu button](https://www.w3.org/TR/wai-aria-practices-1.1/#menubutton)
- [ARIA Authoring Practices: Dialog](https://www.w3.org/TR/wai-aria-practices-1.1/#dialog_modal)
- [Translation of accessible labels](http://www.heydonworks.com/article/aria-label-is-a-xenophobe)
- [CSS feature queries with @supports](https://developer.mozilla.org/en-US/docs/Web/CSS/@supports)
- [CSS Triangle](https://css-tricks.com/snippets/css/css-triangle/)
- [WCAG2.1 2.1.2: Keyboard Trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)
- [Offer choice](https://inclusivedesignprinciples.org/#offer-choice)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](https://www.w3.org/WAI/standards-guidelines/act/rules/6cfa84/proposed/)
