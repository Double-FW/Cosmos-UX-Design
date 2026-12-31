---
title: "Call to Action"
description: "Help people find, understand and activate the next step in a journey."
---

# Call to Action

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Button groups](#button-groups)
  - [Split buttons](#split-buttons)
  - [Command menus and menubars](#command-menus-and-menubars)
  - [Toolbars](#toolbars)
  - [Overflow controls](#overflow-controls)
  - [Expandable action launchers](#expandable-action-launchers)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use a call to action (CTA) when people need to spot an important next step, such as starting an application, viewing an offer or completing an order. Make it clear what will happen before they activate it. A prominent control can still be hard to find if its purpose is unclear, it appears too late in reading order or its focus indicator disappears.

<span id="recommended-markup"></span>

## Markup

Use a link for a destination and a button for an action. Give each a visible name that identifies what happens next.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

Give the main action enough prominence to distinguish it from alternatives. Put it near the information a person needs to decide. Keep the information and action in a meaningful reading and focus order at narrow widths and high zoom. Use a visible label that names the step. For example, ‘Check eligibility’ tells people more than ‘Learn more’. Keep the visible wording in the accessible name so people can refer to it by voice. See [Labels](../../practices/labels.md).

| What the person needs to do | Example label | What to make clear |
| --- | --- | --- |
| Start a journey | Start an application | What the person is starting and what they need before beginning. |
| Get an offer or benefit | Apply the discount | Eligibility, significant conditions and when the benefit takes effect. |
| Understand a product, offer or decision | Check eligibility | What the destination explains or what information the check will ask for. |
| Complete a task | Confirm order | What the action commits the person to and what confirmation to expect. |
| Respond to a time-sensitive request | Update payment details | The reason, any real deadline and what happens if the person takes no action. |

For promotions, offers and incentives, make material conditions available before the person commits. Distinguish real urgency through wording and context so the meaning stays clear without colour or animation. Use [Promotional Cards](../promotional-cards/guide.md) when the page needs a short preview of the destination as well as a link.

### Make links and buttons recognisable

Use consistent visual treatments that help people predict whether a control navigates or performs an action. An underline can reinforce a link. Keep the control’s text, boundary where needed and keyboard focus visible in forced colours. A border can preserve the outline of a styled CTA when its background changes. See [Colour, Contrast and Meaning](../../practices/colour-contrast-and-meaning.md) and [Focus](../../practices/focus.md#focus-indication).

Use [Affordances, Signifiers and Design Conventions](../../practices/affordances-signifiers-and-design-conventions.md) to check whether a control’s appearance, name and behaviour lead people to expect the same action.

### Give pointer users room to activate the action

Under WCAG 2.2 [2.5.8 Target Size (Minimum)](https://w3c.github.io/wcag/understanding/target-size-minimum.html) (Level AA), pointer targets must be at least 24 by 24 CSS pixels unless an exception applies. Measure the actual clickable area. If relying on the spacing exception, centre a circle 24 CSS pixels in diameter on the bounding box of the undersized target. It must avoid intersecting another target or the circle of another undersized target. Inline links in sentences can qualify for the inline exception.

Consider a larger design target such as 44 by 44 CSS pixels for prominent standalone actions. Leave enough room between nearby controls for people to select the intended one. See [the touch target example](../rating-stars/guide.md#touch-target-size).

<span id="recommended-behaviour"></span>

## Behaviour

Use the element that matches the outcome.

- Use a link with a working `href` to take people to a new page, screen or section. Enter follows the link. Preserve ordinary link behaviour, including the option to open the destination in a new tab. See [Anchors and Links](../../practices/anchors-and-links.md).
- Use a button to perform an action, such as applying a discount or opening a dialog. Enter and Space activate a native button. Use `type="submit"` to submit a form and `type="button"` for other button actions. See [Forms](../../practices/forms.md) and [Modal Dialogs](../modal-dialogs/guide.md).

Use [Switches and Toggle Buttons](../switches-and-toggle-buttons/guide.md) for settings and pressed tools.

After an action, show the result or explain what the person can do to recover. If applying a discount fails, explain why and keep the basket available. Follow [status message guidance](../../practices/dynamic-content.md#status-messages) for in-place feedback.

### Button groups

Group related actions when the relationship helps people decide, such as Save and Cancel. Use native buttons for commands and links for destinations. Give each action its own visible label and accessible name; if the group needs a name, use a visible heading or an appropriately labelled group. An ordinary button group keeps the native Tab sequence and each action's activation behaviour. Do not use a composite role or arrow-key handling simply because the controls are adjacent. For mutually exclusive values use [Segmented controls](../../practices/html-form-elements.md#segmented-controls), not a row of ambiguous pressed buttons.

Make the primary and secondary actions distinguishable without relying on colour. Put conditions, effects and consequences close to the relevant action. Keep the visual, reading and keyboard order meaningful when buttons wrap or stack; do not visually reverse them while leaving a conflicting focus order. Make each actual pointer area distinct and adequately spaced. Do not cause a Cancel or other non-submitting button inside a form to submit. If an action becomes unavailable, explain why where useful and offer a recovery or alternate route. Keep the result of each command identifiable.

### Split buttons

Use a split button when a clear default command and a small set of alternatives have the same task context. Make the two adjacent targets separate native buttons: the primary identifies what it will do (for example, Save draft); the secondary identifies the alternatives it opens (for example, More save options). The secondary is not a second activation target for the default. Expose its expanded state and, for a true command menu, its popup type. Each target has its own accessible name, focus indicator and activation area. Do not nest one button inside another or use an unnamed chevron.

Tab reaches both targets in a simple group. Activating the primary performs only the named default; activating the secondary opens the alternatives without performing it. Follow the [command menu](#command-menus-and-menubars) interaction when a menu is used, or ordinary disclosure semantics for a list of controls. Close without committing an alternative if cancelled, and restore focus to the secondary button when appropriate. If the most recently used alternative changes the default, update and expose the primary label and effect before another activation; do not silently change a consequential default. Provide alternate individual controls if a split presentation is not usable at narrow widths or without enhancement. Keep review or confirmation for consequential commands consistent for both routes.

### Command menus and menubars

Use a command menu when a desktop-style set of actions benefits from composite keyboard interaction. Prefer an ordinary disclosure of native links or buttons for simple groups, and use [Site Menus](../site-menus/guide.md) for page navigation. A navigation disclosure does not need an ARIA menu role. For an actual command menu, follow the [W3C menu button](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/) and [menu and menubar](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/) models. Provide a named trigger with expanded state and popup type; name the menu, expose menu items and their state and distinguish an action from a checkable command or a mutually exclusive choice. Give submenus identifiable triggers and group related items; separators are not commands. For complex interactive content such as text fields or multiple embedded actions use an ordinary panel or dialog rather than nesting them inside a menu item.

For a menu button, Enter or Space opens the menu and places focus on its first item. Use Up and Down to move in vertical menus, and the documented horizontal and submenu keys for a menubar or nested menu. Provide Home and End when required by the chosen navigation model, and type-ahead where useful. Manage either DOM focus or active descendant consistently and keep the active item visible. Use the documented activation keys and expose checked state for checkbox and radio items; decide whether toggling closes the menu according to the chosen model. A disabled item may be focusable for discovery in a composite but must not activate. Where relevant, explain why it is unavailable. A submenu has a logical return to its parent; Escape closes the current menu level and restores focus appropriately. Tab and Shift+Tab must allow departure from the menu system rather than stepping through every menu item or trapping focus. When a command opens a dialog or moves to a new task, follow that destination's focus contract.

Make opening and selecting possible by pointer, touch and keyboard, without hover or timed movement. For a context menu, offer an equivalent visible command trigger as well as any context gesture or shortcut. Test nested and persistent menubar variants separately, including cancellation, disabled states, selection and action failure. Provide an ordinary command route when enhancement cannot supply the composite. For responsive hidden actions use [Overflow controls](#overflow-controls) rather than inventing a second command model.

### Toolbars

Use a toolbar for a related collection of frequently used controls, such as editing or view commands, where reducing repeated Tab stops genuinely helps. A few independent buttons can remain a standard [button group](#button-groups). If using the composite toolbar model, expose a labelled toolbar and its orientation where applicable. Each tool retains its own role, name, availability and state (for example, a toggle uses pressed state); focus is not the same as selection. Follow the [W3C toolbar pattern](https://www.w3.org/WAI/ARIA/apg/patterns/toolbar/).

Provide one entry in the ordinary Tab sequence and manage the focusable tool consistently. Use Left and Right for a horizontal toolbar or Up and Down for a vertical one; document any optional boundary wrapping or Home and End. Tab and Shift+Tab leave the toolbar. If the group includes a field, list or slider needing the same arrow keys, design an explicit way to operate that control without intercepting its own required keys (or place it outside the composite). Menu buttons open their own menu contract; dismissal returns to the appropriate tool. Keep the focused tool visible when scrolled, enlarged or rearranged, and retain a predictable entry point when an action is removed. Give equivalent visible controls for shortcuts. Keep tool activation separate from navigation between tools, and expose the actual resulting state or failure. When a toolbar cannot fit, use a supported overflow route or a reorganised group with consistent reading order and equivalent actions.

### Overflow controls

When related actions do not fit, prefer wrapping, stacking or a usable scroll region before hiding commands. Decide which actions remain immediately visible based on the task, not arbitrary position, and do not make an essential or destructive action hard to discover or accidentally activate. Label a More actions trigger with its scope and expose expanded state; show the actual hidden items and their current availability. Choose a disclosure of native controls or a [command menu](#command-menus-and-menubars) according to interaction needs. Navigation links belong to [Site Menus](../site-menus/guide.md) or [Global Navigation](../global-navigation/guide.md). Non-interactive overflow such as tags can use a disclosure of readable content, not a command menu.

Maintain the same commands, names, values and execution conditions in all layouts. Avoid duplicate interactive copies or hidden focusable controls. When resizing or zoom moves the focused control into overflow, preserve it if possible; otherwise move focus to a logical visible trigger and make the relocated action reachable. If an open menu becomes redundant after reflow, restore focus to the corresponding visible control. Keep the reading and keyboard order meaningful, and preserve valid selections and unsaved work. For a horizontally scrolling set, offer usable scroll controls where necessary and keep the focused item visible; gradients or arrows alone must not be the sole clue to hidden content. Do not require dragging or a gesture to reach hidden actions. Verify the equivalent route at high zoom, touch, keyboard and with enhancement unavailable.

### Expandable action launchers

Use a prominent launcher for a small, clearly related group of secondary commands when they cannot usefully remain visible. Its name explains what it opens, such as Create new item, rather than relying on a plus symbol. Give each revealed action a visible or otherwise unambiguous name and a distinguishable activation area. The launcher opens a group; it does not also execute the first action. Use [Disclosure](../disclosure/guide.md) for an ordinary revealed set of native controls with an expanded state and meaningful reading order; use a command menu only if the full corresponding composite keyboard contract is supported.

For disclosure, keep focus on the trigger when opening and make the next Tab reach the revealed controls in a predictable order. Provide the same trigger or an explicit close control; support Escape for an overlay where appropriate. On dismissal with focus in the revealed content, return it to the launcher or the next logical destination; if focus has already moved onward, do not pull it back unnecessarily. Hidden actions are not focusable. A command that opens another view follows that destination's focus and review contract. Do not make the launcher hover-only or depend on circular animation, dragging or precise pointer paths. At reflow or enlargement, do not obscure important content, inputs or the user's focused control. Use reduced-motion alternatives and expose expanded state independently of animation. Keep an equivalent action list or page available without the enhancement.

<span id="reference-implementation"></span>

## Build this pattern

[Build Call to Action from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

This fragment shows two distinct actions. The link opens the offer details and the button submits a form to apply an offer. The service supplies both routes and reports the result of submission.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Call%20to%20Action.md#L71-L77)

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

| Method and action | Expected result |
| --- | --- |
| <span id="call-to-action-01"></span> Find the main action visually and then through keyboard or screen reader navigation. Read its label and the preceding context. | The action is easy to locate and its wording distinguishes it from nearby choices. Conditions, deadlines and consequences needed for a decision are available before activation. |
| <span id="call-to-action-02"></span> Inspect the role and accessible name. Use Enter on a link and Enter and Space on a button. | The visible wording is included in the name. The role and keys match the behaviour, and activation reaches the stated destination or performs the stated action. |
| <span id="call-to-action-03"></span> Increase text size and test a narrow viewport separately. Turn on forced colours and Tab to the CTA. | The label, any boundary needed to identify the control and its focus indicator remain visible. The action stays in a meaningful order relative to the information it needs. |
| <span id="call-to-action-04"></span> Measure the actual pointer target and, where needed, check adjacent targets against the spacing exception. Try the supported touch and pointer inputs. | The target meets the applicable criterion and people can activate it without accidentally selecting a neighbouring control. |
| <span id="call-to-action-05"></span> Complete an action, then test an ineligible or failed attempt where relevant. | The result matches the promise made by the label. Failure explains what happened and how to continue. |
| <span id="call-to-action-06"></span> Test group at narrow width, forced colours and ordinary layout with keyboard and pointer; compare actual outcomes. | Every target is distinct, order is meaningful and only the intended action is invoked. |
| <span id="call-to-action-07"></span> Open, cancel and choose an alternative; repeat default activation and any supported default change. | Both targets are named and independently operable; choice and default effects agree with their labels. |
| <span id="call-to-action-08"></span> Test button-menu, nested, checkable and menubar variants as applicable; record focus, expanded and checked states, disabled activation and dismissal. | The composite reaches its commands, preserves distinct state, exits predictably and does not act on navigation alone. |
| <span id="call-to-action-09"></span> Test entry, oriented navigation, activation, tool-specific keys, popup dismissal, removed tools and Tab exit. | The actual toolbar model matches its roles; commands remain operable and focus can leave. |
| <span id="call-to-action-10"></span> Test resize while focused, zoom, overflow dismissal, scrolling if applicable and ordinary baseline. | All commands remain reachable and focus and command effects stay consistent across layouts. |
| <span id="call-to-action-11"></span> Test open, keyboard navigation, cancellation, touch, reduced motion, enlarged text and fallback. | The group is discoverable and operable, focus is predictable and no action is unintentionally invoked. |
| <span id="call-to-action-12"></span> Follow [Keyboard shortcut hints](../../practices/keyboard-navigation.md#keyboard-shortcut-hints). Test visible key hint, supported bindings, editing, assistive technology conflicts and remap/disable where applicable. | The shortcut is accurate and optional; ordinary action and input remain usable. |

### Supplied QA scripts

- [Call to Action Test Criteria](../../qa/supplied/call-to-action.md).

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)
- [Visible label is part of accessible name (2ee8b8)](../../qa/w3c-act/2ee8b8.md)

## Sources

- [W3C APG: Menu Button](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/)
- [W3C APG: Menu and Menubar](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/)
- [W3C APG: Toolbar](https://www.w3.org/WAI/ARIA/apg/patterns/toolbar/)

- [Understanding Target Size (Minimum)](https://w3c.github.io/wcag/understanding/target-size-minimum.html)
- [Survey of users with low vision](https://webaim.org/projects/lowvisionsurvey2/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
- [Visible label is part of accessible name (2ee8b8)](https://www.w3.org/WAI/standards-guidelines/act/rules/2ee8b8/proposed/)
