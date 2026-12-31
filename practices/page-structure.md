---
title: Page Structure
description: Organising a webpage to prevent barriers for users who scan and navigate content using assistive technologies.
---

# Page Structure

Assemble a page so people can identify it, find its main content and bypass repeated navigation. Use this guide for the document title, page layout in HTML, search landmarks and skip-link markup. For cross-cutting ARIA choices, see [ARIA and Screen Reader Usability](aria-and-screen-reader-usability.md); for hidden content and skip-link visibility, see [Visually Hidden Content](visually-hidden-content.md). For detailed guidance and checks on section labels and landmark roles, see [Headings](headings.md) and [Landmarks](landmarks.md).

## Contents

- [Document title](#document-title)
- [Headings](#headings)
- [Landmarks](#landmarks)
- [Search](#search)
- [The main landmark](#the-main-landmark)
- [Section](#section)
- [Footer](#footer)
- [Page and app shells](#page-and-app-shells)
- [Public organisation identifiers](#public-organisation-identifiers)
- [Documentation pages](#documentation-pages)
- [Lists and collections](#lists-and-collections)
- [Supplied QA scripts](#supplied-qa-scripts)
- [Sources](#sources)

## Document title

Give every page a unique, concise title that identifies its topic and, where useful, its service or site. Keep the wording consistent with the visible page heading where possible. Browsers and assistive technologies may announce the title when a page loads or navigation changes, and people can retrieve it later; do not assume it is always the first or only information announced.

```html
<head>
  <title>The Perfect Get-Together: What to drink | Recipes | Diageo</title>
</head>
```

### Dynamically updating the title

For client-side navigation, updating the document title is one part of introducing the new view. Keep the title, visible heading and current navigation state aligned, then follow [Client-side Routing](client-side-routing.md#first-load-and-route-changes) for focus and loading feedback. Do not add a live announcement or move focus as a reflex for every in-page update; use [Dynamic Content](dynamic-content.md) when the view itself has not changed.

## Headings

Screen readers commonly provide heading navigation, including a list of headings and commands to move between them. Use a logical hierarchy and concise, descriptive wording so the outline helps people understand and navigate the page. Some assistive technology views may truncate long headings; front-load the words that distinguish the section rather than relying on a fixed character limit.

Use [Headings](headings.md) for heading levels, wording and tester checks.

## Landmarks

Use landmarks to identify the significant areas of a page. Keep the landmark list concise and check that people can find the main areas from it. See [Landmarks](landmarks.md) for role, naming and navigation checks.

### Overview

Use page-level landmarks to identify the main areas of the page. Within those areas, headings label the content people can navigate to. See [Landmarks](landmarks.md#guidance) for the role and naming rules.

### Nested regions

The various regions may be related to one another according to logical rules: some regions are not permitted to be contained within others, while some regions are often found within others. A `nav` element for example is frequently a child of the `header` element, creating a Banner landmark which contains a Navigation landmark.

Navigation links with a `nav` element create a `navigation` role within a `header` element that creates a `banner` role.

### Applying regions

This example shows a page title, a main heading, a named section and two navigation landmarks. The routes are illustrative. Use the [skip-link styles](#the-main-landmark) if the skip link is visually hidden until focused.

```html
<head>
  <title>Walking routes | Journey planner</title>
</head>
<body>
  <a href="#main-content">Skip to main content</a>
  <header>
    <nav aria-label="Main">
      <a href="/routes">Routes</a>
    </nav>
  </header>
  <main id="main-content" tabindex="-1">
    <h1>Walking routes</h1>
    <section aria-labelledby="collection-heading">
      <h2 id="collection-heading">Routes by area</h2>
      <p>Choose a route near your starting point.</p>
    </section>
  </main>
  <footer>
    <nav aria-label="Footer">
      <a href="/contact">Contact us</a>
    </nav>
  </footer>
</body>
```

#### Navigating by landmark

In a screen reader’s landmark list, look for the banner, Main navigation, main content, Routes by area region, content information and Footer navigation. The exact wording depends on the browser and screen reader. Use the [Landmarks checks](landmarks.md#checks) to verify that each area is identifiable.

## Search

Use the native `<search>` element to identify a search or filtering region. It exposes a search landmark without adding a redundant `role="search"`. Give each search field its own associated label. When a page has more than one search region, give each a name that distinguishes its purpose. See the [Search guide](../patterns/search/guide.md) for suggestions, query submission, results and interaction checks.

Use `role="search"` on a suitable container only where the host environment does not support the native element.

```html
<search aria-label="Site">
  <form action="/search" method="get">
    <label for="site-query">Search this site</label>
    <input id="site-query" name="q" type="search">
    <button type="submit">Search</button>
  </form>
</search>
```

If another search region appears on the page, give it a distinct name, such as `aria-label="Recipes"`. The landmark name identifies the search scope; the visible field label identifies what to enter.

## The main landmark

Use the native `<main>` element for the central content of the current page or application view. It exposes the `main` landmark without adding a redundant `role="main"`.

> The main content area consists of content that is directly related to or expands upon the central topic of a document, or the main function of an application. 

Expose one `main` landmark for the document’s active view. If an application retains inactive views in the markup, keep their content out of the accessibility tree and keyboard navigation.

Give keyboard users an early skip link to the main content. Make it visible on focus, and check where focus and the next Tab stop land after activation.

```html
<a class="skip-link" href="#main-content">Skip to main content</a>
<header>Site header and navigation</header>
<main id="main-content" tabindex="-1">
  <h1>Page title</h1>
  <p>Main content.</p>
</main>

<style>
  .skip-link:not(:focus) {
    position: absolute;
    inline-size: 1px;
    block-size: 1px;
    overflow: hidden;
    clip-path: inset(50%);
    white-space: nowrap;
  }
</style>
```

## Section

Use a `section` for a related part of the page. It exposes a `region` landmark when it has an accessible name. Add a name when the section is worth finding through landmark navigation and a more specific landmark does not fit. Prefer to reference the visible heading.

```html
<section aria-labelledby="collection-heading">
  <h2 id="collection-heading">Collection options</h2>
  <p>Choose a collection location when you place your order.</p>
</section>
```

## Footer

The page-level `footer` exposes the `contentinfo` landmark. Use it for information about the site or page as a whole. An article, section or other part of a page can also have its own footer. That footer belongs to its local content and does not expose another `contentinfo` landmark by default.

```html
<body>
  <main>
    <article>
      <h1>Planning a woodland walk</h1>
      <p>Check the route and current conditions before setting out.</p>
      <footer><a href="/walks">Related walking guides</a></footer>
    </article>
  </main>
  <footer><a href="/contact">Contact us</a></footer>
</body>
```

## Page and app shells

Compose the persistent shell and the current view so people recognise the service, app or workspace and can reach the main task. Use a meaningful title and primary heading, a logical header, labelled navigation, search where provided, one active main landmark and footer where relevant. Provide an early bypass route; distinguish the current destination, account and workspace without requiring people to infer them from a logo or colour. Native app implementations should expose equivalent platform structure and controls rather than copying web roles literally. Use [Global Navigation](../patterns/global-navigation/guide.md) for shared destinations and [Client-side Routing](client-side-routing.md) for view transitions.

Keep shared regions and the order of recurring destinations consistent across views, including signed-out, loading and error views. Persistent bars, sidebars or pinned controls must not obscure focused content or consume the usable viewport at enlargement. Reflow, collapse or relocate them without losing access, leaving a hidden focus target or duplicating active controls. For a route change update the title, view heading and current-location indication; preserve appropriate focus, back navigation and valid task state. Make loading, failure and empty views distinguishable from successful arrival, with a usable recovery route.

## Public organisation identifiers

When a public service needs to establish its identity, provide a recognisable statement of the responsible organisation and its relationship to the service. This may be a persistent official-site banner, a footer identifier, or both, depending on jurisdiction. Present the actual organisation and service names in accessible text and provide a working route to the authoritative organisation, relevant contact or support information. A seal or logo may supplement this text; apply [Functional Alternative Text](functional-alternative-text.md). If the service is operated by another organisation, explain the relationship and identify significant hand-offs or changes of domain before they occur.

Use only verified, authorised identity and status statements. Do not infer official status from a logo, a familiar layout or a domain suffix alone; do not promise that a banner proves security or authenticity. Follow the actual organisation's requirements and jurisdiction, not another country's government template. If further identity information expands, make its trigger named and operable, and keep primary identity available even without expansion. Test whether people can distinguish the owning organisation from a delivery partner, find support and recognise external hand-offs, including with images blocked and text enlarged. Verify identity and destination accuracy against the responsible organisation separately from interface accessibility.

## Documentation pages

Use a documentation page for structured reference material with navigation that supports both reading and direct retrieval. Give it a clear topic, audience, scope and version or status where relevant. Distinguish current, draft, archived and superseded guidance and link to the applicable replacement when there is one. Group reference topics in labelled navigation and use a meaningful heading hierarchy in the main content. A table of contents should link to real, stable section anchors; support direct entry to a section and a sensible return to the wider collection. Distinguish the current page or section without relying on colour.

Keep prose, examples, code and expected outcomes distinguishable and available as text, not screenshots alone. Provide the language of code examples where relevant, and explain inputs, outputs and prerequisites. Make copy controls optional shortcuts and provide an accessible example or text alternative for non-text illustrations. Identify linked file formats or external resources where helpful; avoid forced downloads for essential guidance. Do not let a sticky table of contents, sidebar or code block prevent reading or keyboard navigation at high zoom. Test deep links, version changes, example reading and copying, navigation without scripts, and return to the collection. Verify that the person can identify the applicable version and reach the intended instructions.

Verify these compositions using the applicable [Global Navigation checks 18–20](../patterns/global-navigation/guide.md#global-navigation-18) and the [build acceptance scenarios](../patterns/global-navigation/build.md#verification-and-acceptance).

## Lists and collections

Use a named section and native unordered or ordered list for related items, or a description list for terms and values. Use an ordered list only where sequence or ranking matters. Keep items distinct in visual and reading order, with meaningful titles and independently named links or buttons for their actions. Do not turn the whole row into an ambiguous interactive target or nest controls inside a link. A list of cards is still a list; use a listbox only to choose options, a menu only for commands, and a tree or interactive grid only when their composite interaction is needed.

Explain the current collection scope, order, counts and filters where useful. Show selected state separately from keyboard focus, and identify the selected items and scope before bulk actions. Preserve the reading position when loading, filtering or removing items; if a focused item disappears, place focus on a logical surviving item or the collection control. Give clear loading, no results and failed-load states, with correction or retry. Provide explicit pagination or Load more where appropriate and a route past the collection. Keep essential actions visible, independently operable and usable at narrow widths. Use [collection check DATA-TABLES-18](../patterns/data-tables/guide.md#data-tables-18) for the actual collection behaviour.

## Supplied QA scripts

- [Skip Link Test Criteria](../qa/supplied/skip-link.md).

Read the [applicability and review notes](../qa/Review.md) before using these scripts for release decisions.

## Sources

- [USWDS: Collection](https://designsystem.digital.gov/components/collection/)

- [USWDS: Identifier](https://designsystem.digital.gov/components/identifier/) (US government context)
- [USWDS: Documentation page](https://designsystem.digital.gov/templates/documentation-page/)

- [_ARIA: main role_](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles/main_role), MDN web docs
