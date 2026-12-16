---
title: "Global Navigation"
description: "Help people reach the main areas of a service, search and manage their account from a consistent header."
---

# Global Navigation

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use global navigation for destinations people need across a service. When the header changes at a narrow width or higher zoom, keep every destination available. A link that is visually clipped but still receives focus can leave keyboard users unable to see where they are.

<span id="recommended-markup"></span>

## Markup

Group destinations in a named navigation landmark. Use links for destinations and buttons for actions that reveal groups of links.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

Place the navigation in the page header and give it a visible or accessible label that distinguishes it from other navigation landmarks. Group peer destinations in an unordered list. Keep their order consistent across pages and provide an early [skip link](../../practices/page-structure.md#the-main-landmark).

- **Home.** Give a linked logo an accessible name that identifies its destination. If the link already contains suitable visible text, make the logo decorative. If a single-colour inline SVG logo should follow surrounding text, use `currentColor` for its fill or stroke. Check that it remains identifiable in forced colours. Use [Functional Alternative Text](../../practices/functional-alternative-text.md) and [Icons](../../practices/icons.md) for the image treatment.
- **Account.** Use ‘Sign in’ when signed out and ‘Your account’ or an identifiable account label when signed in. Keep the accessible name available at every width. If you add an account panel, its button exposes the expanded state. An account destination link needs only its link name.
- **Notifications.** Provide a working notifications link where the feature exists. If you show a count, say what it counts, such as ‘3 unread notifications’. See [Badge](../badge/guide.md) for counts and [Notifications and Status Messages](../notifications-and-status-messages/guide.md#notification-centre) for notification history.
- **Search.** Provide a link to the search page or a working search form. Name the scope when it helps people choose, such as ‘Search this service’. Use [Search](../search/guide.md) for the form, landmark and suggestions.

Keep text labels visible where practical. When a compact control uses an icon, make its purpose clear and preserve its accessible name. Check the logo, text, functional icons and control boundaries in forced colours and with user-defined colours. See [Colour, Contrast and Meaning](../../practices/colour-contrast-and-meaning.md) and [Focus](../../practices/focus.md#focus-indication).

<span id="recommended-behaviour"></span>

## Behaviour

### Baseline navigation

Start with working links to all destinations, including any account, notification and search pages you provide. Keep those destinations accessible if scripts are blocked or fail. Use ordinary links for navigation and buttons for revealing panels. Preserve standard activation keys and the ability to open links in a new tab.

### More destinations

Use a [Disclosure](../disclosure/guide.md) labelled ‘More destinations’ when links no longer fit. Put the panel immediately after its button in source order. Move each overflow item into the panel so it appears once. Keep hidden destinations out of visual, keyboard and screen reader navigation. If no priority links fit, hide or remove the empty list. Retain the existing order within each visible list. If the overflow drawer is a distinct navigation region, give it a `nav` landmark with a descriptive name such as ‘More destinations’.

For an ordinary disclosure, leave focus on the button when it opens and let the next Tab reach the first revealed link. If you use a [drawer](../drawer/guide.md) that deliberately moves focus on open, reveal it first and use a predictable focus target. The first link is a useful target for keyboard activation. A named drawer container can be a target for pointer activation if it needs to introduce the panel. If Escape or another explicit close action would hide the focused item, return focus to the opener. If the panel closes because focus has already moved elsewhere, leave focus at its new destination. Use [Mega Menu](../mega-menu/guide.md) and [Site Menus](../site-menus/guide.md) for shared navigation behaviour.

If the drawer moves focus on opening, open and close it without animation when operated by keyboard. Make the focus target visible before moving focus. Follow [Motion and Animation](../../practices/motion-and-animation.md) for reduced-motion handling. If text resizing or zoom changes which links fit, keep the focused link available until the user can move on.

<span id="reference-implementation"></span>

## Build this pattern

[Build Global Navigation from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

This fragment shows a baseline with a skip link, a home destination, account and notification links, and a separate search destination. Replace the sample routes with working service routes. A script can group overflow links behind a native button once the enhancement is ready. Keep the baseline list available until then.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#L61-L80)

If you enhance a destination link into a drawer, keep the link as a fallback until the replacement button and panel work. For an embedded search form, use the search landmark guidance in [Search](../search/guide.md). For a notification drawer, provide access to the full notifications page when the drawer only shows recent items.

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

Run the checks on a wide and narrow layout and in the supported browsers and assistive technologies. Test account and notification states when those features are present.

| Method and action | Expected result |
| --- | --- |
| <span id="global-navigation-01"></span> Tab from the beginning of the page and activate the skip link. Then navigate by landmarks with a screen reader. | The skip link reaches the main content. The page header and global navigation can be identified and distinguished from other regions. |
| <span id="global-navigation-02"></span> Check Home, Search and the signed-in and signed-out account variants. Where notifications show a count, read the link or control with a screen reader. | Each destination or action has a clear name. The count includes what it counts. Icon-only presentations retain their accessible names. |
| <span id="global-navigation-03"></span> At a narrow width, open More with Enter and Space in separate runs. Tab and Shift+Tab through its links. Repeat with a pointer if the drawer uses separate focus handling. | The expanded state is available. Focus follows the documented variant. Links are available once and in order. A distinct navigation drawer is identifiable by its landmark name. A drawer that moves focus opens and closes without animation when operated by keyboard. |
| <span id="global-navigation-04"></span> Dismiss the drawer from inside it, then reopen it and Tab onward. | Explicit dismissal restores focus when the focused item would be hidden. Tabbing onward reaches the intended destination. Hidden links are skipped. |
| <span id="global-navigation-05"></span> Block scripts and reload. Use the keyboard to follow each type of destination. Where switch access is supported, repeat a representative navigation task using switches. | The baseline destinations still work through ordinary links. |
| <span id="global-navigation-06"></span> Increase text size up to 200%. In a separate run, test page zoom up to 400%. Resize while a priority link has focus and include a layout with no priority items visible. | Destinations remain reachable, focused links stay usable and the empty priority list adds no announcement. |
| <span id="global-navigation-07"></span> Apply reduced motion, forced colours and supported user font and colour overrides. | The header, focus and controls remain distinguishable. Opening the panel remains usable without motion. |
| <span id="global-navigation-08"></span> Measure target sizes and contrast in the enhanced header. | For the enhanced header’s design target, aim for 44 × 44 CSS pixels. Apply the text and meaningful non-text contrast criteria in the colour guide. |

### Supplied QA scripts

- [Navigation Menu Test Criteria](../../qa/supplied/navigation-menu.md) — Apply only to expandable navigation, with the guide’s screen reader and keyboard expectations.

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)

## Sources

- [Shared disclosure behaviour](../disclosure/guide.md)
- [Navigation lists and submenu controls](../site-menus/guide.md)
- [Grouped navigation panels](../mega-menu/guide.md)
- [Search forms and suggestions](../search/guide.md)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
