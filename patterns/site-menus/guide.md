---
title: "Site Menus"
description: "Help people find pages within the current site or service."
---

# Site Menus

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use a site menu to help people find pages within the current site or service and see where they are in its hierarchy. Use [Global Navigation](../global-navigation/guide.md) for destinations and actions shared across the wider service. Use [Mega Menu](../mega-menu/guide.md) when one top-level destination needs a panel with several groups of links.

<span id="recommended-markup"></span>

## Markup

Use a named `nav` with nested lists. Give a parent destination and its submenu toggle separate controls when both are available.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

Give the `nav` landmark a name that tells people what it covers, such as ‘Help centre’. Make it distinguishable from any global navigation on the same page. Where a visible label is available, use `aria-labelledby` to reference it. For translated pages, include the landmark name when checking the translated interface.

Use a list for the top-level destinations. Nest each submenu list inside the list item for its parent so people using a screen reader can follow the hierarchy. If a parent has its own page, provide a link to it and a separate button with a name that identifies the submenu it opens.

Place the disclosed links beneath or beside their parent in the visual layout. Keep the list nested in HTML even if the panel spans the available width or uses columns. Align the panel’s content with the rest of the navigation where practical. On narrow screens, let links wrap or stack without changing the [visual and tab order](../../practices/layout.md#visual-order-versus-tab-order).

Give hover and keyboard focus comparable prominence. Make keyboard focus distinct from the current-page and expanded-state indicators, including in [forced colours](../../practices/colour-contrast-and-meaning.md#focus-and-icons-in-forced-colours). Use a visible indicator such as an underline for the current page, and use a separate outline for focus. If you use a decorative SVG on the toggle, hide it from assistive technology and keep it out of the tab order. See [Icons](../../practices/icons.md).

<span id="recommended-behaviour"></span>

## Behaviour

### Open and close a submenu

Use native links for navigation and [disclosure buttons](../disclosure/guide.md#custom-html) to show and hide submenus. Enter and Space activate a focused button. Opening leaves focus on the button and the next Tab reaches the first child link. Tab and Shift+Tab follow the ordinary order through the links and beyond the submenu.

Keep `aria-expanded` on the controlling button in sync with visibility. Use `hidden` for a collapsed submenu so its links leave both the tab order and the accessibility tree. Let people close an open submenu with its button or by pressing Escape from inside it. If closing would hide the focused link, return focus to the controlling button first.

### Show the current page

Put `aria-current="page"` on the link to the current page when it appears in the menu. Use it on the actual destination only. Initialise an enhanced submenu open when it contains that link. This lets people find their place without opening each section. Leave the branch available for people to close again.

### Adapt the whole menu at narrow widths

If you collapse the site menu at narrow widths, put a native ‘Menu’ button before the top-level list. Use the same disclosure behaviour and keep its state separate from any nested toggles. When people open the menu, keep focus on its button and let Tab reach the first visible destination. If a layout change would hide a focused link or disclosure button, keep it available until focus moves or move focus to the control that can reveal it again.

Start with all destinations available through ordinary links. Reveal any enhancement controls only after they work. If scripts are blocked or fail to initialise, keep the navigation and its nested links available. See [Progressive Enhancement](../../practices/progressive-enhancement.md).

<span id="reference-implementation"></span>

## Build this pattern

[Build Site Menus from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

This example shows one enhanced submenu with a separate parent link. The site menu itself stays visible at all widths. Replace the routes with working destinations and set the current-page attribute from the page being served. Use unique IDs if there is more than one menu.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Site%20Menus.md#L64-L115)

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

Use a page with both global and site navigation where available. Test a top-level current page and a current page inside a submenu. Include a focusable element after the menu.

| Method and action | Expected result |
| --- | --- |
| <span id="site-menus-01"></span> Use a screen reader to list the navigation landmarks and browse the site menu’s lists. | The site navigation has a distinct name and the child links are nested under the correct parent. The parent link and submenu button have distinct purposes. |
| <span id="site-menus-02"></span> Start with a collapsed submenu. Open with Enter and then Space in separate runs. Tab through its links and onward. | Focus stays on the button on opening. The state changes and the first child link is next. Focus continues through the menu and into the page. |
| <span id="site-menus-03"></span> From a child link, press Escape. Reopen and close with the button. | Focus returns to the controlling button after Escape. Closing updates the state and removes the links from keyboard and screen reader navigation. |
| <span id="site-menus-04"></span> Load a page linked inside a submenu, then load a top-level destination. | The current destination is indicated visually and programmatically. Its containing submenu starts open when applicable. A parent link does not take the child’s current-page state. |
| <span id="site-menus-05"></span> At a narrow width, test the whole-menu button if provided. Change width or zoom while a menu link has focus. | The menu remains operable. Focus stays on a visible target or moves to the control that can reveal it. Visual order matches tab order. |
| <span id="site-menus-06"></span> Enable forced colours and tab from the current link to another link and a submenu button. | Current page, keyboard focus and expanded state are distinguishable. |
| <span id="site-menus-07"></span> Block scripts and reload. In a separate run, restore scripts and disable CSS. | With scripts blocked, the destination links work and disclosure buttons remain hidden. With CSS disabled, the nesting and disclosure behaviour remain available. |

### Supplied QA scripts

- [Navigation Menu Test Criteria](../../qa/supplied/navigation-menu.md) — Apply disclosure menu checks where the site menu actually collapses.

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](../../qa/w3c-act/6cfa84.md)

<span id="related-references"></span>

## Sources

- [Using Navigation Landmarks](https://accessibility.blog.gov.uk/2016/05/27/using-navigation-landmarks/)
- [Hiding Content Has No Effect on Accessible Name or Description Calculation](https://w3c.github.io/using-aria/#hiding-content-has-no-effect-on-accessible-name-or-description-calculation)
- [Don't make every `<svg>` focusable](https://developer.microsoft.com/en-us/microsoft-edge/platform/issues/8090208/)
- [Using the `aria-current` attribute](https://tink.uk/using-the-aria-current-attribute/)
- [High Contrast-friendly dropshadow](https://codepen.io/dpersing/details/vJERyv)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](https://www.w3.org/WAI/standards-guidelines/act/rules/6cfa84/proposed/)
