---
title: "Share Tools"
description: "Help people share a page through a service or copy its link."
---

# Share Tools

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Help people pass on a page using a service they choose or by copying its link. A long row of sharing controls can slow someone navigating by keyboard, and an icon alone can be hard to identify. Keep the options easy to find and easy to bypass. A selectable page link is enough if people only need the address.

<span id="recommended-markup"></span>

## Markup

Use a list of service links and a labelled read-only field for the address. Use a button to copy the address or open a panel.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

- Give the group a visible heading, such as ‘Share this guide’. If the page has several groups, name each for the content it shares. Use a named `aside` if the tools are supporting content and a landmark would help people find them. See [Landmarks](../../practices/landmarks.md).
- Put service links in a list. Name each link for the action and service, such as ‘Share by email’. Prefer visible text. If you use an icon with a text label, keep the icon out of the accessible name and tab order. See [Icons](../../practices/icons.md) and [Anchors and Links](../../practices/anchors-and-links.md#groups-of-external-destinations).
- Let the options wrap in source order. Leave space between controls and check that labels, borders and focus indicators remain distinguishable in forced colours. See [Colour, Contrast and Meaning](../../practices/colour-contrast-and-meaning.md#focus-and-icons-in-forced-colours).

<span id="recommended-behaviour"></span>

## Behaviour

### Bypass the tools

When a long group interrupts the route to the next task, put a ‘Skip sharing’ link before its first control. If the link is visually hidden before focus, reveal it as soon as it receives focus. Target visible content immediately after the group, such as the next heading. Make the target programmatically focusable and check that the next Tab continues from there. Use unique target IDs when the page has several groups.

### Open a service or show more options

Use a link when activation opens a service. If the service opens in a new tab, explain that in the link text, such as ‘Share on Example Network (opens in a new tab)’. See [new tabs](../../practices/anchors-and-links.md#new-tabs).

Use a button when activation reveals more sharing options on the current page. Keep each option in one place where practical. For a dismissible panel, follow [Information Panels](../information-panels/guide.md#behaviour) for opening, closing and focus. When closing hides the focused control, return focus to the opener. Keep the page available while the panel is open.

### Copy the link

Provide a visible, labelled, read-only field containing the page address you intend people to share. Let people select and copy the full value with their usual keyboard or touch controls.

If you add a ‘Copy link’ button, copy only when someone activates it, and keep focus on the button. Confirm success in visible text only after the copy operation succeeds. If it fails, explain how to select and copy the link manually. Make both messages available without moving focus by following the [persistent inline feedback guidance](../notifications-and-status-messages/guide.md#persistent-inline-feedback).

<span id="reference-implementation"></span>

## Build this pattern

[Build Share Tools from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

### Markup example

This example shows an always-visible group and a skip destination. Replace the sample address with the page’s shareable URL and generate the email link with that address URL-encoded in the message body. The native link and selectable field work without scripts.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Share%20Tools.md#L62-L81)

Keep the links and field available until any panel enhancement works. If you add a copy button, reveal it only after its action has been set up. Keep the read-only field available if clipboard access fails or scripts are blocked. See [Progressive Enhancement](../../practices/progressive-enhancement.md).

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

Use a page with a control after the share tools. Test the panel and copy button where present. Use a share address with query parameters if the service supports sharing one.

| Method and action | Expected result |
| --- | --- |
| <span id="share-tools-01"></span> Use a supported screen reader and keyboard to reach the group and move through each service link. Activate each link. | The group and links have clear names. Any new tab is identified before activation. The destination receives the intended page address. |
| <span id="share-tools-02"></span> Tab to ‘Skip sharing’, activate it and press Tab again. Repeat for each group if there are several. | The link is visible on focus. It moves focus past its own group, and the next Tab reaches the next control after it. |
| <span id="share-tools-03"></span> Open the sharing panel from its button. Close it with Close and Escape in separate runs. Reopen and Tab onward. | The expanded state and visible contents agree. Closing from inside restores focus to the opener. Closed controls are skipped and Tab can continue beyond the panel. |
| <span id="share-tools-04"></span> Tab into the address field, then select all and copy using the platform shortcut. Repeat using touch selection on a supported device. Paste into a text editor. | Focusing the field leaves the clipboard alone. Manual copying gives the full address from the field. |
| <span id="share-tools-05"></span> Activate ‘Copy link’ with the keyboard. Paste into a text editor. Then repeat with clipboard access blocked. | Focus stays on the button. The success message follows a successful copy. On failure, visible and announced instructions explain how to copy manually. |
| <span id="share-tools-06"></span> Block scripts and reload. Try the service link and copy the address manually. | The baseline sharing options are usable. Enhancement controls that cannot work are unavailable. |
| <span id="share-tools-07"></span> Enable forced colours. Tab through the tools. Increase text size, then separately narrow the viewport. | Labels, controls and focus remain visible. Tools wrap without hiding content or changing the tab order. |

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)
- [Form field has non-empty accessible name (e086e5)](../../qa/w3c-act/e086e5.md)
- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)

<span id="related-references"></span>

## Sources

- [Use high contrast mode in Windows](https://support.microsoft.com/en-gb/help/13862/windows-use-high-contrast-mode)
- [Social Sharing Buttons: The First 10 Weeks](https://insidegovuk.blog.gov.uk/2014/02/20/gov-uk-social-sharing-buttons-the-first-10-weeks/)
- [Social Sharing Buttons Are Useless](https://www.tuliptree-studios.com/view-post/social-sharing-buttons-are-useless)
- [Removing Headaches From Focus Management](https://developers.google.com/web/updates/2016/03/focus-start-point)
- [Don't make every `<svg>` focusable](https://developer.microsoft.com/en-us/microsoft-edge/platform/issues/8090208/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
- [Form field has non-empty accessible name (e086e5)](https://www.w3.org/WAI/standards-guidelines/act/rules/e086e5/proposed/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
