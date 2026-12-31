---
title: "Badge"
description: "Present a short status, category or count alongside the content it describes."
---

# Badge

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Avatar](#avatar)
  - [Tag or chip](#tag-or-chip)
  - [Counter](#counter)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use a badge to help people identify a status, category or count at a glance. Place it with the item it describes so the relationship also makes sense when someone reads the page with a screen reader. Use a link or button when the person needs to act, such as applying a [filter](../filter-and-sort/guide.md).

<span id="recommended-markup"></span>

## Markup

Use visible text for the status, category or count and associate it with the relevant item. Use a link or button if the person can act on it.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

Use a short, visible label in sentence case, such as ‘On hold’, ‘New’ or ‘3 unread messages’. Keep the same wording and visual treatment for the same meaning across the service. Use badges selectively. Where a status affects what someone can do next, also state it in the relevant content or instructions.

Keep the meaning clear when colours are hard to distinguish or replaced. Provide visible wording in the badge or immediately beside it for every status, category or count. For example, show ‘Offline’ beside a dot and ‘Verified’ beside a tick. A bare number can work when the surrounding visible wording makes clear what it counts. Icons and dots that repeat the visible meaning are decorative. See [Icons](../../practices/icons.md) and [colour guidance](../../practices/colour-contrast-and-meaning.md).

Give the full label room to wrap. Use relative text sizes and padding, and let the badge grow with its content. Let groups wrap without changing the reading order. Check default and inverse colour treatments on their intended surfaces. Keep informational badges visually distinct from controls, without a pointer cursor or hover and pressed styles.

<span id="recommended-behaviour"></span>

## Behaviour

A badge is non-interactive. Its value can change. Keep it out of the tab order. When a badge is part of a link or button, the parent control owns focus and activation. Give that control visible text that identifies its destination or action.

Keep the current value readable on first load without a live announcement. When a change in the current view communicates an action outcome, waiting state, progress or error, make that status message available to assistive technology without moving focus, as required by WCAG 2.2 [4.1.3 Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) (Level AA). For example, after someone adds an item, announce the confirmed count with a phrase such as ‘4 items in your basket’. A routine label change, such as a product gaining a ‘New’ badge, can be discovered in the reading order. See [Dynamic Content](../../practices/dynamic-content.md#status-messages).

Update the displayed count when the value is confirmed. If one action produces several intermediate values, announce the final result of that action. Avoid rolling-number animation. If a badge disappears and the change matters, make the new state clear in the page content and announce it when it is a status message. Keep important information available for people who need more time to read it.

### Avatar

Follow [Avatar](../../practices/functional-alternative-text.md#avatar) for the owning contract. Apply this local check to the actual variant; do not impose badge semantics on a different task.

### Tag or chip

Distinguish a static category label from a link to a category, a selectable filter and a removable item. A static tag is text, not a focusable button; groups can use a list. For navigation use a link; for independent filter choices prefer native checkboxes or a named toggle button with its actual pressed state, and for one-of-many choices use a labelled radio group. Show selected, unavailable and applied states in visible text or affordances independent of colour. Follow [Filter and Sort](../filter-and-sort/guide.md) for applying and clearing filters, distinguishing provisional choices from applied results.

For removable tags such as selected recipients or topics, give the remove button a name including the visible item label, for example “Remove History”; keep removal distinct from selecting or opening the tag, with no nested interactive controls. Support keyboard and single tap as well as pointer input; do not require dragging or a Backspace shortcut. When removal succeeds, keep focus on the next logical surviving action, or on the input or group control if none remains. Announce the meaningful result once where needed, retain remaining values and offer reversal when feasible; on failure keep the tag and explain recovery. Wrap the group without clipping labels or focus and allow people to review all applied values. A chip's shape does not determine its role.

### Counter

A counter reports an actual quantity, not an interactive numeric stepper, a text allowance or a progress indicator. Give the count a persistent context, unit and correct singular/plural wording, for example “0 selected files”, “1 unread message”. Distinguish exact, capped, approximate, unknown and stale counts explicitly; a zero is not an unknown or loading state. If a compact display uses “99+”, make the actual count available where known and useful, or identify it as at least 99 rather than fabricating precision. Keep the count close to the named item or control and readable at high zoom; passive counts add no tab stop.

When a user's action changes a count, update the affected data and visible/exposed count together. Announce meaningful changes with context through the [status-message guidance](../notifications-and-status-messages/guide.md), not every background tick or duplicate confirmation; initial counts remain discoverable without a live announcement. For rapid or asynchronous changes distinguish pending from confirmed totals and ignore stale responses. On failure retain the last confirmed count with an explanation and recovery where appropriate. If a count affects a limit or selection, make that constraint and any next action available, rather than only the number; use [Forms](../../practices/forms.md#character-and-word-counts) for text allowances.

<span id="reference-implementation"></span>

## Build this pattern

[Build Badge from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

### Static badges and groups

Use plain text in a `span`. Its contents are read as text in context. A generic `span` does not take an accessible name from `aria-label` or `aria-labelledby`. Hide decorative icons and dots from assistive technology with `aria-hidden="true"` and keep them out of the tab order. Keep the text that conveys the badge’s meaning available in the reading order.

The following fragment works without scripts. Style the badge and dot in the host design system. Use a list for a meaningful group of badges. If removing the markers also removes list semantics in a supported browser, retain those semantics with `role="list"`.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L56-L66)

### Associating a badge with a control

Keep the badge next to the item it describes in source order. If an adjacent badge provides information that people need when the control receives focus, reference the badge’s unique ID using `aria-describedby`. In this example, ‘Cotton shirt’ identifies the destination and ‘Backorder’ describes availability.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L72-L79)

When reading the page, users can find both the link and the stock status. On focus, the link has the name ‘Cotton shirt’ and the description ‘Backorder’. In a screen reader’s list of links, the link name still identifies the product.

Use the link’s name when the badge text belongs with the destination label, as in the basket count below. Put the badge after the visible destination text so the name starts with the wording people see. This helps people using voice control, as described in [2.5.3 Label in Name](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html).

### Count and status updates

Show what the number counts. If the visible context identifies the count, such as a ‘Basket’ link followed by ‘3’, use [visually hidden text](../../practices/anchors-and-links.md#link-content) where needed to convey ‘3 items’. The example link’s name is ‘Basket 3 items’, including in a screen reader’s list of links. When announcing a change, use a status region that already exists before the update. If an existing message already confirms the outcome, use that message for the announcement.

This example starts with three items. It uses the shared visually hidden class linked above. Call the function with a non-negative whole number after the application confirms the final count for an action. Replace the sample route with the real basket destination. In a translated interface, use the project’s localisation system to format the complete link wording and status message, including the number and plural form.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#L91-L117)

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

Use the project’s supported browsers and assistive technologies. Test each badge presentation in use and record the variant, environment and result.

| Method and action | Expected result |
| --- | --- |
| <span id="badge-01"></span> Read a card or list item with a screen reader, Tab to its control and, for links, open the screen reader’s list of links. | The badge and its item are clear in reading order. The badge adds no tab stop. A supplementary description is available on focus. Text included in a link’s name follows its destination label and is available in the list of links. |
| <span id="badge-02"></span> Inspect badges with icons or dots. Repeat in greyscale and with forced colours. | Visible wording still conveys the meaning if the icon, dot or background changes or disappears. Assistive technology reads the text and skips decorative graphics. |
| <span id="badge-03"></span> Navigate a group of badges in reading order. Repeat with any list markers suppressed by CSS. | The group retains its list semantics and follows the visible sequence. |
| <span id="badge-04"></span> Test a long or translated label at 200% text size. In separate checks, apply the [text spacing overrides](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) and test vertically scrolling content at [320 CSS pixels wide](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html). | Labels wrap without clipping or overlap, groups stay readable and nearby controls remain usable. Badge content and controls fit at 320 CSS pixels without introducing horizontal scrolling. |
| <span id="badge-05"></span> Measure text and any meaningful graphic contrast for the variants and surfaces in use, including inverse treatments. Tab to any parent control in each supported theme and in forced colours. | Each applicable pair meets the thresholds in the colour guide. Keyboard focus remains visible even if the badge background disappears. |
| <span id="badge-06"></span> Load the count variant with a screen reader. Trigger updates across zero, one and multiple items, where supported. Repeat with rapid updates and with an existing confirmation for the same action. | The initial count is readable without an unsolicited announcement. Wording agrees with the count. Each meaningful action outcome is conveyed with context and without duplicate or intermediate announcements. Focus stays with the user. |
| <span id="badge-07"></span> Trigger a routine category change and, where supported, remove a badge that indicated a change in state. | The changed category is available in the reading order. If a removal matters, the new state is clear in the page content and is announced when it is a status message. |
| <span id="badge-08"></span> Block scripts and reload a page with badges. | The initial labels and values remain readable. Any enhanced update has the fallback provided by the host feature. |

### Identity, tags and counts checks

Use these local checks for the applicable variants; imported scripts apply only to their own scope.

| Method and action | Expected result |
| --- | --- |
| <span id="badge-15"></span> Inspect image alternatives, adjacent names, failed images, initials, unknown identities, group overflow, permitted member disclosure, focus, screen reader and zoom. | Known identities, group context and applicable actions are understandable without images or unnecessary repetition. |
| <span id="badge-16"></span> Test static, link, filter and removable variants separately, accessible names and state, keyboard, single tap, reflow, removal of last item and failed removal. | Labels do not add false actions and selected or removed items match the actual state with usable focus and recovery. |
| <span id="badge-17"></span> Review zero, singular/plural, capped and unknown cases; trigger successful, rapid and failed updates; compare data, visible wording, screen reader and focus. | The person can interpret the actual quantity and its freshness without relying on a badge shape or repeated announcements. |

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)

## Sources

- [Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/)
- [W3C guide to understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/)
- [ARIA role, state and property definitions](https://www.w3.org/TR/wai-aria-1.2/)
- [Accessible name and description computation](https://www.w3.org/TR/accname-1.2/)
- [ARIA authoring practices](https://www.w3.org/WAI/ARIA/apg/)
- [W3C technique for announcing status messages](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA22)
- [MDN guidance on ARIA live regions](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/ARIA_Live_Regions)
- [Tag design and research](https://design-system.service.gov.uk/components/tag/)
- [Tag implementation guidance](https://designsystem.digital.gov/components/tag/)
- [Accessibility tree relationships](https://sarahmhigley.com/writing/roles-and-relationships/)
- [List styles and accessibility](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style#accessibility)
- [4.1.3 Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
- [2.5.3 Label in Name](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html)
- [text spacing overrides](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
- [320 CSS pixels wide](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
