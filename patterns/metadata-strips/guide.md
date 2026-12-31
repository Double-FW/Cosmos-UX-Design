---
title: "Metadata Strips"
description: "Present supporting content details such as publication time, source, format and duration."
---

# Metadata Strips

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Content currency notice](#content-currency-notice)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

A metadata strip, also called a **content metadata row** or **supporting details**, groups short facts that help people decide whether to open or use an item. For example, a reader might use the publication date to judge whether an article is still relevant, or the duration to decide whether they have time to listen. Use the strip alongside the content it describes, such as a [Promotional Card](../promotional-cards/guide.md).

See [Metadata](../../practices/page-metadata.md) for document-level information such as the page title and language. See [Badge](../badge/guide.md) for a short status, category or count that needs to stand out.

<span id="recommended-markup"></span>

## Markup

Use list markup to group related values. Use `time` where a machine-readable value helps and links for metadata that opens a destination.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

Place the details near the content they describe and use a consistent reading order. Make each value understandable in context. For example, distinguish ‘Published 1 minute ago’ from ‘Duration 1 minute’. Prefer visible words for a label or unit when an abbreviation or icon would be ambiguous.

Use spacing or a decorative border to separate entries. Avoid adding separator characters to the text that a screen reader reads. Let the group wrap at narrow widths and allow a long entry to wrap at high zoom or with enlarged text. Keep each label with its value in reading order.

<span id="recommended-behaviour"></span>

## Behaviour

Most details are static. Where a value links somewhere, give the link wording that identifies its destination. Keep it distinguishable without colour, for example with an underline. If a link opens a new tab, give people advance notice. See [Anchors and Links](../../practices/anchors-and-links.md#new-tabs) for new-tab behaviour and [Colour, Contrast and Meaning](../../practices/colour-contrast-and-meaning.md) for visual cues.

### Content currency notice

A currency notice helps people decide whether information is sufficiently current for their task. Distinguish published, last changed, last reviewed, effective from, next review due and superseded dates; include those that are meaningful and confirmed. Use clear visible labels and unambiguous dates, with a machine-readable time value where useful. A cosmetic edit does not establish that the content has been reviewed, and an overdue review does not alone prove it is inaccurate. Where the date is unknown, say so rather than presenting a fabricated or automatically refreshed date.

Place the information near the material it describes, with a prominent text notice when material is obsolete, archived or replaced, especially where relying on it may affect a decision. Provide a named route to the current version when known, retain appropriate access to historical material, explain status and applicable effective dates, and never silently replace an older version while someone is reviewing it. Where information is refreshed during use, retain orientation and announce a material change only when relevant; ordinary static metadata needs no live region. Test dates, reading order, reflow, missing review date, supersession and the destination of the current-version link. Do not equate a valid date or link with the truth or suitability of the content.

<span id="reference-implementation"></span>

## Build this pattern

[Build Metadata Strips from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

Use an unordered list for a set of short details. Use a description list for explicit term–value pairs, with a `dt` for the label and a `dd` for its value. Use `time` with a machine-readable `datetime` where useful. When showing a relative publication time, make the actual date available if people need it to assess the content.

### Markup example

This fragment shows three details for a recording. The date and destination are illustrative. Replace them with the content’s actual publication date and category URL. The example needs no script or stylesheet.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Metadata%20Strips.md#L52-L61)

### Compact variants

Use a decorative clock icon only when the accompanying words convey the same information. Follow [Icons](../../practices/icons.md) for keeping a decorative SVG out of the accessibility tree and tab order. If a compact design needs a visibly abbreviated value, first check how it is read. Where it needs a separate text equivalent, hide the visual duplicate from assistive technology and use [visually hidden text](../../practices/anchors-and-links.md#link-content) for the full wording. Keep links and other focusable elements out of the hidden subtree.

If CSS removes list markers, verify that list semantics are still exposed in the supported browsers. Use wrapping and spacing to keep groups readable without relying on a border or a single line of text.

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

| Method and action | Expected result |
| --- | --- |
| <span id="metadata-strips-01"></span> Read the strip in context with a screen reader. Compare the publication time and duration with the visible values. | Each detail is heard once with its meaning and units. Decorative icons and separators add no extra speech. |
| <span id="metadata-strips-02"></span> Navigate by lists or read the term–value pairs in order. Repeat with any list markers suppressed. | The list relationship or term–value order is clear. Each value can be matched to its label and the item it describes. |
| <span id="metadata-strips-03"></span> Tab to any linked values. Inspect focus and link styling. Activate any link that opens a new tab. | Links are distinguishable without colour and their names identify their destinations. Any new-tab behaviour is indicated in advance. |
| <span id="metadata-strips-04"></span> Increase text size, then narrow the viewport in a separate run. Check a long value and repeat with forced colours. | Entries can wrap without clipping or overlap, and the details, links and focus remain clear. |

### Content currency notice checks

Use these local checks for the applicable variants; imported scripts apply only to their own scope.

| Method and action | Expected result |
| --- | --- |
| <span id="metadata-strips-05"></span> Check published/reviewed/effective labels, unknown and overdue dates, obsolete notice, current-version destination, reading order, screen reader and reflow. | The person can distinguish publication, review and replacement status and find the current version where available. |

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)

## Sources

- [Don't make every `<svg>` focusable](https://developer.microsoft.com/en-us/microsoft-edge/platform/issues/8090208/)
- [Accessibility chops: `hidden` and `aria-hidden`](https://developer.paciellogroup.com/blog/2012/05/html5-accessibility-chops-hidden-and-aria-hidden/)
- [Understanding Success Criterion 1.4.1: Use of Color](https://www.w3.org/WAI/WCAG21/Understanding/use-of-color)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
