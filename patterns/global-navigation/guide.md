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
  - [Language selection](#language-selection)
  - [App launchers](#app-launchers)
  - [Sign language content discovery](#sign-language-content-discovery)
  - [Alphabetical index pages](#alphabetical-index-pages)
  - [Topic hubs](#topic-hubs)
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

### Language selection

Use language selection to reach equivalent content or set an experience language. Show the available languages by their own names, marking the language of each label where necessary. Do not rely on flags: a country is not a language. Identify the current language and make the selector discoverable from each translated route. Use ordinary links to real translated destinations, or a labelled field with an explicit Apply action for a preference. Merely moving through options must not navigate or change the service language.

Keep the person in the equivalent task and retain valid work where possible. Explain before switching if a translation or equivalent task is unavailable, or if data cannot be retained; offer a usable alternative and a route back. Do not silently replace an explicit choice using location or browser settings. Persist the person's choice where appropriate and make it easy to change or reset. Declare the actual destination language and direction with [Page Metadata](../../practices/page-metadata.md); do not mark untranslated content as translated. Check language switching, browser history and the fallback if enhancement fails. Sign language availability needs its own discovery route, not just a written-language selector.

### App launchers

An app launcher helps a person move to a different app or workspace; it is not an expandable command launcher. Provide a named trigger or a dedicated apps link and identify the current app and workspace. Use named links for destinations with readable context for similar names; icons and tiles supplement, rather than replace, text. Follow the [Disclosure](../disclosure/guide.md) or [Modal Dialogs](../modal-dialogs/guide.md) contract for the chosen presentation. An ordinary list of links does not require menu or grid keyboard semantics. Make the list operable by keyboard, touch and pointer, with a predictable close and return route.

Distinguish a change of account, organisation or permissions from ordinary within-app navigation. Warn before leaving unsaved work or changing significant context, and offer cancellation without data loss. Identify unavailable destinations without exposing restricted information; verify authorisation at the destination, not just in the launcher. Provide a usable route to apps without the enhanced panel. On arrival, identify the actual workspace and app; if a destination fails, offer recovery rather than leaving an empty shell.

### Sign language content discovery

Help people discover relevant signed content before they enter a player. Provide a visible, descriptive route from relevant content and normal navigation or search to signed information; label the language, for example British Sign Language (BSL), and the topic it covers. Do not require someone to play or hear a video to learn whether it contains sign language. A sign-language symbol can support recognition, but it is not a substitute for a clear label and accessible link name. A written-language translation, captions and a transcript are different provisions and must not be presented as equivalent signed content.

Distinguish content originally presented in a sign language from interpreted content where useful. Make the signed route relevant to the current task and state which information or steps are available, especially if the signed version covers only part of the service. Where there is no equivalent signed content, state that honestly and offer appropriate alternative communication or assistance. Use [Video Controls](../video-controls/guide.md) for playback and access services; do not unexpectedly autoplay on discovery. Check discoverability and task relevance with sign-language users, including at narrow widths, rather than treating player controls or an icon as proof that signed information can be found.

### Alphabetical index pages

Use an alphabetical index when people are likely to know an item's name. Provide a descriptive page heading and explain the collection's scope. Group real items under meaningful headings and use ordinary links. A labelled alphabet navigation can link to existing groups on the page (see [Anchors and Links](../../practices/anchors-and-links.md)); do not create dead links for empty groups. If absent letters are displayed, distinguish them as unavailable text. Preserve meaningful reading order and ensure jump destinations can be reached and understood with keyboard and screen reader.

Use ordering appropriate to the language and collection, including numbers, accented characters and non-Latin scripts where relevant; do not assume every collection is English A–Z. Provide common alternative names or a search route when people may not know the official term. Keep the index and targets consistent when filtered, paginated or updated; preserve the current location when returning where practical. Test real entries, empty groups, alternative names and reflow without dependence on a horizontal strip of letters.

### Topic hubs

Use a topic hub for a collection of related destinations people can choose according to their needs, rather than steps they must complete in order. State the topic and scope, use meaningful headings and group related links by the user's task or question. Use clear destination names with enough context to distinguish similar items. A card or image can aid scanning, but the route must stay identifiable and operable without images, and the same link should not create redundant focus stops.

For a mini-hub or related subpages, offer a clear return to the topic and show the current location with appropriate navigation or [Breadcrumbs](../breadcrumbs/guide.md). Do not force users to visit every hub item or imply progress with an unsequenced collection. Keep important information or direct routes discoverable without traversing unrelated branches. Check every destination, the return path, scope and grouping at large text sizes and by screen reader; use search or an alphabetical index as complementary routes where suitable.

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
| <span id="global-navigation-13"></span> Test language names, current choice, selection, incomplete translation, return, persistence and fallback. | No unintended switch or silent data loss; the actual language and scope are clear. |
| <span id="global-navigation-14"></span> Test keyboard, touch, cancellation, permission change, unsaved work, failed destination and ordinary link route. | No unintended context change; destinations, focus, authorisation and recovery are verifiable. |
| <span id="global-navigation-15"></span> Test discoverability with sign-language users, search or navigation, textual labels, narrow layout and partial or unavailable signed content. | Relevant signed content is findable without hearing or initiating playback; scope and fallback are honest. |
| <span id="global-navigation-16"></span> Test actual group links, empty groups, locale ordering, synonyms or search route, keyboard and reflow. | The person can find the named item and navigate back without relying on the visual letter strip. |
| <span id="global-navigation-17"></span> Test topic scope, direct destinations, link names, image-independent navigation and mini-hub return. | Related destinations are discoverable and return routes and grouping make sense. |
| <span id="global-navigation-18"></span> Follow the [Page and app shells](../../practices/page-structure.md#page-and-app-shells) guidance. Test view transitions, reflow, focus, bypass, current context and error recovery. | The shell and current view remain distinguishable, usable and recoverable. |
| <span id="global-navigation-19"></span> Follow [Public organisation identifiers](../../practices/page-structure.md#public-organisation-identifiers). Verify identity with the owner; test text-only identity, contact links, disclosure and hand-offs. | Identity and relationship are accurate and discoverable without a logo or unsupported trust assertion. |
| <span id="global-navigation-20"></span> Follow [Documentation pages](../../practices/page-structure.md#documentation-pages). Test direct section links, status, reading order, example text and reflow. | The intended guidance, its version and return route remain identifiable and usable. |

### Supplied QA scripts

- [Navigation Menu Test Criteria](../../qa/supplied/navigation-menu.md) — Apply only to expandable navigation, with the guide’s screen reader and keyboard expectations.

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)

## Sources

- [USWDS: Select a language](https://designsystem.digital.gov/patterns/select-a-language/)
- [NHS: Find British Sign Language content](https://service-manual.nhs.uk/design-system/patterns/find-bsl-content)
- [NHS: A to Z page](https://service-manual.nhs.uk/design-system/patterns/a-to-z-page)
- [NHS: Hub page](https://service-manual.nhs.uk/design-system/patterns/hub-page)

- [Shared disclosure behaviour](../disclosure/guide.md)
- [Navigation lists and submenu controls](../site-menus/guide.md)
- [Grouped navigation panels](../mega-menu/guide.md)
- [Search forms and suggestions](../search/guide.md)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
