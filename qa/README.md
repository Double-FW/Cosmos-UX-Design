# Targeted accessibility QA

Use the owning Cosmos guide to identify the implemented variant and expected behaviour. Use the supplied scripts for matching scenarios, and W3C rules for their defined targets. Read the [coverage and review notes](Review.md) before making release decisions.

The [supplied suites](#supplied-suites) reproduce the wording, numbering and code in the supplied ACT Tests document. Links in the mapping identify where to use each suite. Notes about scope, conflicts and proposed fixes are kept in the review.

For canonical test IDs, standards relationships and execution methods, use the [accessibility testing matrix](../testing-matrix/README.md).

## Supplied suites

| Suite | Cosmos guides and applicability |
| --- | --- |
| [Accordions](supplied/accordion.md) | [Accordion](../patterns/accordion/guide.md). |
| [Cards](supplied/cards.md) | [Cards](../patterns/cards/guide.md). |
| [Data tables](supplied/data-tables.md) | [Data Tables](../patterns/data-tables/guide.md). |
| [Focus](supplied/focus.md) | [Focus](../practices/focus.md). |
| [Form fields and validation](supplied/form-validation.md) | [Forms](../practices/forms.md). [HTML Form Elements](../practices/html-form-elements.md) — Apply the field naming, instructions and state checks to the controls in scope. |
| [Grids](supplied/grids.md) | [Layout](../practices/layout.md). |
| [Headings](supplied/headings.md) | [Headings](../practices/headings.md). |
| [Iconography](supplied/iconography.md) | [Icons](../practices/icons.md). |
| [Promos](supplied/promos.md) | [Promotional Cards](../patterns/promotional-cards/guide.md). |
| [Routing](supplied/routing.md) | [Client-side Routing](../practices/client-side-routing.md). |
| [Tabs](supplied/tabs.md) | [Tabs](../patterns/tabs/guide.md). |
| [Call to Action Test Criteria](supplied/call-to-action.md) | [Call to Action](../patterns/call-to-action/guide.md). |
| [Carousel Test Criteria](supplied/carousel.md) | [Carousels and Sliders](../patterns/carousels-and-sliders/guide.md). |
| [Checkbox and Radio Button Test Criteria](supplied/checkbox-radio.md) | [HTML Form Elements](../practices/html-form-elements.md). |
| [Dark Mode Switcher Test Criteria](supplied/dark-mode-switcher.md) | [Colour, Contrast and Meaning](../practices/colour-contrast-and-meaning.md). |
| [Disclosure Test Criteria](supplied/disclosure.md) | [Disclosure](../patterns/disclosure/guide.md). [Expandable Content Previews](../patterns/expandable-content-previews/guide.md) — Apply shared disclosure checks. Use this guide’s continuation-focus procedure when the preview moves focus. |
| [Links and Anchors Test Criteria](supplied/links-and-anchors.md) | [Anchors and Links](../practices/anchors-and-links.md). |
| [Modal Dialog Test Criteria](supplied/modal-dialog.md) | [Modal Dialogs](../patterns/modal-dialogs/guide.md). [Drawer](../patterns/drawer/guide.md) — Apply to the modal drawer variant only. [Information Panels](../patterns/information-panels/guide.md) — Apply only when the panel is implemented as a modal dialog. |
| [Navigation Menu Test Criteria](supplied/navigation-menu.md) | [Site Menus](../patterns/site-menus/guide.md) — Apply disclosure menu checks where the site menu actually collapses. [Mega Menu](../patterns/mega-menu/guide.md) — Use the guide’s Escape and focus contract for the expanded panel. [Global Navigation](../patterns/global-navigation/guide.md) — Apply only to expandable navigation, with the guide’s screen reader and keyboard expectations. |
| [Paged Navigation Test Criteria](supplied/paged-navigation.md) | [Search](../patterns/search/guide.md) — Apply only if results use numbered pagination. [Filter and Sort](../patterns/filter-and-sort/guide.md) — Apply only if results use numbered pagination. [Load More](../patterns/load-more/guide.md) — Apply only to a separate pagination fallback, where provided. |
| [Progress Indicator Test Criteria](supplied/progress-indicator.md) | [Notifications and Status Messages](../patterns/notifications-and-status-messages/guide.md) — Apply only when there is a progress indicator. Use the guide’s live feedback checks for messages. [Dynamic Content](../practices/dynamic-content.md) — Apply only when updates include a progress indicator. [Load More](../patterns/load-more/guide.md) — Apply only if the loading UI exposes a progress indicator. |
| [Skip Link Test Criteria](supplied/skip-link.md) | [Page Structure](../practices/page-structure.md). [Keyboard Navigation](../practices/keyboard-navigation.md) — Apply to the skip-link route through repeated navigation. [Landmarks](../practices/landmarks.md) — Apply to a skip link where supplied. Keep landmark navigation checks separate. |
| [Toggle Button Test Criteria](supplied/toggle-button.md) | [Video Controls](../patterns/video-controls/guide.md) — Apply only to a stable-label toggle. Use the guide’s own checks for changing Play/Pause or Mute/Unmute action labels. [Colour, Contrast and Meaning](../practices/colour-contrast-and-meaning.md) — Apply only to a two-state switch or toggle. Use the theme-specific suite for a System, Light and Dark selector. |
| [Alternative Text Test Criteria](supplied/alternative-text.md) | [Functional Alternative Text](../practices/functional-alternative-text.md). [Infographics](../practices/infographics.md) — Apply to the image and its detailed alternative. Test access to the underlying information separately. [Charts, Graphs and Maps](../patterns/charts-graphs-and-maps/guide.md) — Apply to image alternatives where relevant. Test interactive exploration separately. |

## Tooltip checks supplied separately

Use the [Tooltips checklist and six ACT-style cases](../patterns/tooltips/guide.md#testing-approach-and-act-scripts) for hidden content, trigger descriptions, pointer and keyboard dismissal, competing triggers, touch and readable layout.

## Cross-pattern journeys

- [Interrupted checkout](journeys/interrupted-checkout.md) covers session expiry, basket recovery, payment status and the handoff to support together.

## W3C ACT rules

The files below reproduce core rule text and examples from the licensed upstream source. Each file links to the exact W3C rule. Consult that page for formal mappings, definitions, implementation reports and runnable fixtures. The W3C material carries its [own notice and licence](w3c-act/LICENSE.md).

- [Scrollable content can be reached with sequential focus navigation (0ssw9k)](w3c-act/0ssw9k.md)
- [Image has non-empty accessible name (23a2a8)](w3c-act/23a2a8.md)
- [Visible label is part of accessible name (2ee8b8)](w3c-act/2ee8b8.md)
- [Summary element has non-empty accessible name (2t702h)](w3c-act/2t702h.md)
- [Element with role attribute has required states and properties (4e8ab6)](w3c-act/4e8ab6.md)
- [Element with aria-hidden has no content in sequential focus navigation (6cfa84)](w3c-act/6cfa84.md)
- [Autocomplete attribute has valid value (73f2c2)](w3c-act/73f2c2.md)
- [Button has non-empty accessible name (97a4e1)](w3c-act/97a4e1.md)
- [ARIA required owned elements (bc4a75)](w3c-act/bc4a75.md)
- [Link has non-empty accessible name (c487ae)](w3c-act/c487ae.md)
- [Table header cell has assigned cells (d0f69e)](w3c-act/d0f69e.md)
- [Form field has non-empty accessible name (e086e5)](w3c-act/e086e5.md)
- [Video element auditory content has captions (f51b46)](w3c-act/f51b46.md)
