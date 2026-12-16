---
title: "Rating Stars"
description: "Display a rating or let people choose a value on a star scale."
---

# Rating Stars

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use a star rating when people need to read an existing rating or give one of their own. In both cases, make the value and scale clear in text. If stars are the only cue, someone who cannot see or distinguish the filled shapes may miss the score or the value they selected.

<span id="recommended-markup"></span>

## Markup

### Displaying rating stars

Show the score and maximum together, such as ‘Average rating 3 out of 5’. Add the number of ratings when it helps people interpret an average. If nobody has rated the item, use ‘No ratings yet’. Use the same precision in the text and graphic so a fractional rating does not suggest a different score.

### Customizing display stars

Keep the visual stars next to the value. When the stars repeat the visible text, hide the graphic from assistive technology. Use a shape, fill pattern or outline to distinguish filled and empty stars if readers use the graphic to compare scores. Keep the score readable if the artwork fails to load. See [Icons](../../practices/icons.md) and [Colour, Contrast and Meaning](../../practices/colour-contrast-and-meaning.md).

```html
<p>
  <span aria-hidden="true">★★★☆☆</span>
  Average rating 3 out of 5 from 18 ratings
</p>
```

### Supporting internationalization

Localise the score, units and labels. Use the surrounding document’s language and direction, or declare them for the component when they differ. Use logical layout properties and test the visual sequence in right-to-left layouts. See [Page Metadata](../../practices/page-metadata.md#declaring-a-web-page-language).

<span id="recommended-layout"></span>

## Layout

### Touch target size

Use 44 × 44 CSS pixels as the design target for each interactive star option, including its clickable label. This draws on [WCAG 2.1 Target Size (Level AAA)](https://www.w3.org/WAI/WCAG21/Understanding/target-size.html). Check the effective pointer area rather than the size of the star drawing. For the WCAG 2.2 minimum and spacing exceptions, use [the pointer target guidance](../call-to-action/guide.md#give-pointer-users-room-to-activate-the-action).

<span id="recommended-behaviour"></span>

## Behaviour

### Interactive star rating

Use the rating to collect one value from a fixed scale. Give the group a question that identifies what is being rated. Label each option with its value and keep the scale visible. For example, show ‘Your rating out of 5’ with options from ‘1 star’ to ‘5 stars’.

### Use web form elements

Use native radio buttons in a `fieldset` with a `legend` for a short discrete scale. Give every option the same form field name and its own associated label. Use Tab to enter and leave the group, arrow keys to move within it and Space to select the focused option. Let the person change their answer before submitting. Use an explicit submission action and keep any validation and confirmation available in text. If the question is optional and people need to withdraw a choice, provide a clear ‘No rating’ option or a way to clear it. See [HTML Form Elements](../../practices/html-form-elements.md#grouping-related-form-elements) and [Forms](../../practices/forms.md#validation).

### Avoid background images

Keep the rating value and selection understandable when images or styles are unavailable. If you add stars to the labels, keep their text and use graphics such as inline SVGs that can follow the surrounding colour. Let the native radio show its checked state or provide an equally clear shape or mark for the selected value. Keep that cue distinguishable from keyboard focus in light and dark themes and forced colours. See [Focus](../../practices/focus.md#focus-indication).

<span id="reference-implementation"></span>

## Build this pattern

[Build Rating Stars from the prompt and acceptance scenarios](build.md).


### Example implementation

This example keeps labels and native radio buttons visible. It starts with no selection and needs no script. Replace the sample route with the service’s submission endpoint. The service validates the rating and shows the outcome.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Rating%20Stars.md#L69-L83)

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Rating%20Stars.md#L85-L106)

### Supporting internationalization

Translate the legend and every option label. Keep the option order meaningful in the document so reading and keyboard navigation agree with the visual presentation. Test native arrow-key behaviour in the supported browser and direction. Keep the submitted values stable when translating labels.

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

| Method and action | Expected result |
| --- | --- |
| <span id="rating-stars-01"></span> Read a published rating with a screen reader and compare it with the graphic. Include a fractional rating and an unrated item. | The current score and maximum are understandable in text. Decorative stars add no speech, and an unrated item does not appear to have received a low score. |
| <span id="rating-stars-02"></span> Tab into the group, move with the arrow keys, select with Space and Tab onward. Read the group with a screen reader. | The question, scale, focused option and checked state are available. Focus stays visible. Selection can change before submission and Tab can leave the group. |
| <span id="rating-stars-03"></span> Use a pointer or touch to select adjacent values. Measure the clickable labels. | Each option is independently operable and its target meets the documented size. |
| <span id="rating-stars-04"></span> Change themes and enable forced colours separately. Select a value, Tab to the submit button and Shift+Tab back to the group. | The selected value stays identifiable throughout. The focus indicator identifies the focused control separately, without depending on colour alone. |
| <span id="rating-stars-05"></span> Block scripts, then test with CSS disabled separately. Submit no rating, then select and submit a value. | The display stays readable and the form remains usable. For the required example, a missing value can be corrected. The submitted value and confirmation agree. |
| <span id="rating-stars-06"></span> Increase text size to 200%, then test a narrow width and a right-to-left locale separately. | Labels stay legible, groups can wrap and reading, visual and focus order remain meaningful. |

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Form field has non-empty accessible name (e086e5)](../../qa/w3c-act/e086e5.md)
- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)

## Sources

- [WCAG 2.1 Target Size](https://www.w3.org/WAI/WCAG21/Understanding/target-size.html)
- [CSS background images and accessibility](https://www.levelaccess.com/blog/css-background-images-and-accessibility/)
- [High contrast mode](https://assistivlabs.com/assistive-tech/display/high-contrast-mode)
- [Range input usability discussion](https://jamescatt.ca/blog/2020/we-still-cant-use-the-html-range-input-either)
- [CSS filter](https://developer.mozilla.org/en-US/docs/Web/CSS/filter)
- [Rating slider example](https://w3c.github.io/aria-practices/examples/slider/slider-rating.html)
- [Testing automatic dark theme](https://developer.chrome.com/blog/auto-dark-theme/#test-auto-dark-theme-on-your-device)
- [Form field has non-empty accessible name (e086e5)](https://www.w3.org/WAI/standards-guidelines/act/rules/e086e5/proposed/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
