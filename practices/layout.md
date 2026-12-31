---
title: Layout
description: Good webpage layout can make the content easier to navigate, understand, and interact with for people with disabilities.
---

# Layout

Start with the [Page Structure example](page-structure.md#applying-regions) to organise the header, navigation, main content and footer in HTML before applying layout styles.

## Contents

- [Visual order versus source order](#visual-order-versus-source-order)
- [Visual order versus tab order](#visual-order-versus-tab-order)
- [Responsive grids](#responsive-grids)
- [Layout panels and split views](#layout-panels-and-split-views)
- [Scroll regions](#scroll-regions)
- [Embedded content](#embedded-content)
- [Sticky content](#sticky-content)
- [Separators](#separators)
- [Layout variant checks](#layout-variant-checks)
- [Supplied QA scripts](#supplied-qa-scripts)
- [Sources](#sources)

## Visual order versus source order

Often web design starts from the perspective of how a component will look. Designers take for granted that positioning elements together visually will make it clear that they are related. While this is true for sighted users, for users of assistive technology, such as a screen reader, the order of the content in the HTML source code controls their experience.

A widespread example is a card pattern that features an image, a topic heading, a card heading (linked), and some card copy. If we assume that the card image is part of the content, that is, it has been attributed with alternative text for screen reader users, then it would be incorrect to have the card image _before_ the card heading. Technically the card image and the card text are both described and introduced by the card heading, so both image and text should immediately follow the heading in the source order of the web page:

- `H3`: "BLOG POST Nature is our most important ingredient"
  - `IMG`: "Green leaves of an agave plant."
  - `TEXT`: "We're committed to an environmentally-friendly way of living and working."

It would be confusing to a screen reader user, proceeding from the top of the component to the bottom, to hear the image alternative text before the heading that introduces the topic. It might sound as if the image belonged to the previous heading. Worse, a screen reader user who navigates across a webpage by jumping from heading to heading will actually miss the image entirely. While this is acceptable for purely decorative images, images considered "content" shouldn't be made so difficult to find.

> "For screen readers, the HTML _is_ the UI." 

Being aware of this, the best place to start is with the content as it exists in the HTML. The example below keeps the card heading before the content it describes. Choose the heading level from [its place in the page structure](headings.md#choose-a-level-from-the-structure). The example uses an `h3` for a card within a level-two section.

```html
<div class="card card-image">
  <div class="card-image-heading">
    <h3 data-topichead="blog post">
      <a href="https://example.com/blog">Nature is our most important ingredient</a>
    </h3>
    <img src="agave-600x200.jpg" alt="Green leaves of an agave plant.">
  </div>
  <div class="card-image-body">
    We're committed to an environmentally-friendly way of living and working.
  </div>
</div>
```

If the image placement can change without changing meaning or keyboard order, this CSS places it above the heading while leaving the source order intact.

```css
.card-image-heading { display: flex; flex-direction: column; }
.card-image-heading img { order: -1; }
```

> Screen reader: "heading level 3, 2 items BLOG POST, link, Nature is our most important ingredient"
> Screen reader: "Green leaves of an agave plant., image"
> Screen reader: "We're committed to an environmentally-friendly way of living and working." 

Displaying elements in a visual order that is different than the HTML source order should only be used in rare cases and only where it improves understanding of the content.

## Visual order versus tab order

Screen reader users, and other users too, rely on their keyboards to navigate around webpages instead of, or in addition to, using their mouse or other pointing device. These users apply keyboard shortcuts and the <kbd>tab</kbd> key to move focus between interactive elements on a page.

Use a focus sequence that is predictable, preserves meaning and lets people complete the task. Compare what people see with what happens as they Tab through controls. See [Keyboard Navigation](keyboard-navigation.md#reach-and-operate-each-function) for the task-level checks.

> A user with low vision who uses a screen magnifier in combination with a screen reader may be confused when the reading order appears to skip around on the screen. A keyboard user may have trouble predicting where focus will go next when the source order does not match the visual order. 

In this example, CSS moves Blog to the start of the visible list. The visual order is Blog, About, Contact. The tab order is About, Blog, Contact. Focus jumps backwards on the second Tab, which makes the sequence harder to follow.

```html
<ul class="nav-links">
  <li><a href="">About</a></li>
  <li><a href="">Blog</a></li>
  <li><a href="">Contact</a></li>
</ul>
```

```css
.nav-links { display: flex; gap: 1rem; }
.nav-links li:nth-child(2) { order: -1; }
```

> Screen reader: "link, About, list 3 items"
> Screen reader: "link, Blog"
> Screen reader: "link, Contact" 

You can watch a demonstration of the [CSS reordering issue for screen readers](https://youtu.be/spxT2CmHoPk?t=1934), hosted on YouTube.

## Responsive grids

Keep each item with its own heading and content in source order. Use lists for collections and tables for data with row and column relationships. Use valid nesting. Build a readable single-column baseline, then apply CSS Grid when supported. Respect the document’s writing direction.

### ACT-style checks

Rule identifier: `gel-components-grids`

Run on a responsive collection in its wide and narrow layouts. Inspect source nesting and confirm ordinary layout does not expose table semantics.

1. Inspect the reading order with layout styles disabled.
2. Resize the viewport, increase magnification and test a right-to-left layout.
3. Items should remain associated with their headings.
   At high zoom, check the content inside each grid item. Fixed widths can cause overflow, fixed heights can make wrapped lines overlap, and `white-space: nowrap` can prevent labels from wrapping. Check the longest label as well as the shortest.
4. When a table appears in the layout, narrow the viewport and confirm that each value stays aligned with its own row and column headers. For the full table test, use [Data Tables](../patterns/data-tables/guide.md).

## Layout panels and split views

Use a layout panel when related parts of a task need to be visible together, for example results and the selected record. Give significant panels meaningful headings and appropriate landmarks or labelled sections; keep the visual arrangement, source order and keyboard sequence coherent. Do not add a dialog role or trap focus simply because a panel is at the edge. Use [Drawer](../patterns/drawer/guide.md) if a panel deliberately opens or closes, and [Modal Dialogs](../patterns/modal-dialogs/guide.md) only when background content really is inactive. Make the relationship between the selected item and its detail understandable without relying on physical position, and avoid silently committing changes on selection.

Prefer a responsive layout that stacks panels or offers an equivalent list/detail route when space is limited. Preserve the current selection, eligible entered information, reading position and logical focus through resizing, collapse, reflow and return; provide named controls to reach each panel or restore a collapsed one. Do not leave controls in a hidden panel in the focus order. If panel sizing is adjustable, distinguish a static divider from an interactive window splitter. Give the focusable splitter its own meaningful name related to the pane it sizes, expose the separator role, orientation (the bar's direction), controls relationship, current value and actual minimum/maximum in appropriate units; expose understandable value text where needed. Follow the [W3C APG window splitter pattern](https://www.w3.org/WAI/ARIA/apg/patterns/windowsplitter/) as an informative design starting point (its example review is incomplete); test actual interoperability rather than assuming role alone suffices. Use Left/Right for a vertical splitter and Up/Down for a horizontal splitter to resize within bounds. Provide clear Collapse/Restore or equivalent named controls if offered; document any Home/End or Enter shortcut only where the implemented model supports it. Provide single-click or tap resize controls or presets as an alternative to dragging, separately from keyboard operation.

Keep both panels' usable width and height, focused controls and resize handle visible with zoom, text scaling, forced colours and right-to-left layouts. Do not require precise dragging, continuous motion or a fixed desktop width. If a resize or layout transition fails, keep the last usable arrangement. Test a representative shared task and the equivalent narrow route, including focus and retained edits. A two-dimensional layout alone does not justify a reflow exception.

## Scroll regions

Prefer page scrolling for ordinary reading. Use an independently scrolling region only when it helps a defined task, such as reading a long transcript while retaining a composer, or inspecting a table that needs horizontal scrolling. Make the region recognisable by heading or descriptive name where orientation matters. Provide a visible cue to additional content and retain a usable scrollbar when the platform displays one; do not rely solely on fades, wheel input, hover or hidden gestures. Avoid nested scroll regions unless each has a necessary, distinct purpose. Do not introduce two-dimensional scrolling of ordinary text just to preserve a design.

Ensure a keyboard user can reach a scrollable element or a suitable descendant that permits scrolling in the supported browser, read all content and leave by ordinary sequential navigation. Where the browser and descendants do not supply this route, make the scroll container focusable with an appropriate name and visible focus indicator; do not add redundant Tab stops to every wrapper. Use platform scrolling keys while focus is on the scroll surface, without stealing text-editing or composite widget keys. Check that scroll reaches all edges and focus lands in view; provide equivalent touch and single-pointer operation and avoid trapping the pointer or keyboard at the boundary. A named landmark may help for a significant region, but not every overflow wrapper needs a landmark. Apply [proposed ACT rule 0ssw9k](../qa/w3c-act/0ssw9k.md) within its conditions; sequential focus reachability alone does not prove the entire task works.

When more content is loaded, preserve the logical anchor and position unless the person requests a move. Provide a route to the beginning, end or latest content when the region is long; for repeated loading use an explicit usable control and allow onward navigation. Maintain or restore the current logical item on resize, update or returning from a detail view. If a focused item disappears, choose a logical surviving destination and communicate the change. Verify independent axes, interaction with the page and any nested region, reflow, enlarged text, screen reader reading and actual scrolling; follow [Data Tables](../patterns/data-tables/guide.md#scrolling-and-sticky-headers) for cell/header associations.

## Embedded content

Use embedded content only when the external or separately rendered experience supports the current task. Identify what it contains, its purpose, source or provider where useful and any change of context, permissions or limitations before the person relies on it. Give each iframe a concise, descriptive title identifying its content (not a generic label such as frame); ensure the embedded document has its own appropriate document title, language, landmarks, semantic content and usable controls. If there are several embeds, distinguish them. An iframe title identifies the frame; it does not make inaccessible content inside it accessible. Apply [W3C technique H64](https://www.w3.org/WAI/WCAG22/Techniques/html/H64) in its stated scope.

Keep the host page usable while a non-modal embed is available. Let people reach, operate and exit the embedded experience by keyboard, touch and supported assistive technologies, including entering or leaving any provider full-screen mode, popup or consent dialog. Place a named way to skip a lengthy embed before it and a logical onward destination after it where needed. Do not hide controls, trap focus, force focus into the frame on load or create competing live announcements. Keep its visible boundary and focus identifiable through reflow, enlarged text and forced colours. Prefer an in-flow responsive size; if an embed genuinely requires two-dimensional interaction, keep any necessary scrolling inside its region and maintain the equivalent task route.

Make a working, accessible alternative or direct destination available outside the embed whenever its dependency, access route or capability may be unavailable. A link to the same inaccessible embed or a low-information thumbnail is not an equivalent task route. Identify pending, blocked, declined, failed or unavailable content and avoid speculative success. Do not require unrelated tracking or permissions just to reach an essential alternative; use [Permission requests](informed-choice-and-preferences.md#permission-requests) for resource access. Agree provider data, sandbox, permitted capabilities and cross-origin messaging with the responsible security and privacy owners; restrict them to the task, avoid exposing credentials or personal data, and verify the actual integrated provider rather than assuming host markup repairs its behaviour. If embedded content is a map, chart or media player, also apply its owning contracts. Test normal operation and failed or blocked dependencies, including provider transfer, with fictitious data and supported assistive technologies.

## Sticky content

Use sticky or fixed content only when keeping a specific control, heading or status available supports a task, such as table headers needed to interpret values or an action needed during long reading. Retain the same meaningful source and focus order; positioning alone must not create a second accessible control or re-announce a heading. Keep the relationship with the relevant content and make the boundary perceivable. Do not confuse a sticky region with a modal overlay or global navigation; choose the role and behaviour from what it does.

Reserve sufficient space for content and focused controls, including scroll targets, validation messages, anchor destinations, skip links and the end of the page. Use suitable scroll padding or margins where supported, and test real focused element geometry. WCAG 2.2 [2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) (Level AA) requires an author-created overlay not to entirely hide a keyboard-focused component; aim to retain the whole control and its focus indication. Check multiple sticky elements together, including cookie notices, bottom bars, on-screen keyboards and nested scroll regions. At narrow widths, enlarged text, landscape or high zoom let the content wrap, stack or return to flow if a fixed region would consume the useful viewport. Keep the equivalent action available without sticky positioning.

Do not automatically hide a focused control or move focus when a bar changes position, and respect reduced motion if the change animates. If a sticky item is dismissible, provide an explicit named action, keep the relevant choice and restore logical focus when necessary. Keep sticky and ordinary states aligned with actual data and actions, and do not create sticky-only promotion or misleading urgency. Test focus and anchor arrival from both scrolling directions, large text and user styles, overlays and actual completion of the task with sticking disabled.

## Separators

Use spacing, headings and grouping to distinguish related sections according to their meaning. A visual line between controls or cards that conveys no additional information can be CSS decoration; it should not add focus stops or unnecessary announcements. Use a native horizontal rule (hr) for a meaningful thematic break in content, with nearby headings or text providing context where needed. Use a static separator role only when a custom meaningful separator is needed, with the relevant orientation when not horizontal. Do not make decorative marks, repeated characters or empty elements the sole way to communicate section structure. Avoid adding accessible names or a focus stop to decorative dividers.

Use semantic grouping for forms, lists and menus; a separator does not replace the group label or heading. In a composite menu any permitted static divider must not be selectable or an additional arrow-key stop. A resize handle is an interactive separator with distinct value, focus and change behaviour; apply [Layout panels and split views](#layout-panels-and-split-views) instead of the static contract. Test meaningful breaks in screen reader reading order and CSS-disabled layout, forced colours and text resizing. Preserve meaningful group boundaries visually through spacing, labels or a line with appropriate contrast where needed; decorative lines do not themselves need to convey information. Compare decorative, meaningful and adjustable fixtures independently.

## Layout variant checks

Use [DRAWER-10–12](../patterns/drawer/guide.md#drawer-10) for split views, scrolling and sticky content; [CGM-08](../patterns/charts-graphs-and-maps/guide.md#cgm-08) for embedded content; and [INFORMATION-PANELS-13](../patterns/information-panels/guide.md#information-panels-13) for static/interactive separator distinctions. These local checks are applicable to the specified layout variant even when there is no drawer, chart or contextual panel.

## Supplied QA scripts

- [Grids](../qa/supplied/grids.md).

Read the [applicability and review notes](../qa/Review.md) before using these scripts for release decisions.

## Sources

- [W3C APG: Window splitter](https://www.w3.org/WAI/ARIA/apg/patterns/windowsplitter/) (informative; example review incomplete)
- [W3C: Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- [W3C: Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)
- [W3C: H64 iframe titles](https://www.w3.org/WAI/WCAG22/Techniques/html/H64)
- [WHATWG: Grouping content](https://html.spec.whatwg.org/multipage/grouping-content.html)

- [nvda](https://webaim.org/resources/shortcuts/nvda)
- [data tables](https://inclusive-components.design/data-tables/)
- [zoomtext magnifierreader](https://www.zoomtext.com/products/zoomtext-magnifierreader/)
- [The Accessibility Tree](https://developers.google.com/web/fundamentals/accessibility/semantics-builtin/the-accessibility-tree)
- [WCAG2.1 1.3.1 Info & Relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
- [WCAG2.1 4.1.1 Parsing](https://www.w3.org/TR/WCAG21/#parsing)
- [Using the presentation role](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/ARIA_Techniques/Using_the_presentation_role)
- [WCAG2.1 1.3.2 Meaningful Sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)
- [WCAG2.1 2.4.3 Focus Order](https://www.w3.org/TR/WCAG21/#focus-order)
- [`:lang()`](https://developer.mozilla.org/en-US/docs/Web/CSS/:lang)
- [CSS Grid Layout Module Level 1](https://www.w3.org/TR/css-grid-1/#overview-grid)
- [How to make your site accessible for screen magnifiers](https://axesslab.com/make-site-accessible-screen-magnifiers/)
- [Source of the quotation](https://ianpouncey.com/)
- [_Making the DOM order match the visual order_, Techniques for WCAG 2.0](https://www.w3.org/TR/WCAG20-TECHS/C27.html)
- [CSS reordering issue for screen readers](https://youtu.be/spxT2CmHoPk?t=1934)
