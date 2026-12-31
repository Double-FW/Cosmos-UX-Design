---
title: "Drawer"
description: "Help people use a panel at the edge of a page while keeping or pausing access to the main task."
---

# Drawer

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Layout variants](#layout-variants)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use a drawer to give people room for a short related task or supporting content at the edge of the page. Choose whether people need to use the page while the drawer is open before deciding where to place the panel or how it appears.

| When to use it | Pattern |
| --- | --- |
| People need the page and panel together, for example to compare a list with details. | Use a non-modal drawer in the page layout. Place it alongside the page content or let it stack when space is limited. |
| People need to finish or dismiss a short, focused step before returning to the page. | Use a modal drawer. Follow [Modal Dialogs](../modal-dialogs/guide.md) and position the dialog at the edge. |
| People need only a short explanation near a control. | Use [Disclosure](../disclosure/guide.md) or [Information Panels](../information-panels/guide.md). |
| The task needs a shareable destination, several steps or substantial reading. | Prefer a dedicated page with an ordinary link. |

Use the owning guide for the drawer’s content. For example, follow [Global Navigation](../global-navigation/guide.md#more-destinations) for navigation links, [Filter and Sort](../filter-and-sort/guide.md) for applying filters and [Notifications and Status Messages](../notifications-and-status-messages/guide.md#notification-centre) for reviewable notifications.

<span id="recommended-markup"></span>

## Markup

Use a disclosure for an in-flow drawer and a named dialog for a modal drawer.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

Give the opener and the drawer a task-specific label or heading, such as ‘Filters’ or ‘Delivery details’. Put the visible title before the content. Provide a visible way to close the drawer. Keep any Apply, Save or Cancel action clearly named and explain the result where it matters.

Keep the title, controls and current focus visible at narrow widths and high zoom. If the drawer has its own scroll area, make the beginning, end and actions reachable with the keyboard. Check that fixed or sticky headers and footers leave focused controls visible. WCAG 2.2 [2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum) (Level AA) requires that author-created content does not entirely hide a component when it receives keyboard focus. Aim to keep the whole focused control visible.

Do not rely on a shadow or background colour alone to show the drawer’s boundary. Check the boundary, labels and focus indicator in [forced colours](../../practices/colour-contrast-and-meaning.md#focus-and-icons-in-forced-colours). Use logical positioning so the layout works in right-to-left languages. Keep all content available when text grows and check [reflow](../../practices/typography.md#responsiveness) separately.

<span id="recommended-behaviour"></span>

## Behaviour

### Non-modal drawer

Use a disclosure control to reveal the panel. For a custom button, expose its expanded state and put its controlled content in a predictable reading and tab order. When closed, hide the panel and remove its controls from the tab order and accessibility tree. For an ordinary in-flow drawer, leave focus on the trigger when it opens and let people navigate into the panel in sequence.

Keep the rest of the page available by keyboard, pointer and screen reader. Let focus leave the panel freely and keep it open while people refer to the page. Prefer placing the panel in flow so it cannot cover controls that remain operable. If an open drawer overlaps the page, check that people can see and operate focusable controls behind or beside it. Change the layout if the overlay obscures them.

If closing would hide the focused element, return focus to the opener or another logical control. If focus has already moved to a usable element outside the drawer, leave it there.

### Modal drawer

Use a named modal dialog and make the underlying page inactive. Reveal the drawer and move focus to a useful starting point inside it. Choose a close control for simple content or the heading or first relevant control for structured content. Keep page focus inside until the drawer is dismissed. Close with a visible control and Escape, and return focus to the opener or the next logical place when the opener is gone or the task changes. Follow [Modal Dialogs](../modal-dialogs/guide.md) for the implementation and focus rules.

Avoid opening a second modal from inside the drawer. Keep decisions in the current drawer or move longer tasks to a dedicated page. Keep dismissal distinct from applying changes. Give people a predictable way to retain or discard edits and avoid losing work on accidental dismissal. See [Refusal, Cancellation and Exit](../../journeys/refusal-cancellation-and-exit/guide.md) and the [Double-FW deceptive patterns catalogue](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation) for evaluating whether journeys make it difficult to leave or refuse.

### Resizing, motion and fallback

Prefer keeping the same interaction at different widths. A non-modal drawer can move below the related content. If the product deliberately changes to a modal at a breakpoint, switch the role, page availability and focus behaviour together. Preserve the drawer’s state and any entered information. Keep the current focus target if it remains available in the new layout. If a transition makes a focused element inactive, move focus to a usable target before interaction continues.

Make opening and closing work without a swipe, drag, hover or click on the backdrop. Treat sliding as optional motion. Use [reduced motion preferences](../../practices/motion-and-animation.md#reduced-motion-preferences) and keep focus visible during any transition. If scripts or enhancement are unavailable, keep the task reachable through visible content, a native disclosure or a working link. See [Progressive Enhancement](../../practices/progressive-enhancement.md).

### Layout variants

Follow the owning guidance for [Layout panels and split views](../../practices/layout.md#layout-panels-and-split-views), [Scroll regions](../../practices/layout.md#scroll-regions), [Sticky content](../../practices/layout.md#sticky-content). Apply these practice checks to fixed or adjustable multi-panel layouts, scrolling and sticky content whether or not a drawer opens. Only run drawer-specific opening, dismissal and modal checks for an actual drawer.

<span id="reference-implementation"></span>

## Build this pattern

[Build Drawer from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

### Non-modal example

This standalone example uses a native disclosure. At wider widths it sits beside the order summary. At narrow widths it falls below the summary. The summary control remains available and also closes the drawer. Native disclosure needs no script and keeps focus on its summary when toggled.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Drawer.md#L77-L110)

### Modal implementation

Start from the [native dialog example](../modal-dialogs/guide.md#working-with-the-native-dialog-html-element). Use its working fallback and `showModal()`. Apply positioning and sizing to place the dialog at the edge and keep it within the viewport. Retain the dialog’s accessible name, focus handling and dismissal. Check scrolling and any sticky actions with real content. Use the [custom dialog guidance](../modal-dialogs/guide.md#custom-modal-dialogs) only where the native dialog cannot meet the supported interaction needs.

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

Record the implemented variant, browser, device and assistive technology where relevant. Use a drawer with enough content to scroll and place a focusable control before and after it. For a drawer with editing, prepare an unsaved change as part of the test.

| Method and action | Expected result |
| --- | --- |
| <span id="drawer-01"></span> Starting closed, find and activate the opener with Enter, Space and touch in separate runs. Inspect the accessibility tree before and after opening. | The opener identifies the task and any disclosure state matches visibility. Closed controls are absent from the tab order and reading order. Opening exposes the drawer name or visible heading. |
| <span id="drawer-02"></span> For a non-modal drawer, open it and Tab and Shift+Tab between drawer and page. Browse both with a screen reader and use a page control with a pointer. | Focus follows the documented order. The page remains available and no focused control is obscured by the drawer. |
| <span id="drawer-03"></span> For a modal drawer, open it and check initial focus and announcement. Tab and Shift+Tab through the drawer. Attempt to use the underlying page with a screen reader and pointer. | Focus starts at a useful place in the named dialog. Page content is inactive across input methods. |
| <span id="drawer-04"></span> Close via the visible control. For a modal drawer, repeat with Escape and check the result when the opener is removed. For a custom non-modal drawer, test any additional dismissal it offers. | Dismissal is available without a gesture or backdrop click. Focus returns to an appropriate visible target when the focused content is removed. |
| <span id="drawer-05"></span> If the drawer edits information, try Apply, Cancel and any other dismissal separately with unsaved changes. | Each action has the stated effect. No dismissal unexpectedly applies or loses changes. |
| <span id="drawer-06"></span> Increase text size, then separately test reflow at a width equivalent to 320 CSS pixels for vertically scrolling content. Scroll to the last action with the keyboard and cross any layout breakpoint with the drawer open. | Drawer content and controls remain reachable. Fixed content does not obscure focus. The layout preserves entered information and uses the correct focus and page-availability rules. |
| <span id="drawer-07"></span> Repeat with forced colours and reduced motion, then block scripts and reload. | Boundaries and focus remain identifiable, the drawer works without non-essential motion, and a usable baseline remains. |

### Layout variants checks

Apply these practice checks to fixed or adjustable multi-panel layouts, scrolling and sticky content whether or not a drawer opens. Only run drawer-specific opening, dismissal and modal checks for an actual drawer.

| Method and action | Expected result |
| --- | --- |
| <span id="drawer-10"></span> Test heading and panel association, splitter name/orientation/range, arrow direction, non-drag route, boundaries, collapse/restore, zoom, reflow, reading order and preserved task. | Panel geometry and state agree with accessible values; all essential operations are available in each layout. |
| <span id="drawer-11"></span> Test keyboard reachability and actual scroll on each axis, names, focus, touch/pointer, nested boundaries, overflow cues, resize, updates and onward navigation. | The person can read and operate all content and predictably leave; the region does not cause page-wide overflow or a trap. |
| <span id="drawer-12"></span> Test forward/backward focus, skip and anchor targets, error focus, nested scroll, multiple overlays, touch keyboard, high zoom, enlarged text, forced colours and flow fallback. | Author-created sticky regions do not entirely hide focused components; the whole control and focus indication remain visible where feasible and the essential task is retained. |

### Supplied QA scripts

- [Modal Dialog Test Criteria](../../qa/supplied/modal-dialog.md) — Apply to the modal drawer variant only.

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](../../qa/w3c-act/6cfa84.md)

## Sources

- [W3C ARIA Authoring Practices Guide: Disclosure](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/) and [Modal Dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) for the underlying interaction patterns.
- [W3C technique H102: Creating modal dialogs with the HTML dialog element](https://www.w3.org/WAI/WCAG22/Techniques/html/H102) for the native modal approach.
- [WCAG 2.2 Reflow](https://www.w3.org/TR/WCAG22/#reflow) and [Focus Not Obscured (Minimum)](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum) for layout and focused controls.
- [Fluent 2 Drawer](https://fluent2.microsoft.design/components/web/react/core/drawer/usage) for inline and overlay layouts.
- [Singapore Government Design System Drawer](https://designsystem.tech.gov.sg/components/drawer) for modal drawer naming, focus and keeping the task short.
- [Double-FW deceptive patterns catalogue](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](https://www.w3.org/WAI/standards-guidelines/act/rules/6cfa84/proposed/)
