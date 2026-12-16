---
title: "Mega Menu"
description: "A navigation component used to display a large amount of content associated with a single menu item."
---

# Mega Menu

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use a mega menu when people need to browse several groups of destinations from a site’s main navigation. A panel can show multiple groups at once, provided people can follow their order with a keyboard or screen reader. For a simpler site hierarchy, see [Site Menus](../site-menus/guide.md).

<span id="recommended-markup"></span>

## Markup

Use a named navigation landmark with links for destinations and buttons for disclosure panels. Put the controlled links after their trigger in source order.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

Use clearly labelled buttons for panels and ordinary links for direct destinations. Give each panel a visible label or make its relationship to the trigger clear from the layout.

### Requirements

Each top-level menu control should expand a mega menu panel. If a mixture of links and mega menu controls are used, the mega menu controls should be visually distinct from other links.

Show which panel is open through a visible cue such as a changed marker. Distinguish the expanded state from the current destination. Follow [Site Menus](../site-menus/guide.md) for separate parent links and current-page indicators.

For a multi-column panel, group related links under descriptive labels and arrange the columns in the same sequence as the content and focus order. Stack the groups as space narrows or text grows. Check that the open panel, its trigger and its links remain usable at zoom. Make the panel boundary, state marker and focus indicator clear in forced colours. See [Layout](../../practices/layout.md#visual-order-versus-tab-order) and [Focus](../../practices/focus.md#focus-indication).

<span id="recommended-behaviour"></span>

## Behaviour

### Behaviour

Only one panel may be open. Enter and Space activate the button. Tab and Shift+Tab follow the ordinary sequence of buttons and links. Escape closes the open panel. If focus is inside it, move focus to its button before hiding the links. If focus is already on a navigation control outside the panel, leave it there. Leaving the navigation or clicking outside closes the panel without stealing focus from the user’s next target. If an outside click would leave focus inside a panel that is closing, return it to the controlling button.

<span id="reference-implementation"></span>

## Build this pattern

[Build Mega Menu from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

Build on the [custom disclosure behaviour](../disclosure/guide.md#custom-html). Keep ordinary navigation links inside the panels, in source order after their buttons. This example shows two disclosure buttons and lists in a named navigation landmark. It demonstrates the interaction in source order. Use the layout guidance above when presenting the links in columns. The baseline group labels and links are available until JavaScript initialises the controls. Replace the sample destinations with working routes.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Mega%20Menu.md#L52-L140)

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

Use the supported browsers and screen readers. Include a focusable control before and after the navigation.

| Method and action | Expected result |
| --- | --- |
| <span id="mega-menu-01"></span> Tab to each trigger and use Enter and Space in separate runs. Open a second panel after the first. | The trigger exposes its expanded state and shows a visible cue. Only one panel stays open. Open links follow their trigger and closed links leave the tab order and accessibility tree. |
| <span id="mega-menu-02"></span> Press Escape from a link inside the open panel. Then reopen the panel, move focus to a different navigation control without activating it and press Escape again. | The open panel closes in both cases. Focus returns to the opener in the first case and stays on the other control in the second. |
| <span id="mega-menu-03"></span> Tab or Shift+Tab out of the navigation. Repeat with an outside click on a focusable control and on plain content. | The panel closes. A new focus destination stays usable. If closing would hide the focused link, focus returns to the opener. |
| <span id="mega-menu-04"></span> For a multi-column panel, compare the visual, reading and focus sequences. Repeat at a narrow width and with increased text size and zoom. | The sequence remains predictable and every group label and link stays readable and reachable when the groups stack. |
| <span id="mega-menu-05"></span> Enable forced colours and operate both panels with the keyboard. | The open state, panel boundary and focus indicator are distinguishable. |
| <span id="mega-menu-06"></span> Block scripts and reload. In a separate run, restore scripts and disable CSS. | With scripts blocked, the group labels and all destinations are available. With CSS disabled, the triggers still operate and the screen reader can identify their states. |

### Supplied QA scripts

- [Navigation Menu Test Criteria](../../qa/supplied/navigation-menu.md) — Use the guide’s Escape and focus contract for the expanded panel.

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](../../qa/w3c-act/6cfa84.md)

## Sources

- [W3C APG: Disclosure Navigation Menu Example](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/)
- [Cosmos: Custom disclosure implementation](../disclosure/guide.md#custom-html)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](https://www.w3.org/WAI/standards-guidelines/act/rules/6cfa84/proposed/)
