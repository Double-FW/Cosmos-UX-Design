---
title: "Disclosure"
description: "Show or hide supplementary content in place."
---

# Disclosure

Read optional details in place and return to the same point. Prefer native details with a first summary. Use an enhanced button when the host needs custom behaviour. Keep the panel immediately after the trigger. A named region is optional. Confirm initial openness, meaningful label and whether the panel contains a control.

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

<span id="disclosure-show-and-hide-content"></span>

Use a disclosure when people can choose whether to read supplementary information in place. Give the control a label that identifies the content it reveals. Keep focus on the control when it opens or closes the panel. For grouped expandable sections, see [Accordion](../accordion/guide.md); for switching among related panels, compare [Tabs](../tabs/guide.md). For focus and announcements when content changes, see [Dynamic Content](../../practices/dynamic-content.md) and [Keyboard Navigation](../../practices/keyboard-navigation.md). For cross-cutting guidance on hidden states, focus and accessibility-tree exposure, see [Visually Hidden Content](../../practices/visually-hidden-content.md) and [ARIA and Screen Reader Usability](../../practices/aria-and-screen-reader-usability.md).

<span id="recommended-markup"></span>

## Markup

### Native HTML

Use native `details` with `summary` as its first child. Give the summary a label that identifies the content it opens and retain a visible state indicator. The browser exposes the open state and lets the control work without JavaScript.

### Custom HTML

Use a native `button type="button"` when the host needs custom behaviour. Associate the button with its panel and synchronise `aria-expanded` with whether the panel is visible. Make the content available until the enhanced control works.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

Keep the control visible in both states. Provide a visible expanded or collapsed indicator, such as the native marker or an icon whose shape changes with the state. Keep the panel next in source order so users reach the revealed content predictably.

<span id="recommended-behaviour"></span>

## Behaviour

Keep focus on the disclosure control when it opens or closes. After opening, let the next Tab reach the first interactive item in the panel if there is one.

<span id="reference-implementation"></span>
<span id="implementation"></span>

## Build this pattern

[Build Disclosure](build.md) using the prompt, retrieval pack and verification plan. [Original examples at the pilot baseline](https://github.com/Double-FW/Cosmos-UX-Design/blob/4925821776bbea3a5d837fac212581442a8c99e6/Disclosure.md#reference-implementation).

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

1. Tab to the control and use Enter and Space to open and close it.
2. Check that the control has a clear name and that its expanded or collapsed state is visible and announced by the screen reader.
3. Confirm the closed content is hidden visually and from assistive technology. After opening, check that any links or controls in the panel occur next in the keyboard sequence.
4. Block JavaScript and confirm the native control still works or the custom panel content is available directly. In a separate test, disable CSS and confirm that the control and content remain usable.

### Supplied QA scripts

- [Disclosure Test Criteria](../../qa/supplied/disclosure.md).

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Summary element has non-empty accessible name (2t702h)](../../qa/w3c-act/2t702h.md)
- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](../../qa/w3c-act/6cfa84.md)

## Sources

- [ARIA Authoring Practices Guide: Disclosure pattern](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/)
- [Summary element has non-empty accessible name (2t702h)](https://www.w3.org/WAI/standards-guidelines/act/rules/2t702h/proposed/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](https://www.w3.org/WAI/standards-guidelines/act/rules/6cfa84/proposed/)
